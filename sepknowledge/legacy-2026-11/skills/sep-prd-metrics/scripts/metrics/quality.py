#!/usr/bin/env python3
"""quality metric — Reviewer correction count + quality level (L0/L1/L2) + severity split.

correction_count = total findings across all report versions of a PRD; quality_level = the
latest review-report version's L-level (natural version order: v2 < v10); severity =
red/yellow/green/unknown counts. Reads pre-parsed reports from ctx['reports_by_prd'].
"""
import _lib

NAME = "quality"
REQUIRES = ["review_report"]
FIELDS = ["quality_level", "correction_count", "severity", "quality_report_missing",
          "quality_report_parse_issue", "quality_report_parse_issues"]
ORDER = 10


def collect(ctx):
    out = {}
    reports = ctx.get("reports_by_prd", {})
    report_meta = ctx.get("report_meta_by_prd", {})
    for pid in ctx["prd_ids"]:
        if not report_meta.get(pid):
            out[pid] = {
                "quality_level": None,
                "correction_count": None,
                "severity": {"red": 0, "yellow": 0, "green": 0, "unknown": 0},
                "quality_report_missing": True,
                "quality_report_parse_issue": False,
                "quality_report_parse_issues": [],
            }
            continue
        rep = reports.get(pid) or {"level": None, "findings": []}
        findings = rep["findings"]
        parse_issues = _lib.review_parse_issues(report_meta.get(pid))
        if parse_issues:
            red = yellow = green = unknown = 0
        else:
            red = sum(1 for f in findings if f["severity"] == "red")
            yellow = sum(1 for f in findings if f["severity"] == "yellow")
            green = sum(1 for f in findings if f["severity"] == "green")
            unknown = sum(1 for f in findings if f["severity"] is None)
        out[pid] = {
            "quality_level": rep["level"],
            "correction_count": None if parse_issues else len(findings),
            "severity": {"red": red, "yellow": yellow, "green": green, "unknown": unknown},
            "quality_report_missing": False,
            "quality_report_parse_issue": bool(parse_issues),
            "quality_report_parse_issues": parse_issues,
        }
    return out
