#!/usr/bin/env python3
"""Offline retrieval A/B. Does not write usage logs or change production ranking."""
from __future__ import annotations

import argparse
import collections
import json
import math
from pathlib import Path
import re

BENCH_DIR = Path(__file__).resolve().parent
ROOT = BENCH_DIR.parents[2]
KB = ROOT / "knowledge"
FIELDS = (("id", 10.0), ("title", 4.0), ("tags", 3.0), ("summary", 2.0))


def field_text(entry, field):
    value = entry.get(field) or ""
    if isinstance(value, list):
        value = " ".join(map(str, value))
    return str(value).lower()


def baseline(entries, query, limit):
    terms = [x.lower() for x in re.split(r"\s+", query.strip()) if x]
    hits = []
    for entry in entries:
        blob = json.dumps([entry["title"], entry["summary"], entry["tags"], entry["id"]], ensure_ascii=False).lower()
        if all(term in blob for term in terms):
            hits.append(entry)
            if len(hits) >= limit:
                break
    return hits


def tokens(text):
    values = re.findall(r"[a-z0-9_]+", text.lower())
    for chunk in re.findall(r"[㐀-鿿]+", text.lower()):
        values.extend(chunk[i:i + 2] for i in range(max(0, len(chunk) - 1)))
    return values


def candidate(entries, query, limit):
    terms = [x.lower() for x in re.split(r"\s+", query.strip()) if x]
    docs = []
    frequencies = collections.Counter()
    for entry in entries:
        fields = {field: field_text(entry, field) for field, _ in FIELDS}
        doc_tokens = {field: tokens(text) for field, text in fields.items()}
        frequencies.update(set(token for values in doc_tokens.values() for token in values))
        docs.append((entry, fields, doc_tokens))
    query_tokens = tokens(" ".join(terms))
    total = len(docs)
    scored = []
    for entry, fields, doc_tokens in docs:
        score = 0.0
        for field, weight in FIELDS:
            text = fields[field]
            values = doc_tokens[field]
            length = max(1, len(values))
            counts = collections.Counter(values)
            for term in terms:
                if term in text:
                    score += weight
            for token in query_tokens:
                if not counts[token]:
                    continue
                df = frequencies[token]
                idf = math.log(1 + (total - df + 0.5) / (df + 0.5))
                tf = counts[token]
                score += weight * idf * tf * 2.5 / (tf + 1.5 * (0.25 + 0.75 * length / 80))
        if score > 0:
            confidence = 1 if entry.get("confidence") == "confirmed" else 0
            scored.append((score, confidence, entry["id"], entry))
    scored.sort(key=lambda row: (-row[0], -row[1], row[2]))
    return [row[3] for row in scored[:limit]]


def evaluate(entries, cases, algorithm, limit=5):
    rows = []
    for case in cases:
        hits = algorithm(entries, case["query"], limit)
        ids = [entry["id"] for entry in hits]
        required = set(case["required"])
        recalled = required.intersection(ids)
        first_rank = next((ids.index(card_id) + 1 for card_id in case["required"] if card_id in ids), None)
        rows.append({
            "id": case["id"],
            "query": case["query"],
            "returned": ids,
            "required": case["required"],
            "recall": len(recalled) / len(required),
            "first_rank": first_rank,
            "reciprocal_rank": 1 / first_rank if first_rank else 0,
            "source_bytes": sum(int(entry.get("bytes") or 0) for entry in hits),
        })
    return {
        "top5_recall": sum(row["recall"] for row in rows) / len(rows),
        "mrr": sum(row["reciprocal_rank"] for row in rows) / len(rows),
        "mean_source_bytes": sum(row["source_bytes"] for row in rows) / len(rows),
        "cases": rows,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    index = json.loads((KB / "index.json").read_text())
    entries = index["cards"]
    case_data = json.loads((BENCH_DIR / "retrieval-cases.json").read_text())["cases"]
    known = {entry["id"] for entry in entries}
    for case in case_data:
        assert (ROOT / case["evidence_path"]).is_file(), case["evidence_path"]
        assert set(case["required"]) <= known, (case["id"], set(case["required"]) - known)
    before = evaluate(entries, case_data, baseline)
    after = evaluate(entries, case_data, candidate)
    adopt = after["top5_recall"] > before["top5_recall"] and after["mean_source_bytes"] <= before["mean_source_bytes"]
    report = {
        "schema_version": 1,
        "case_count": len(case_data),
        "baseline": before,
        "weighted_bm25_bigram": after,
        "adopt_production_change": adopt,
        "decision_boundary": "仅在 Top-5 召回提高且平均源卡字节不增加时采用；本脚本不执行写库或语义质量评审。",
    }
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
