#!/usr/bin/env python3
"""quality_score metric — LLM-as-Judge (model-graded eval) contract.

Reviewer finding *counts* say how many things were wrong; they don't say how *good* the
delivered PRD is. LLM-as-Judge scores the artifact directly against a fixed rubric (4
weighted dimensions mirroring the project's prd-standard), producing a comparable 0–100.

This phase does NOT run a real judge (the executor has no access to a stable, DISTINCT
judging model, and a model grading its own output is biased — the hard different-model rule).
Instead it:
  1. reads the rubric weights from references/quality-judge-rubric.md,
  2. loads a hand-authored SAMPLE judgment (references/quality-judge-sample.json) that proves
     the full data flow: parse -> validate schema -> RE-DERIVE overall from weighted scores
     (never trust the fixture's overall blindly) -> enforce judge_model != generator_model,
  3. emits every other PRD as {value: null, status: "judge_not_wired"} — honest, never 0.

REQUIRES 'deliver' so the score attaches only where a delivered final.md exists (nothing to
judge otherwise). To wire a real judge: implement _judge(prd_text, weights, generator_model).

All stdlib.
"""
import os, re, json

NAME = "quality_score"
REQUIRES = ["deliver"]
FIELDS = ["quality_score"]
ORDER = 70
RUNTIME_STATUS = "contract_only"
RUNTIME_NOTE = "LLM-as-Judge real judge is not wired; only the sample fixture is scored"

_REF_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "..", "references")
_RUBRIC_MD = os.path.join(_REF_DIR, "quality-judge-rubric.md")
_SAMPLE_JSON = os.path.join(_REF_DIR, "quality-judge-sample.json")

# fallback weights if the rubric md can't be parsed (kept in sync with the md table)
_DEFAULT_WEIGHTS = {
    "source_annotation": 0.30, "field_coverage": 0.25,
    "business_language": 0.25, "risk_closure": 0.20,
}
_DIMS = list(_DEFAULT_WEIGHTS.keys())


def load_weights():
    """Parse the rubric weights out of the markdown table (single source of truth). Falls
    back to _DEFAULT_WEIGHTS if the file is unreadable. Keys are the dimension codes."""
    try:
        with open(os.path.normpath(_RUBRIC_MD), encoding="utf-8") as f:
            md = f.read()
    except OSError:
        return dict(_DEFAULT_WEIGHTS)
    weights = {}
    for dim in _DIMS:
        # row like: | R1 | `source_annotation` 来源标注率 | 0.30 | ...
        m = re.search(r"`" + re.escape(dim) + r"`[^|]*\|\s*([01]?\.\d+)\s*\|", md)
        if m:
            weights[dim] = float(m.group(1))
    for dim in _DIMS:
        weights.setdefault(dim, _DEFAULT_WEIGHTS[dim])
    return weights


def derive_overall(scores, weights):
    """Weighted sum -> 0..100. Recomputed here so a fixture (or a future judge) can't smuggle
    an inconsistent overall past us."""
    total_w = sum(weights.get(d, 0) for d in _DIMS)
    if total_w <= 0:
        return None
    s = sum(scores.get(d, 0) * weights.get(d, 0) for d in _DIMS)
    return round(s / total_w)


def band_of(overall):
    if overall is None:
        return None
    if overall >= 85:
        return "L2"
    if overall >= 65:
        return "L1"
    return "L0"


def validate_judgment(j, weights):
    """Validate a single judgment dict against the schema + the different-model rule.
    Returns (ok, normalized_or_error)."""
    if not isinstance(j, dict) or "scores" not in j:
        return False, "missing scores"
    scores = j.get("scores") or {}
    for d in _DIMS:
        v = scores.get(d)
        if not isinstance(v, (int, float)) or not (0 <= v <= 100):
            return False, f"dimension {d} out of range or missing"
    jm = (j.get("judge_model") or "").strip()
    gm = (j.get("generator_model") or "").strip()
    invalid = None
    if jm and gm and jm == gm:
        invalid = "same-model"  # self-grading bias — flagged, not dropped
    overall = derive_overall(scores, weights)
    return True, {
        "scores": {d: scores[d] for d in _DIMS},
        "evidence": j.get("evidence") or {},
        "overall": overall,
        "overall_claimed": j.get("overall"),
        "band": band_of(overall),
        "judge_model": jm or None,
        "generator_model": gm or None,
        "invalid": invalid,
    }


def _judge(prd_text, weights, generator_model):
    """Call slot for a REAL judge. Not wired this phase. Implement to call a DISTINCT model
    with the prompt in references/quality-judge-rubric.md and return the parsed JSON dict."""
    return None


def _load_sample():
    try:
        with open(os.path.normpath(_SAMPLE_JSON), encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError):
        return {}
    return {k: v for k, v in data.items() if not k.startswith("_")}


def collect(ctx):
    weights = load_weights()
    sample = _load_sample()
    root = ctx["root"]
    out = {}
    for pid in ctx["prd_ids"]:
        final_path = os.path.join(root, "docs", "prd", pid, "deliver", "final.md")
        has_final = os.path.isfile(final_path)
        if pid in sample:
            ok, res = validate_judgment(sample[pid], weights)
            if ok:
                res["source"] = "sample_fixture"
                res["status"] = "sample"
                res["has_final"] = has_final
                out[pid] = {"quality_score": res}
            else:
                out[pid] = {"quality_score": {"value": None, "status": "sample_invalid",
                                              "note": res}}
            continue
        # no fixture and no real judge wired -> honest null, not 0
        out[pid] = {"quality_score": {
            "value": None,
            "status": "judge_not_wired" if has_final else "no_final",
            "note": ("delivered final present; real judge not run this phase "
                     "(needs a distinct judge model)" if has_final
                     else "no delivered final doc to judge"),
        }}
    return out
