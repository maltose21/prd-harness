#!/usr/bin/env python3
"""adoption metric — proxy adoption signal from final.md, meta.yaml status and rerun dirs.

Migrated from Phase-1 (via _lib.parse_status + _lib.adoption_from). Real PRDs have no
machine-readable adoption field, so this is an explicit proxy (documented in the spec).
"""
import os
import _lib

NAME = "adoption"
REQUIRES = ["prd_dirs"]
FIELDS = ["adoption"]
ORDER = 40


def collect(ctx):
    out = {}
    root = ctx["root"]
    for pid in ctx["prd_ids"]:
        status = None
        meta_path = os.path.join(root, "docs", "prd", pid, "meta.yaml")
        if os.path.isfile(meta_path):
            status = _lib.parse_status(meta_path)
        label, evidence = _lib.adoption_from(pid, status, root)
        out[pid] = {"adoption": {"label": label, "evidence": evidence, "raw_status": status}}
    return out
