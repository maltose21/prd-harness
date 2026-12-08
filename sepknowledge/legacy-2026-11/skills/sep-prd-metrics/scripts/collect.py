#!/usr/bin/env python3
"""collect.py — scan a project, probe its data sources, run every available metric plugin,
emit one JSON record per PRD.

Phase-2 architecture (evolution of Phase-1, not a rewrite of its logic):
  1. probe the root -> which data sources exist (probe.py)
  2. build a shared ctx (parse reports/transcripts/sessions ONCE via _lib)
  3. run every discovered metric module (metrics/*.py) that has its REQUIRES satisfied;
     metrics whose sources are absent emit null + a `_skipped` note — never a silent 0.
  4. assemble the per-PRD records (same top-level shape Phase-1 emitted, so render_html
     and the acceptance greps keep working).

Parsing/pricing lives in _lib.py. Phase-2 started from the Phase-1 behavior, then records
targeted口径修正 in tests/specs whenever real data exposes a false green or false skip.

Pure stdlib. Project root parameterized. No product-line names in this framework file.

Dead rules honored:
- parse miss -> null + counted, never a silent 0
- unknown model -> cost left unpriced + flagged, never guessed
- wrong root -> hard error to stderr + non-zero exit, never empty-as-success
"""
import sys, os, json, glob

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import _lib          # noqa: E402
import probe as _probe  # noqa: E402
import metrics as _registry  # noqa: E402


def build_ctx(root, manifest):
    """Assemble the shared context every metric reads. Heavy parsing happens here ONCE."""
    prd_glob = os.path.join(root, "docs", "prd", "*")
    prd_dirs = sorted(d for d in glob.glob(prd_glob) if os.path.isdir(d))
    prd_ids = [_lib.prd_id_of(d) for d in prd_dirs]
    base_of = {pid: _lib.base_id_of(pid) for pid in prd_ids}

    # --- reports: parse each PRD's review-report versions once ---
    reports_by_prd = {}
    report_meta_by_prd = {}
    for prd_dir in prd_dirs:
        pid = _lib.prd_id_of(prd_dir)
        rep_paths = sorted(
            glob.glob(os.path.join(prd_dir, "draft", "review-report-v*.md")),
            key=_lib.natural_version_key,
        )
        findings = []
        level = None
        rep_meta = []
        for rp in rep_paths:
            parsed = _lib.parse_review_report(rp)
            rel_report = os.path.relpath(rp, root)
            for finding in parsed.get("findings", []):
                finding["source_file"] = rel_report
            rep_meta.append({"file": rel_report,
                             "level": parsed["level"],
                             "n_findings": len(parsed["findings"]),
                             "parse_status": parsed["parse_status"],
                             "parse_strategy": parsed.get("parse_strategy")})
            findings.extend(parsed["findings"])
            # Latest review-report version owns the level, even when it omits Lx.
            # Carrying an older non-null level forward would make a newer malformed report
            # look green/stable instead of surfacing `quality_level=null`.
            level = parsed["level"]
        reports_by_prd[pid] = {"level": level, "findings": findings}
        report_meta_by_prd[pid] = rep_meta

    # --- transcripts/sessions: scan once (only if the source exists) ---
    tx_by_prd, unpriced = {}, {}
    transcript_source = manifest["sources"]["transcripts"]
    tdir = transcript_source["dir"]
    if transcript_source["available"]:
        tx_by_prd, unpriced = _lib.scan_transcripts(transcript_source)
    canonical_owner = _lib.canonical_owners(prd_dirs)

    return {
        "root": root,
        "prd_ids": prd_ids,
        "prd_dirs": prd_dirs,
        "base_of": base_of,
        "available": set(manifest["available_sources"]),
        "reports_by_prd": reports_by_prd,
        "report_meta_by_prd": report_meta_by_prd,
        "tx_by_prd": tx_by_prd,
        "canonical_owner": canonical_owner,
        "transcript_dir": tdir,
        "transcript_dirs": transcript_source.get("dirs") or [tdir],
        "unpriced_models": unpriced,
    }


def collect(root, allow_empty=False):
    """Probe, then run the plugin registry. Returns (records, meta_extra).

    Default behavior (allow_empty=False) keeps the Phase-1 wrong-root guard: a root with no
    PRD dirs / no data source fails loudly (exit 2) rather than emitting misleading zeros.

    allow_empty=True is the reverse-validation path: it proves that when sources are ABSENT,
    every metric is marked skipped (available=false in the registry) rather than silently
    computing 0. It returns whatever records exist (possibly []) plus the full registry."""
    root = os.path.abspath(root)
    manifest = _probe.probe(root)

    # Wrong-root guard: refuse to emit misleading zeros. A valid root must have PRD dirs,
    # and at least one metric data source. A deliver-only archive is still valid because
    # adoption / deliver_validation / severity_density can produce real signals.
    prd_dirs = manifest["sources"]["prd_dirs"]["count"]
    metric_sources = ["review_report", "process_metrics", "meta", "deliver", "transcripts"]
    available_metric_sources = [src for src in metric_sources if manifest["sources"][src]["available"]]
    if not allow_empty:
        if prd_dirs == 0:
            sys.stderr.write(
                f"ERROR: no PRD directories under {os.path.join(root, 'docs', 'prd')} — "
                f"is '{root}' the right project root? Refusing to emit empty metrics.\n"
                f"(pass --allow-empty to emit an all-skipped report for reverse validation)\n")
            sys.exit(2)
        if not available_metric_sources:
            sys.stderr.write(
                f"ERROR: found {prd_dirs} PRD dirs but 0 metric data sources "
                f"(review-report/process metrics/meta/deliver/session files). "
                f"Refusing to emit misleading zeros.\n"
                f"(pass --allow-empty to emit an all-skipped report for reverse validation)\n")
            sys.exit(2)

    ctx = build_ctx(root, manifest)
    per_prd, reg_meta = _registry.run_all(ctx)

    # assemble records: registry fields + always-present structural fields.
    records = []
    for pid in ctx["prd_ids"]:
        base_id = ctx["base_of"][pid]
        fields = per_prd[pid]
        rec = {
            "prd_id": pid,
            "base_id": base_id,
            "quality_level": fields.get("quality_level"),
            "correction_count": fields.get("correction_count"),
            "quality_report_missing": fields.get("quality_report_missing", False),
            "severity": fields.get("severity") or {"red": 0, "yellow": 0, "green": 0, "unknown": 0},
            "category_breakdown": fields.get("category_breakdown") or {},
            "writer_reviewer_rounds": fields.get("writer_reviewer_rounds"),
            "adoption": fields.get("adoption") or {"label": "unknown", "evidence": [], "raw_status": None},
            "tokens": fields.get("tokens") or {"input": None, "output": None, "cache_read": None, "cache_creation": None},
            "elapsed_seconds": fields.get("elapsed_seconds"),
            "cost_usd": fields.get("cost_usd"),
            "cost_flag": fields.get("cost_flag"),
            "sessions": fields.get("sessions") or 0,
            "assistant_turns": fields.get("assistant_turns") or 0,
            "report_files": ctx["report_meta_by_prd"].get(pid, []),
            "findings": fields.get("findings") or [],
            "_skipped": fields.get("_skipped", {}),
        }
        # carry any extra plugin fields (e.g. repeat_error / quality_score / severity_density)
        known = set(rec.keys())
        for k, v in fields.items():
            if k not in known and k != "_skipped":
                rec[k] = v
        records.append(rec)

    return records, {"unpriced_models": ctx["unpriced_models"],
                     "manifest": manifest, "registry": reg_meta,
                     "transcript_dir": ctx["transcript_dir"],
                     "transcript_dirs": ctx["transcript_dirs"]}


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Collect AI-PRD-pipeline metrics into JSON.")
    ap.add_argument("root", nargs="?", default=os.getcwd(),
                    help="project root (default: cwd). Must contain docs/prd/.")
    ap.add_argument("--meta-out", default=None,
                    help="also write the _meta block to this path (render_html reads it).")
    ap.add_argument("--allow-empty", action="store_true",
                    help="don't exit 2 on a source-less root; emit an all-skipped report "
                         "(reverse validation: proves missing sources are skipped, not 0).")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    records, extra = collect(root, allow_empty=args.allow_empty)
    manifest = extra["manifest"]

    null_counts = {
        "quality_level_null": sum(1 for r in records if r["quality_level"] is None),
        "rounds_null": sum(1 for r in records if r["writer_reviewer_rounds"] is None),
        "cost_null": sum(1 for r in records if r["cost_usd"] is None),
        "no_transcript": sum(1 for r in records if r["sessions"] == 0),
    }
    meta = {
        "root": root,
        "transcript_dir": extra["transcript_dir"],
        "transcript_dirs": extra["transcript_dirs"],
        "transcript_files": manifest["sources"]["transcripts"]["count"],
        "prd_count": len(records),
        "unpriced_models": extra["unpriced_models"],
        "null_counts": null_counts,
        "price_table_source": "claude-api skill, cached 2026-06-24 (per 1M tokens)",
        "probe": manifest,
        "registry": extra["registry"],
    }
    sys.stderr.write(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    if args.meta_out:
        with open(args.meta_out, "w", encoding="utf-8") as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)
    print(json.dumps(records, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
