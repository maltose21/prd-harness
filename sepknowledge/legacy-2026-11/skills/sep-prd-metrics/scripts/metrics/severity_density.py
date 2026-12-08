#!/usr/bin/env python3
"""severity_density metric — SonarQube-style defect density + quality gate.

SonarQube doesn't just count issues; it (1) grades them by severity (blocker/critical/…),
(2) normalizes by size into a DENSITY (issues per KLOC), and (3) applies a GATE — a pass/fail
verdict from thresholds (e.g. "0 blockers, density below X"). We do the analogous thing for
PRDs, reusing the 🔴/🟡/🟢 grading the quality metric already produces:

  size          = lines of the delivered final.md (probed; only counted when a final exists)
  density       = corrections per 100 lines  (weighted: 🔴×3 + 🟡×1 + 🟢×0.3, like SonarQube's
                  severity-weighted debt — a red is worth more than a green)
  gate          = FAIL if any 🔴, else WARN if weighted density > warn_threshold, else PASS

Thresholds live in references/severity-gate.json (tunable per project); absent => sane
defaults. REQUIRES 'deliver' so density is only computed where there's a sized artifact —
a PRD with findings but no final.md reports density=null + SKIP/FAIL reason (never a fake 0/PASS).

All stdlib. No business-line names.
"""
import os, json
import _lib

NAME = "severity_density"
REQUIRES = ["deliver", "review_report"]
FIELDS = ["severity_density"]
ORDER = 80

_GATE_CFG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                         "..", "references", "severity-gate.json")

_DEFAULTS = {
    "weights": {"red": 3.0, "yellow": 1.0, "green": 0.3},
    "size_unit": 100,          # per how many lines
    "warn_density": 2.0,       # weighted corrections per size_unit lines -> WARN
    "fail_density": 5.0,       # weighted corrections per size_unit lines -> FAIL (size-based)
    "fail_on_any_red": True,   # any 🔴 -> gate FAIL regardless of density
}


def load_cfg():
    try:
        with open(os.path.normpath(_GATE_CFG), encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, json.JSONDecodeError):
        cfg = {}
    merged = dict(_DEFAULTS)
    for k, v in cfg.items():
        if k.startswith("_"):
            continue
        merged[k] = v
    merged["weights"] = {**_DEFAULTS["weights"], **(cfg.get("weights") or {})}
    return merged


def _count_lines(path):
    try:
        with open(path, encoding="utf-8") as f:
            return sum(1 for _ in f)
    except OSError:
        return None


def gate_verdict(sev, weighted_density, cfg):
    """Return (gate, reasons[]). FAIL on any red (if configured) or density over fail; else
    WARN over warn; else PASS."""
    reasons = []
    red = sev.get("red", 0)
    gate = "PASS"
    if cfg["fail_on_any_red"] and red > 0:
        gate = "FAIL"
        reasons.append(f"{red} 个🔴严重纠错(硬门禁: 任意🔴即 FAIL)")
    if weighted_density is not None:
        if weighted_density > cfg["fail_density"]:
            gate = "FAIL"
            reasons.append(f"加权密度 {weighted_density} > FAIL 阈值 {cfg['fail_density']}")
        elif weighted_density > cfg["warn_density"] and gate != "FAIL":
            gate = "WARN"
            reasons.append(f"加权密度 {weighted_density} > WARN 阈值 {cfg['warn_density']}")
    if not reasons:
        reasons.append("无🔴且密度在阈值内")
    return gate, reasons


def collect(ctx):
    cfg = load_cfg()
    w = cfg["weights"]
    unit = cfg["size_unit"]
    root = ctx["root"]
    reports = ctx.get("reports_by_prd", {})
    report_meta = ctx.get("report_meta_by_prd", {})
    out = {}
    for pid in ctx["prd_ids"]:
        report_missing = not bool(report_meta.get(pid))
        parse_issues = _lib.review_parse_issues(report_meta.get(pid))
        rep = reports.get(pid) or {"findings": []}
        findings = rep["findings"]
        sev = {"red": 0, "yellow": 0, "green": 0, "unknown": 0}
        for f in findings:
            s = f.get("severity")
            sev[s if s in sev else "unknown"] += 1

        final_path = os.path.join(root, "docs", "prd", pid, "deliver", "final.md")
        size = _count_lines(final_path) if os.path.isfile(final_path) else None

        weighted = (sev["red"] * w["red"] + sev["yellow"] * w["yellow"]
                    + sev["green"] * w["green"])
        if report_missing:
            weighted_density = None
            raw_density = None
            density_note = "no review-report — quality findings unknown, density not computed"
            gate = "SKIP"
            reasons = [density_note]
        elif parse_issues:
            weighted_density = None
            raw_density = None
            density_note = "review-report parse issue — quality findings unknown, density not computed"
            gate = "SKIP"
            reasons = [density_note]
        elif size and size > 0:
            weighted_density = round(weighted / size * unit, 3)
            raw_density = round(len(findings) / size * unit, 3)
            density_note = None
            gate, reasons = gate_verdict(sev, weighted_density, cfg)
        else:
            weighted_density = None
            raw_density = None
            density_note = ("no delivered final doc — size unknown, density not computed "
                            "(gate still evaluates 🔴 rule)")
            if cfg["fail_on_any_red"] and sev["red"] > 0:
                gate = "FAIL"
                reasons = [f"{sev['red']} 个🔴严重纠错(硬门禁: 任意🔴即 FAIL)", density_note]
            else:
                gate = "SKIP"
                reasons = [density_note]
        out[pid] = {"severity_density": {
            "size_lines": size,
            "size_unit": unit,
            "severity": sev,
            "weighted_corrections": round(weighted, 3),
            "weighted_density": weighted_density,
            "raw_density": raw_density,
            "gate": gate,
            "gate_reasons": reasons,
            "density_note": density_note,
            "quality_report_missing": report_missing,
            "quality_report_parse_issue": bool(parse_issues),
            "quality_report_parse_issues": parse_issues,
        }}
    return out
