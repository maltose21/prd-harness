#!/usr/bin/env python3
"""rounds metric — Writer-Reviewer convergence round count from process/metrics.md.

Migrated from Phase-1 verbatim (via _lib.parse_rounds). None when the file is absent or
the round count can't be found — never a silent 0.
"""
import os, glob
import _lib

NAME = "rounds"
REQUIRES = ["process_metrics"]
FIELDS = ["writer_reviewer_rounds"]
ORDER = 30


def collect(ctx):
    out = {}
    root = ctx["root"]
    for pid in ctx["prd_ids"]:
        rounds = None
        prd_dir = os.path.join(root, "docs", "prd", pid)
        for mp in glob.glob(os.path.join(prd_dir, "process", "metrics.md")):
            r = _lib.parse_rounds(mp)
            if r is not None:
                rounds = r
                break
        out[pid] = {"writer_reviewer_rounds": rounds}
    return out
