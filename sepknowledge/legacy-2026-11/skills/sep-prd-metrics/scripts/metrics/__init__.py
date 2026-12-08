#!/usr/bin/env python3
"""metrics registry — plugin discovery for prd-metrics.

Each metric is a module in this directory exposing:
    NAME      : str            unique metric key
    REQUIRES  : list[str]      probe source names it needs (see probe.py)
    FIELDS    : list[str]      record keys it populates (nulled when skipped)
    collect(ctx) -> {prd_id: {field: value, ...}, ...}

To ADD a metric: drop a new `<name>.py` here with those four names. It is auto-discovered —
no edit to collect.py or render_html.py required. Modules whose file name starts with '_'
are treated as private helpers and skipped by discovery.

discover() returns the module objects; run_all(ctx) applies them against a probe manifest,
returning per-PRD fields plus a per-PRD `_skipped` map for metrics whose sources are absent.
"""
import os
import importlib.util


def discover():
    """Import every non-private *.py in this dir that exposes NAME + REQUIRES + collect.
    Returned sorted by an optional ORDER attribute (default 100), then NAME, for stable
    output. Discovery is filesystem-driven: adding a file adds a metric."""
    here = os.path.dirname(os.path.abspath(__file__))
    mods = []
    for fn in sorted(os.listdir(here)):
        if not fn.endswith(".py") or fn.startswith("_"):
            continue
        path = os.path.join(here, fn)
        modname = "prdmetrics_metric_" + fn[:-3]
        spec = importlib.util.spec_from_file_location(modname, path)
        mod = importlib.util.module_from_spec(spec)
        try:
            spec.loader.exec_module(mod)
        except Exception as e:  # a broken plugin must not kill the whole run
            import sys
            sys.stderr.write(f"WARN: metric module {fn} failed to import: {e}\n")
            continue
        if all(hasattr(mod, a) for a in ("NAME", "REQUIRES", "collect")):
            mods.append(mod)
    mods.sort(key=lambda m: (getattr(m, "ORDER", 100), m.NAME))
    return mods


def module_availability(mod, available):
    """(is_available, missing_sources) for a module given the probe's available set."""
    missing = [r for r in mod.REQUIRES if r not in available]
    return (not missing), missing


def run_all(ctx):
    """Run every discovered metric against ctx. ctx must carry:
        ctx['prd_ids']      : list of prd ids (defines the record set)
        ctx['available']    : set of available probe source names
    Returns (per_prd, meta) where:
        per_prd[pid] = merged fields from all metrics + '_skipped' dict for absent ones
        meta = {'metrics': [{name, requires, available, missing, fields}], ...}
    A skipped metric writes null to each of its FIELDS and records
        per_prd[pid]['_skipped'][NAME] = '缺 <src1,src2>'
    so a missing source is never silently a 0."""
    mods = discover()
    prd_ids = ctx["prd_ids"]
    available = ctx["available"]
    per_prd = {pid: {"_skipped": {}} for pid in prd_ids}
    meta_metrics = []
    for mod in mods:
        ok, missing = module_availability(mod, available)
        fields = list(getattr(mod, "FIELDS", []))
        entry = {"name": mod.NAME, "requires": list(mod.REQUIRES),
                 "available": ok, "missing": missing, "fields": fields,
                 "runtime_status": getattr(mod, "RUNTIME_STATUS", "active"),
                 "runtime_note": getattr(mod, "RUNTIME_NOTE", "")}
        meta_metrics.append(entry)
        if not ok:
            note = "缺 " + ",".join(missing)
            for pid in prd_ids:
                for f in fields:
                    per_prd[pid][f] = None
                per_prd[pid]["_skipped"][mod.NAME] = note
            continue
        result = mod.collect(ctx) or {}
        for pid in prd_ids:
            vals = result.get(pid, {})
            for f in fields:
                per_prd[pid][f] = vals.get(f)
            # allow modules to emit extra keys beyond declared FIELDS
            for k, v in vals.items():
                if k not in fields:
                    per_prd[pid][k] = v
    return per_prd, {"metrics": meta_metrics}
