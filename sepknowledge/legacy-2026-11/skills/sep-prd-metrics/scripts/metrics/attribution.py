#!/usr/bin/env python3
"""attribution metric — 6-category rollup of every finding + per-finding category tag.

Migrated from Phase-1: each finding is classified into exactly one of the 6 spec
categories (input_inaccurate / skill_harness_weak / kb_gap / planning_weak / pm_preference
/ gate_uncovered) via _lib.classify_finding. Emits the per-PRD category_breakdown rollup
and the enriched findings list (category + category_signal + source_quote attached).
"""
import _lib

NAME = "attribution"
REQUIRES = ["review_report"]
FIELDS = ["category_breakdown", "findings", "attribution_report_missing",
          "attribution_report_parse_issue"]
ORDER = 20


def collect(ctx):
    out = {}
    reports = ctx.get("reports_by_prd", {})
    report_meta = ctx.get("report_meta_by_prd", {})
    for pid in ctx["prd_ids"]:
        if not report_meta.get(pid):
            out[pid] = {
                "category_breakdown": None,
                "findings": [],
                "attribution_report_missing": True,
                "attribution_report_parse_issue": False,
            }
            continue
        rep = reports.get(pid) or {"findings": []}
        findings = rep["findings"]
        parse_issue = bool(_lib.review_parse_issues(report_meta.get(pid)))
        cat_rollup = {}
        for fd in findings:
            cat, signal = _lib.classify_finding(fd)
            fd["category"] = cat
            fd["category_signal"] = signal
            fd["source_quote"] = (fd.get("text") or "").strip()
            cat_rollup[cat] = cat_rollup.get(cat, 0) + 1
        out[pid] = {
            "category_breakdown": None if parse_issue else cat_rollup,
            "findings": findings,
            "attribution_report_missing": False,
            "attribution_report_parse_issue": parse_issue,
        }
    return out
