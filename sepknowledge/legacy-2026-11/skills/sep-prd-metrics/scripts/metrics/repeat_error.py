#!/usr/bin/env python3
"""repeat_error metric — Sentry-style defect fingerprinting.

Sentry does NOT group errors by their human message (too volatile); it fingerprints the
stable signal — exception type + normalized stack frames — so the same defect reported a
thousand different ways collapses to one "issue". We apply the same principle to Reviewer
findings, whose prose is heavily reworded between report versions (empirically, even an
obvious recurrence scores <0.15 text-Jaccard). So the PRIMARY fingerprint is the finding's
STRUCTURAL signal, not its wording:

    fingerprint = sorted(dimension/rule codes)  +  attribution category

e.g. a finding tagged (D5, planning_weak) is "a completeness-planning defect", regardless of
which商品/条款 it's about. When that same structural fingerprint appears in >1 review-report
version of the same base_id, it's a recurrence — the class of error the gates keep missing.

Two supporting signals sharpen it:
  - exact normalized-text hash (hashlib): catches verbatim / lightly-edited repeats within
    a fingerprint (a fix that didn't take).
  - the structural fingerprint degrades gracefully: a finding with NO codes falls back to a
    text-hash fingerprint so it's never silently dropped (it just won't cluster with others).

Outputs per base_id (attached to its canonical owner PRD):
    repeat_error = {total_findings, unique_fingerprints, recurring_fingerprints,
                    recurrences, repeat_rate, regression_rate, n_versions, versions,
                    clusters:[{fingerprint, kind, n_occurrences, versions, examples}], note}
Single-review-report base_ids report repeat_rate=0 + a note (no cross-version signal possible).

Business nouns / stopwords / thresholds live in references/repeat-error-normalize.json — NOT
here — so no product-line term is hardcoded into framework code. Absent config => generic
normalization only. All stdlib (re, json, hashlib).
"""
import os, re, json, hashlib
import _lib

NAME = "repeat_error"
REQUIRES = ["review_report"]
FIELDS = ["repeat_error"]
ORDER = 60

_CFG_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "..", "references", "repeat-error-normalize.json")

# structural code vocabulary — dimension/rule/factor codes reviewers embed in findings.
# This is a GENERIC pattern (letter-runs + digits), not a business term list.
_CODE_RE = re.compile(r"\bD[0-9]\b|STK[0-9]|LIM[0-9]|CN[0-9]|SM[0-9]|COMP[0-9]|DISP[0-9]"
                      r"|AUTH|AMEND|OWN?\b|E[0-9]|P[0-9]{1,2}\b|M1[0-9]|T[0-9]|D8|R[0-9]{2,3}")

_GENERIC_SUBS = [
    (re.compile(r"PRD-\d{4}-\d{3}"), " <PRD> "),
    (re.compile(r"[§#]\s*[\d.]+"), " <SEC> "),
    (re.compile(r"[~:：]?line\s*\d+", re.I), " <LINE> "),
    (re.compile(r"v\d+", re.I), " <VER> "),
    (re.compile(r"\d+"), " <NUM> "),
    (re.compile(r"[\s　]+"), " "),
]


def _load_cfg():
    try:
        with open(os.path.normpath(_CFG_PATH), encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, json.JSONDecodeError):
        cfg = {}
    cfg.setdefault("business_terms", [])
    cfg.setdefault("stopwords", [])
    cfg.setdefault("index_prefix_regex", r"^\s*(?:[A-Z]+-\d+)\s*[—\-：:]*\s*")
    cfg.setdefault("jaccard_threshold", 0.5)
    cfg.setdefault("min_shingle", 3)
    return cfg


def extract_codes(finding):
    """Structural codes for a finding, from its dimension field + text. Sorted+deduped."""
    hay = (finding.get("dimension", "") or "") + " " + (finding.get("text", "") or "")
    return sorted(set(_CODE_RE.findall(hay)))


def normalize(text, cfg):
    """Normalized text for the SECONDARY (exact-dup) hash. Business-term-agnostic."""
    if not text:
        return ""
    s = re.sub(cfg["index_prefix_regex"], "", text.strip())
    for term in sorted(cfg["business_terms"], key=len, reverse=True):
        if term:
            s = s.replace(term, " <BIZ> ")
    for rx, rep in _GENERIC_SUBS:
        s = rx.sub(rep, s)
    s = re.sub(r"[，。、；：？！\"'“”‘’（）()\[\]【】<>《》,.!?;:]", " ", s)
    toks = [t for t in s.split() if t and t not in cfg["stopwords"]]
    return " ".join(toks).lower().strip()


def _texthash(norm_text):
    return "t:" + hashlib.sha1(norm_text.encode("utf-8")).hexdigest()[:12] if norm_text else "t:empty"


def structural_fingerprint(finding, cfg):
    """Primary fingerprint. If the finding carries structural codes, fingerprint =
    'codes+category' (Sentry: type+frames). If it has NO codes, degrade to the normalized
    text hash so it's never dropped — it simply won't cluster unless text repeats verbatim.
    Returns (fingerprint_str, kind)."""
    codes = extract_codes(finding)
    cat = finding.get("category") or "?"
    if codes:
        return ("s:" + "+".join(codes) + "|" + cat, "structural")
    return (_texthash(normalize(finding.get("text", "") or "", cfg)), "text")


def _report_version_key(pid, source_file):
    """Stable review-version key for recurrence detection.

    A PRD directory can have multiple review rounds (`review-report-v1.md`,
    `review-report-v2.md`) without a new variant directory. Keying only by `pid` hides
    same-PRD v1/v2 recurrence, so the comparison unit is `pid/report-file`.
    """
    name = os.path.basename(source_file or "") or "review-report"
    return f"{pid}/{name}"


def collect(ctx):
    cfg = _load_cfg()
    reports = ctx.get("reports_by_prd", {})
    report_meta = ctx.get("report_meta_by_prd", {})
    canonical_owner = ctx.get("canonical_owner", {})
    base_of = ctx["base_of"]

    by_base = {}
    report_versions_by_base = {}
    variants_by_base = {}
    parse_issues_by_base = {}
    for pid in ctx["prd_ids"]:
        bid = base_of.get(pid, pid)
        variants_by_base.setdefault(bid, set()).add(pid)
        issues = _lib.review_parse_issues(report_meta.get(pid))
        if issues:
            parse_issues_by_base.setdefault(bid, []).extend(issues)
        for meta in report_meta.get(pid, []) or []:
            report_versions_by_base.setdefault(bid, set()).add(
                _report_version_key(pid, meta.get("file")))
        rep = reports.get(pid) or {"findings": []}
        for fd in rep["findings"]:
            q = (fd.get("source_quote") or fd.get("text") or "").strip()
            if not q:
                continue
            fp, kind = structural_fingerprint(fd, cfg)
            report_version = _report_version_key(pid, fd.get("source_file"))
            report_versions_by_base.setdefault(bid, set()).add(report_version)
            by_base.setdefault(bid, []).append({
                "variant": pid, "report_version": report_version,
                "quote": q, "fp": fp, "kind": kind,
                "codes": extract_codes(fd), "category": fd.get("category"),
            })

    out = {}
    for bid in sorted(variants_by_base):
        items = by_base.get(bid, [])
        versions = sorted(
            report_versions_by_base.get(bid) or {it["report_version"] for it in items},
            key=_lib.natural_version_key,
        )
        variants = sorted(variants_by_base.get(bid, set())
                          | {it["variant"] for it in items}
                          | {v.split("/", 1)[0] for v in versions})
        n_versions = len(versions)
        total = len(items)

        # group by fingerprint
        groups = {}
        for it in items:
            groups.setdefault(it["fp"], []).append(it)
        unique_fp = len(groups)

        # a fingerprint recurs if it spans >1 distinct review-report version
        recurring = {fp: mem for fp, mem in groups.items()
                     if len({m["report_version"] for m in mem}) > 1}
        recurrences = sum(len({m["report_version"] for m in mem}) - 1
                          for mem in recurring.values())
        has_parse_issue = bool(parse_issues_by_base.get(bid))
        if n_versions == 0 or has_parse_issue:
            repeat_rate = None
            regression_rate = None
        else:
            repeat_rate = round(recurrences / total, 4) if total else 0.0
            regression_rate = round(len(recurring) / unique_fp, 4) if unique_fp else 0.0

        clusters = []
        for fp, mem in recurring.items():
            vs = sorted({m["report_version"] for m in mem}, key=_lib.natural_version_key)
            clusters.append({
                "fingerprint": fp,
                "kind": mem[0]["kind"],
                "codes": mem[0]["codes"],
                "category": mem[0]["category"],
                "n_occurrences": len(mem),
                "n_versions": len(vs),
                "versions": vs,
                "examples": [m["quote"][:100] for m in mem[:3]],
            })
        clusters.sort(key=lambda c: (-c["n_versions"], -c["n_occurrences"]))

        note = None
        coverage_status = "ok"
        if has_parse_issue:
            coverage_status = "parse_issue"
            note = "one or more review-report versions could not be parsed — recurrence unknown"
        elif n_versions == 0:
            coverage_status = "missing_report"
            note = "no review-report for this base_id — recurrence unknown"
        elif n_versions == 1:
            coverage_status = "single_version"
            note = "single review-report version — no cross-version recurrence signal possible"
        elif total == 0:
            note = "no findings across review-report versions"

        payload = {
            "coverage_status": coverage_status,
            "parse_issues": parse_issues_by_base.get(bid, []),
            "total_findings": total,
            "unique_fingerprints": unique_fp,
            "recurring_fingerprints": len(recurring),
            "recurrences": recurrences,
            "repeat_rate": repeat_rate,
            "regression_rate": regression_rate,
            "n_versions": n_versions,
            "versions": versions,
            "variants": variants,
            "clusters": clusters,
            "note": note,
        }
        owner = canonical_owner.get(bid, bid)
        out[owner] = {"repeat_error": payload}

    return out
