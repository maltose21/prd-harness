# PRD Quality — LLM-as-Judge Rubric & Prompt Contract

> Consumed by `scripts/metrics/quality_score.py`. This期 defines the rubric + judge prompt +
> the sample-judgment schema, and leaves a wired call slot — it does NOT run real judging
> (see "Must use a different model" below). One sample judgment proves the data flow end to
> end. Rubric dimensions mirror the project's own `prd-standard` so the score means the same
> thing the human Reviewer means.

## Why LLM-as-Judge (and why it's separate from the Reviewer count)

Counting Reviewer findings tells you *how many* things were wrong; it does not tell you *how
good* the delivered PRD is on the axes that matter. LLM-as-Judge (a.k.a. model-graded eval)
scores the artifact directly against a fixed rubric, producing a comparable 0–100 per
dimension across PRDs and over time. It is the standard way to turn "quality" into a number
without a human in the loop for every doc.

## Must use a DIFFERENT model (hard requirement)

The judge MUST be a different model from the one that generated the PRD. A model grading its
own output is biased toward its own choices (self-enhancement bias, well documented in the
LLM-eval literature). Contract: record `judge_model` and `generator_model` in every judgment;
if they are equal, the judgment is marked `invalid: same-model`. This phase does not run the
judge (the executor has no access to a stable, distinct judging model), so real scores are
deferred — the contract, prompt, schema, and call slot are all in place for when one is wired.

## Rubric (4 dimensions, weighted; each 0–100)

| # | dimension | weight | what a 100 looks like | what a 0 looks like |
|---|-----------|--------|-----------------------|---------------------|
| R1 | `source_annotation` 来源标注率 | 0.30 | every field/rule carries a source tag (`[from:…]` / `[已确认]` / `⚠️[需确认]`); nothing invented | claims with no provenance, invented facts |
| R2 | `field_coverage` 字段覆盖 | 0.25 | every input/output/state has business-language定义; value ranges + empty/exception states enumerated | fields named but undefined; missing states |
| R3 | `business_language` 业务语言合规 | 0.25 | zero technical leakage (no class/interface/table/HTTP-code names); pure product language | tech terms leak into the PRD body |
| R4 | `risk_closure` 风险闭环 | 0.20 | every identified risk has a landing (mitigation / owner / explicit accept); no "见到危险事实但无机制" | risks named but left dangling |

`overall = round(Σ weightᵢ × scoreᵢ)`. Bands: **L2 ≥ 85**, **L1 65–84**, **L0 < 65** (advisory
mapping to the project's own L-levels — the judge scores, the band is derived).

## Judge prompt contract (verbatim template the call slot fills)

```
SYSTEM: You are an independent PRD quality judge. You did NOT write this PRD. Score it
against the rubric ONLY on the evidence in the text. Do not reward length or fluency.
Return STRICT JSON matching the schema — no prose outside the JSON.

USER:
<rubric R1..R4 with weights and anchors, injected from this file>

PRD under review (delivered final):
<<<
{prd_final_text}
>>>

Return JSON:
{
  "scores": {"source_annotation": int, "field_coverage": int,
             "business_language": int, "risk_closure": int},
  "evidence": {"source_annotation": "quote/where", ... one per dimension},
  "overall": int,
  "band": "L0|L1|L2",
  "judge_model": "<model id>",
  "generator_model": "<model id or 'unknown'>"
}
```

## Sample-judgment schema (proves the data flow)

`references/quality-judge-sample.json` holds one hand-authored judgment in the exact output
schema above, keyed by `prd_id`. `quality_score.py` loads it, validates the schema, computes
`overall` from the weighted scores (re-derived, not trusted blindly), and emits it for that
PRD tagged `source: "sample_fixture"`. Every other PRD is emitted as
`{value: null, status: "judge_not_wired", note: …}` — honest, never a silent 0.

## Wiring a real judge later (one function)

Fill `quality_score._judge(prd_text, rubric, generator_model)` to call your distinct judge
model with the prompt above and return the parsed JSON. Nothing else changes: the module
already reads final.md, injects the rubric, re-derives `overall`, and enforces the
different-model rule.
