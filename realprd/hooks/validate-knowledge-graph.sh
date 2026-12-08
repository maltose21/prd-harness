#!/usr/bin/env bash
# Deterministic knowledge graph consistency validator.
# Exit 0 = graph structurally matches current knowledge source IDs.
# Exit 1 = graph has dangling/legacy/missing references.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="${REALPRD_ROOT:-$(cd "$SCRIPT_DIR/.." && pwd)}"

python3 - "$REPO_ROOT" <<'PY'
from __future__ import annotations

import re
import sys
from pathlib import Path

repo = Path(sys.argv[1])
graph_path = repo / "knowledge/_meta/graph.md"
business_path = repo / "knowledge/domain/business-rules.md"
constitution_path = repo / "knowledge/domain/card-platform-constitution.md"
learned_path = repo / "knowledge/domain/learned-rules.md"
modules_global_path = repo / "knowledge/modules/global.md"

errors: list[str] = []
for path in (graph_path, business_path, constitution_path, learned_path, modules_global_path):
    if not path.is_file():
        errors.append(f"missing required file: {path.relative_to(repo)}")

if errors:
    print("❌ 知识图谱校验失败")
    print("\n".join(errors))
    raise SystemExit(1)

graph = graph_path.read_text(errors="ignore")
business = business_path.read_text(errors="ignore")
constitution = constitution_path.read_text(errors="ignore")
learned = learned_path.read_text(errors="ignore")
modules_global = modules_global_path.read_text(errors="ignore")

legacy_ids = sorted(set(re.findall(r"\bBR-[A-Z]-\d{3}\b", graph)))
if legacy_ids:
    errors.append("graph.md still uses legacy BR-* rule ids: " + ", ".join(legacy_ids))

legacy_labels = ["幂等保障", "对账键", "IDEM"]
stale_labels = [label for label in legacy_labels if label in graph]
if stale_labels:
    errors.append("graph.md still uses stale labels: " + ", ".join(stale_labels))

business_ids = set(re.findall(r"^\|\s*([GSRTZM]\d+)\s*\|", business, flags=re.M))
graph_business_ids = set(re.findall(r"(?<![A-Z0-9-])([GSRTZM]\d+)(?![A-Z0-9-])", graph))
missing_graph_rules = sorted(business_ids - graph_business_ids)
unknown_graph_rules = sorted(graph_business_ids - business_ids)
if missing_graph_rules:
    errors.append("business-rules.md ids missing from graph.md: " + ", ".join(missing_graph_rules))
if unknown_graph_rules:
    errors.append("graph.md references unknown business rule ids: " + ", ".join(unknown_graph_rules))

constitution_count = len(re.findall(r"^\d+\. \*\*", constitution, flags=re.M))
expected_constitution_ids = {f"CONST-{idx:03d}" for idx in range(1, constitution_count + 1)}
graph_constitution_ids = set(re.findall(r"\bCONST-\d{3}\b", graph))
missing_constitution = sorted(expected_constitution_ids - graph_constitution_ids)
unknown_constitution = sorted(graph_constitution_ids - expected_constitution_ids)
if missing_constitution:
    errors.append("constitution principles missing from graph.md: " + ", ".join(missing_constitution))
if unknown_constitution:
    errors.append("graph.md references unknown constitution ids: " + ", ".join(unknown_constitution))

learned_ids = set(re.findall(r"^###\s*(LR-\d{3})", learned, flags=re.M))
graph_learned_ids = set(re.findall(r"\bLR-\d{3}\b", graph))
unknown_learned = sorted(graph_learned_ids - learned_ids)
unmapped_learned = sorted(learned_ids - graph_learned_ids)
if unknown_learned:
    errors.append("graph.md references unknown learned rule ids: " + ", ".join(unknown_learned))

module_slugs: set[str] = set()
for line in modules_global.splitlines():
    if not line.startswith("|"):
        continue
    cells = [cell.strip() for cell in line.strip("|").split("|")]
    if len(cells) >= 2 and re.fullmatch(r"[a-z][a-z-]+", cells[1]):
        module_slugs.add(cells[1])
expected_module_ids = {f"MOD-{slug}" for slug in module_slugs} | {"MOD-global"}
graph_module_ids = set(re.findall(r"\bMOD-[a-z-]+\b", graph))
missing_modules = sorted(expected_module_ids - graph_module_ids)
unknown_modules = sorted(graph_module_ids - expected_module_ids)
if missing_modules:
    errors.append("module ids missing from graph.md: " + ", ".join(missing_modules))
if unknown_modules:
    errors.append("graph.md references unknown module ids: " + ", ".join(unknown_modules))

if errors:
    print("❌ 知识图谱校验失败")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)

print(
    "✅ 知识图谱校验通过："
    f"业务规则 {len(business_ids)} 条、宪法原则 {constitution_count} 条、"
    f"已映射学习规则引用 {len(graph_learned_ids)} 条、模块 {len(expected_module_ids)} 个结构一致。"
)
if unmapped_learned:
    print("⚠️ 知识图谱提示：learned-rules.md 中未映射到 graph.md 的规则：" + ", ".join(unmapped_learned))
PY
