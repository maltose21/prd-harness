#!/usr/bin/env python3
"""Validate and replay the realprd real-history deterministic baseline."""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

BENCH_DIR = Path(__file__).resolve().parent
ROOT = BENCH_DIR.parents[2]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = json.loads((BENCH_DIR / "manifest.json").read_text(encoding="utf-8"))
    samples = manifest["samples"]
    counts = collections.Counter(sample["label"] for sample in samples)
    errors = []
    if dict(counts) != manifest["expected_counts"]:
        errors.append(f"label counts: {dict(counts)} != {manifest['expected_counts']}")
    ids = [sample["id"] for sample in samples]
    if len(ids) != len(set(ids)):
        errors.append("duplicate sample ids")

    results = []
    for sample in samples:
        path = ROOT / sample["path"]
        evidence = ROOT / sample["evidence_path"]
        actual_hash = sha256(path) if path.is_file() else None
        if actual_hash != sample["sha256"]:
            errors.append(f"{sample['id']}: missing or SHA256 changed")
        if not evidence.is_file():
            errors.append(f"{sample['id']}: missing evidence {sample['evidence_path']}")
        completed = subprocess.run(
            ["bash", str(ROOT / "hooks/validate-prd-l0.sh")],
            env={**os.environ, "PRD_L0_TARGET": str(path), "PYTHONDONTWRITEBYTECODE": "1"},
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        passed = completed.returncode == sample["expected_l0_exit"]
        if not passed:
            errors.append(f"{sample['id']}: L0 exit {completed.returncode}")
        results.append({
            "id": sample["id"],
            "label": sample["label"],
            "expected_l0_exit": sample["expected_l0_exit"],
            "actual_l0_exit": completed.returncode,
            "sha256_ok": actual_hash == sample["sha256"],
            "deterministic_passed": passed,
            "semantic_label_rejudged": False,
        })

    report = {
        "schema_version": 1,
        "benchmark_id": manifest["benchmark_id"],
        "ok": not errors,
        "sample_count": len(samples),
        "label_counts": dict(counts),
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
