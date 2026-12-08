#!/usr/bin/env python3
"""efficiency metric — token / elapsed / cost per PRD, from Claude/Codex sessions.

Migrated from Phase-1 collect.py verbatim, including the canonical-owner de-duplication:
session files usually mention the bare base id (e.g. the project's PRD number without a variant
suffix), so a base_id's shared session pool is attributed to exactly ONE directory; variant
dirs (-final/-rerun/-iso) get null + a pointer, so grand totals don't multiply-count. Cost
uses the _lib price table; unpriced models are excluded and flagged — never guessed.

Requires the 'transcripts' source. When OTEL is available a future otel_efficiency module
can supersede this (higher ORDER wins in render); this file is the file-parse fallback the
board's decision calls for.
"""
NAME = "efficiency"
REQUIRES = ["transcripts"]
FIELDS = ["tokens", "elapsed_seconds", "cost_usd", "cost_flag", "sessions", "assistant_turns", "response_dedup"]
ORDER = 50


def collect(ctx):
    out = {}
    tx_by_prd = ctx.get("tx_by_prd", {})
    canonical_owner = ctx.get("canonical_owner", {})
    for pid in ctx["prd_ids"]:
        base_id = ctx["base_of"].get(pid, pid)
        is_owner = canonical_owner.get(base_id) == pid
        tx = tx_by_prd.get(base_id) if is_owner else None
        if tx:
            elapsed = None
            if tx["ts_min"] is not None and tx["ts_max"] is not None:
                elapsed = round(tx["ts_max"] - tx["ts_min"], 1)
            cost = round(tx["cost_usd"], 4) if tx["cost_priced_turns"] else None
            cost_flag = None
            if tx["cost_unpriced_turns"]:
                cost_flag = (f"{tx['cost_unpriced_turns']} assistant turns on unpriced "
                             f"models excluded from cost (assumption unverified)")
            tokens = {
                "input": tx["input_tokens"], "output": tx["output_tokens"],
                "cache_read": tx["cache_read_tokens"],
                "cache_creation": tx["cache_creation_tokens"],
            }
            out[pid] = {
                "tokens": tokens, "elapsed_seconds": elapsed, "cost_usd": cost,
                "cost_flag": cost_flag, "sessions": tx["sessions"],
                "assistant_turns": tx["assistant_turns"],
                "response_dedup": {k: tx.get(k) for k in ("usage_rows", "duplicates", "unique_responses",
                                   "unidentified_rows", "conflicting_snapshots", "dedup_complete")},
            }
        else:
            if not is_owner and base_id in tx_by_prd:
                cost_flag = f"session metrics counted under canonical owner '{canonical_owner[base_id]}'"
            else:
                cost_flag = "no session file attributed to this PRD"
            out[pid] = {
                "tokens": {"input": None, "output": None, "cache_read": None, "cache_creation": None},
                "elapsed_seconds": None, "cost_usd": None, "cost_flag": cost_flag,
                "sessions": 0, "assistant_turns": 0,
            }
    return out
