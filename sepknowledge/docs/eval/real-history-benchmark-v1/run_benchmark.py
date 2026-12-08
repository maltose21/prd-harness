#!/usr/bin/env python3
"""Validate the sep real-history semantic benchmark without inventing a hard gate."""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
from pathlib import Path
import sys

BENCH_DIR = Path(__file__).resolve().parent
ROOT = BENCH_DIR.parents[2]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = json.loads((BENCH_DIR / "manifest.json").read_text(encoding="utf-8"))
    evidence_path = ROOT / manifest["evidence_path"]
    evidence_text = evidence_path.read_text(encoding="utf-8") if evidence_path.is_file() else ""
    errors = []
    if "5 坏 2 好" not in evidence_text or "真实坏样本一个没抓到" not in evidence_text:
        errors.append("PROGRESS.md no longer contains the recorded 5-bad/2-good real-sample evidence")

    results = []
    for sample in manifest["samples"]:
        path = ROOT / sample["path"]
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        passed = actual == sample["sha256"] and bool(sample.get("evidence"))
        if not passed:
            errors.append(f"{sample['id']}: path/SHA256/evidence validation failed")
        results.append({
            "id": sample["id"],
            "label": sample["label"],
            "sha256_ok": actual == sample["sha256"],
            "semantic_evaluation": "requires_human_or_independent_reviewer",
        })
    counts = collections.Counter(sample["label"] for sample in manifest["samples"])
    if dict(counts) != manifest["expected_counts"]:
        errors.append(f"label counts: {dict(counts)} != {manifest['expected_counts']}")
    ids = [sample["id"] for sample in manifest["samples"]]
    if len(ids) != len(set(ids)):
        errors.append("duplicate sample ids")
    report = {
        "schema_version": 1,
        "benchmark_id": manifest["benchmark_id"],
        "ok": not errors,
        "sample_count": len(manifest["samples"]),
        "label_counts": dict(counts),
        "manifest_integrity_passed": not errors,
        "semantic_evaluation_executed": False,
        "quality_boundary": manifest["quality_boundary"],
        "errors": errors,
        "results": results,
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    sys.stdout.write(rendered)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
