#!/usr/bin/env python3
"""probe.py — scan a project root and report which metric data sources are available.

"Scan before you compute": every metric declares the sources it REQUIRES; this probe is
what tells collect.py which metrics can run and which must be skipped honestly. Nothing is
assumed present — a source is "available" only if it's actually found, with a real hit count.

Sources detected (all generic; no product-line names):
  - otel          : Claude Code telemetry — env vars, settings.json config, or landed
                    metric/log files. Present only if truly enabled; otherwise absent.
  - review_report : docs/prd/*/draft/review-report-v*.md   (Reviewer findings + L level)
  - process_metrics: docs/prd/*/process/metrics.md          (Writer-Reviewer rounds)
  - meta          : docs/prd/*/meta.yaml                     (adoption status)
  - deliver       : docs/prd/*/deliver/                      (delivered artifacts; final.md)
  - transcripts   : Claude transcripts + Codex sessions       (token/time/cost)
  - git           : a .git dir at root                       (history-based metrics)

Usage:
  python3 probe.py [root]            # human-readable manifest to stdout
  python3 probe.py [root] --json     # machine-readable manifest (used by collect.py)

Pure stdlib. Exit 0 always (probing an empty/absent dir is a valid answer: "0 sources").
"""
import sys, os, re, json, glob


def _count_glob(root, *parts):
    return len(glob.glob(os.path.join(root, *parts)))


def _detect_otel(root):
    """OTEL is available only if genuinely enabled. Three independent signals, any of which
    counts as a hit: (1) env vars, (2) a settings.json that turns telemetry on or sets an
    OTLP endpoint, (3) landed OTEL metric/log files under the root. Absent => not faked."""
    hits = []
    detail = []
    # (1) environment
    env_keys = [k for k in os.environ
                if k.startswith("OTEL_") or k == "CLAUDE_CODE_ENABLE_TELEMETRY"]
    if os.environ.get("CLAUDE_CODE_ENABLE_TELEMETRY") in ("1", "true", "TRUE"):
        hits.append("env:CLAUDE_CODE_ENABLE_TELEMETRY")
    for k in env_keys:
        if k.startswith("OTEL_") and os.environ.get(k):
            hits.append(f"env:{k}")
    # (2) settings.json — project-local and user-global
    settings_cands = [
        os.path.join(root, ".claude", "settings.json"),
        os.path.join(root, ".claude", "settings.local.json"),
        os.path.join(os.path.expanduser("~"), ".claude", "settings.json"),
    ]
    for sp in settings_cands:
        if not os.path.isfile(sp):
            continue
        try:
            with open(sp, encoding="utf-8") as f:
                blob = f.read()
        except OSError:
            continue
        # look inside env block for telemetry toggles / otlp endpoint
        if re.search(r"CLAUDE_CODE_ENABLE_TELEMETRY\"?\s*:\s*\"?(1|true)", blob, re.I) or \
           re.search(r"OTEL_EXPORTER_OTLP_ENDPOINT", blob):
            hits.append(f"settings:{os.path.relpath(sp, root) if sp.startswith(root) else sp}")
    # (3) landed OTEL export files under root (jsonl/json a collector wrote)
    landed = []
    for pat in ("**/otel*.json", "**/otel*.jsonl", "**/*otel-metrics*.json",
                "telemetry/**/*.json", "telemetry/**/*.jsonl"):
        landed += glob.glob(os.path.join(root, pat), recursive=True)
    landed = sorted(set(landed))
    if landed:
        hits.append(f"files:{len(landed)}")
        detail += [os.path.relpath(p, root) for p in landed[:3]]
    available = bool(hits)
    return {
        "available": available,
        "count": len(hits),
        "signals": hits,
        "detail": ("; ".join(detail) if detail else
                   ("enabled via " + ", ".join(hits) if hits else
                    "not enabled (no env / settings / landed files) — falls back to transcript parsing")),
        "fallback": "transcripts",
    }


def _claude_transcript_dir(root):
    """Derive Claude's transcript dir from the root path slug convention."""
    abspath = os.path.abspath(root)
    slug = re.sub(r"[^A-Za-z0-9]", "-", abspath)
    projects = os.path.join(os.path.expanduser("~"), ".claude", "projects")
    exact = os.path.join(projects, slug)
    tdir = exact
    if not os.path.isdir(exact):
        leaf = re.sub(r"[^A-Za-z0-9]", "-", os.path.basename(abspath.rstrip(os.sep)))
        cands = [d for d in glob.glob(os.path.join(projects, "*" + leaf)) if os.path.isdir(d)]
        if len(cands) == 1:
            tdir = cands[0]
    return tdir


def _codex_session_files(root):
    """Return Codex session jsonl files whose recorded cwd/workspace root matches root."""
    target = os.path.abspath(root)
    session_root = os.path.join(os.path.expanduser("~"), ".codex", "sessions")
    matches = []
    for fpath in sorted(glob.glob(os.path.join(session_root, "**", "*.jsonl"), recursive=True)):
        matched = False
        try:
            with open(fpath, encoding="utf-8") as handle:
                for raw in handle:
                    if target not in raw:
                        continue
                    try:
                        obj = json.loads(raw)
                    except json.JSONDecodeError:
                        continue
                    typ = obj.get("type")
                    payload = obj.get("payload") or {}
                    roots = []
                    if typ in ("session_meta", "turn_context"):
                        roots.append(payload.get("cwd"))
                        roots.extend(payload.get("workspace_roots") or [])
                    elif typ == "world_state":
                        state = payload.get("state") or {}
                        envs = ((state.get("environments") or {}).get("environments") or {})
                        for env in envs.values():
                            roots.append((env or {}).get("cwd"))
                    if any(os.path.abspath(p) == target for p in roots if p):
                        matched = True
                        break
        except OSError:
            continue
        if matched:
            matches.append(fpath)
    return matches


def _detect_transcripts(root):
    """Detect both Claude transcripts and Codex sessions for the project root."""
    tdir = _claude_transcript_dir(root)
    claude_files = sorted(glob.glob(os.path.join(tdir, "*.jsonl"))) if os.path.isdir(tdir) else []
    codex_files = _codex_session_files(root)
    n = len(claude_files) + len(codex_files)
    providers = {
        "claude": {
            "available": len(claude_files) > 0,
            "count": len(claude_files),
            "dir": tdir,
            "files": claude_files,
        },
        "codex": {
            "available": len(codex_files) > 0,
            "count": len(codex_files),
            "dir": os.path.join(os.path.expanduser("~"), ".codex", "sessions"),
            "files": codex_files,
        },
    }
    hit_bits = []
    if claude_files:
        hit_bits.append(f"Claude {len(claude_files)}")
    if codex_files:
        hit_bits.append(f"Codex {len(codex_files)}")
    miss = f"looked in {tdir} and ~/.codex/sessions/**"
    return {
        "available": n > 0,
        "count": n,
        "dir": tdir,
        "dirs": [tdir, providers["codex"]["dir"]],
        "providers": providers,
        "files": claude_files + codex_files,
        "detail": ("session files: " + ", ".join(hit_bits) if hit_bits else
                   f"no Claude/Codex session files ({miss})"),
    }


def probe(root):
    """Return a dict of source_name -> {available, count, detail, ...}. Generic across
    projects: a project with no docs/prd simply reports those sources as unavailable."""
    root = os.path.abspath(root)
    sources = {}

    n_review = _count_glob(root, "docs", "prd", "*", "draft", "review-report-v*.md")
    sources["review_report"] = {
        "available": n_review > 0, "count": n_review,
        "detail": f"{n_review} review-report files under docs/prd/*/draft/",
    }

    n_metrics = _count_glob(root, "docs", "prd", "*", "process", "metrics.md")
    sources["process_metrics"] = {
        "available": n_metrics > 0, "count": n_metrics,
        "detail": f"{n_metrics} process/metrics.md files",
    }

    n_meta = _count_glob(root, "docs", "prd", "*", "meta.yaml")
    sources["meta"] = {
        "available": n_meta > 0, "count": n_meta,
        "detail": f"{n_meta} meta.yaml files",
    }

    n_deliver = len([d for d in glob.glob(os.path.join(root, "docs", "prd", "*", "deliver"))
                     if os.path.isdir(d)])
    n_final = _count_glob(root, "docs", "prd", "*", "deliver", "final.md")
    sources["deliver"] = {
        "available": n_deliver > 0, "count": n_deliver, "final_count": n_final,
        "detail": f"{n_deliver} deliver/ dirs, {n_final} final.md",
    }

    n_prd_dirs = len([d for d in glob.glob(os.path.join(root, "docs", "prd", "*"))
                      if os.path.isdir(d)])
    sources["prd_dirs"] = {
        "available": n_prd_dirs > 0, "count": n_prd_dirs,
        "detail": f"{n_prd_dirs} PRD directories under docs/prd/",
    }

    has_git = os.path.isdir(os.path.join(root, ".git"))
    sources["git"] = {
        "available": has_git, "count": 1 if has_git else 0,
        "detail": ".git present" if has_git else "no .git",
    }

    sources["otel"] = _detect_otel(root)
    sources["transcripts"] = _detect_transcripts(root)

    return {"root": root, "sources": sources,
            "available_sources": sorted(k for k, v in sources.items() if v["available"]),
            "n_available": sum(1 for v in sources.values() if v["available"])}


def _print_human(manifest):
    root = manifest["root"]
    print(f"数据源探测（probe）— 项目根：{root}")
    print(f"可用源：{manifest['n_available']}/{len(manifest['sources'])}")
    print("-" * 68)
    print(f"{'源':<18}{'可用':<6}{'命中':<8}说明")
    print("-" * 68)
    for name in sorted(manifest["sources"]):
        s = manifest["sources"][name]
        flag = "✅" if s["available"] else "—"
        print(f"{name:<18}{flag:<6}{str(s.get('count', 0)):<8}{s.get('detail','')}")
    if manifest["n_available"] == 0:
        print("-" * 68)
        print("⚠️ 0 源可用 — 这不是空指标，是诚实报告：该根不含任何已知数据源。")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    as_json = "--json" in sys.argv[1:]
    root = args[0] if args else os.getcwd()
    manifest = probe(root)
    if as_json:
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
    else:
        _print_human(manifest)


if __name__ == "__main__":
    main()
