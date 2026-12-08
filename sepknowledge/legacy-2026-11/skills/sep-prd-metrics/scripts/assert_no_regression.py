#!/usr/bin/env python3
"""assert_no_regression.py — prove Phase-2 migration didn't change Phase-1 metric values.

Compares two collect.py outputs on the INTERSECTION of prd_ids (so PRD dirs added to disk
by an external process after the baseline was captured can't create false regressions).
For every shared PRD, the three death-rule fields must match exactly:
    correction_count, quality_level, cost_usd

Usage: python3 assert_no_regression.py <baseline.json> <current.json>
Exit 0 + 'PASS' if every shared PRD matches; exit 1 + a diff table otherwise.
"""
import sys, json


def load_by_id(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    return {p["prd_id"]: p for p in data}


def main():
    if len(sys.argv) != 3:
        sys.stderr.write("usage: assert_no_regression.py <baseline.json> <current.json>\n")
        sys.exit(2)
    base = load_by_id(sys.argv[1])
    cur = load_by_id(sys.argv[2])
    shared = sorted(set(base) & set(cur))
    only_base = sorted(set(base) - set(cur))
    only_cur = sorted(set(cur) - set(base))
    fields = ["correction_count", "quality_level", "cost_usd"]
    diffs = []
    for pid in shared:
        for fld in fields:
            b, c = base[pid].get(fld), cur[pid].get(fld)
            if b != c:
                diffs.append((pid, fld, b, c))
    print(f"baseline PRDs: {len(base)}  current PRDs: {len(cur)}  shared: {len(shared)}")
    if only_base:
        print(f"only in baseline (dropped): {only_base}")
    if only_cur:
        print(f"only in current (added post-baseline, not a regression): {only_cur}")
    if diffs:
        print("REGRESSION — fields changed on shared PRDs:")
        print(f"  {'PRD':<28}{'field':<20}{'baseline':<14}current")
        for pid, fld, b, c in diffs:
            print(f"  {pid:<28}{fld:<20}{str(b):<14}{c}")
        sys.exit(1)
    print(f"PASS — all {len(shared)} shared PRDs identical on {fields}")


if __name__ == "__main__":
    main()
