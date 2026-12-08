#!/usr/bin/env bash
# Test suite for hooks/check-knowledge-postwrite.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOK="$SCRIPT_DIR/hooks/check-knowledge-postwrite.sh"
PASS=0
FAIL=0

check() {
  local desc="$1" cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc"
    FAIL=$((FAIL + 1))
  fi
}

run_json() {
  local file="$1"
  python3 - <<'PY' "$file" | "$HOOK"
import json
import sys
print(json.dumps({"tool_input": {"file_path": sys.argv[1]}}))
PY
}

run_json_camel() {
  local file="$1"
  python3 - <<'PY' "$file" | "$HOOK"
import json
import sys
print(json.dumps({"toolInput": {"filePath": sys.argv[1]}}))
PY
}

run_json_top_level() {
  local file="$1"
  python3 - <<'PY' "$file" | "$HOOK"
import json
import sys
print(json.dumps({"file_path": sys.argv[1]}))
PY
}

echo "=== Test Suite: knowledge postwrite hook ==="

check "hook exists" 'test -x "$HOOK"'
check "non-knowledge path is silent" 'test -z "$(CLAUDE_FILE_PATH="README.md" "$HOOK")"'
check "core write runs focused format boundary session scans" 'out=$(CLAUDE_FILE_PATH="knowledge/core/recommendation.md" "$HOOK"); [[ "$out" == *"知识写后健康检查"* && "$out" == *"路径类型：Core 事实层"* && "$out" == *"[format]"* && "$out" == *"当前范围 core/recommendation.md"* && "$out" == *"[boundary]"* && "$out" == *"[session]"* && "$out" != *"[graph]"* ]]'
check "graph source domain write runs graph session" 'out=$(CLAUDE_FILE_PATH="knowledge/domain/business-rules.md" "$HOOK"); [[ "$out" == *"路径类型：Product 规则/术语层"* && "$out" == *"[boundary]"* && "$out" == *"[graph]"* && "$out" == *"[session]"* && "$out" != *"[format]"* ]]'
check "process write skips unrelated graph and format scans" 'out=$(CLAUDE_FILE_PATH="knowledge/process/reality-grounding.md" "$HOOK"); [[ "$out" == *"路径类型：流程/模板层"* && "$out" == *"[boundary]"* && "$out" == *"[session]"* && "$out" != *"[graph]"* && "$out" != *"[format]"* ]]'
check "template write avoids unrelated boundary findings" 'out=$(CLAUDE_FILE_PATH="knowledge/templates/draft-template.md" "$HOOK"); [[ "$out" == *"当前范围 templates/draft-template.md"* && "$out" == *"✅ 未发现"* && "$out" != *"Product 层技术实现口径"* && "$out" != *"LR-005"* ]]'
check "code-context write uses Core evidence route" 'out=$(CLAUDE_FILE_PATH="knowledge/code-context/index.md" "$HOOK"); [[ "$out" == *"路径类型：Core 证据/研发文档层"* && "$out" == *"/sync-core"* && "$out" == *"[boundary]"* && "$out" == *"[session]"* && "$out" != *"[graph]"* && "$out" != *"[format]"* ]]'
check "meta freshness write only runs session" 'out=$(CLAUDE_FILE_PATH="knowledge/_meta/freshness.yaml" "$HOOK"); [[ "$out" == *"路径类型：知识状态/元数据层"* && "$out" == *"[session]"* && "$out" != *"[boundary]"* && "$out" != *"[graph]"* && "$out" != *"[format]"* ]]'
check "product-fact write avoids unrelated format findings" 'out=$(CLAUDE_FILE_PATH="knowledge/product-facts/recharge.md" "$HOOK"); [[ "$out" == *"[format]"* && "$out" == *"当前范围 product-facts/recharge.md"* && "$out" != *"product-facts/claim-fund.md"* && "$out" != *"product-facts/meal-card.md"* ]]'
check "JSON hook payload is supported" 'out=$(run_json "knowledge/product-facts/recharge.md"); [[ "$out" == *"knowledge/product-facts/recharge.md"* ]]'
check "camelCase toolInput payload is supported" 'out=$(run_json_camel "knowledge/product-facts/recharge.md"); [[ "$out" == *"knowledge/product-facts/recharge.md"* ]]'
check "top-level JSON payload is supported" 'out=$(run_json_top_level "knowledge/product-facts/recharge.md"); [[ "$out" == *"knowledge/product-facts/recharge.md"* ]]'
check "advisory summaries preserve routing lines" 'grep -q "告警分流" "$HOOK" && grep -q "建议：" "$HOOK"'
check "advisory summaries expose scan exit status" 'grep -q "状态：exit" "$HOOK" && out=$(CLAUDE_FILE_PATH="knowledge/product-facts/recharge.md" "$HOOK"); [[ "$out" == *"[boundary] 状态：exit"* ]]'
check "findings remain advisory exit 0" 'CLAUDE_FILE_PATH="knowledge/product-facts/recharge.md" "$HOOK" >/dev/null'
check "advisory output routes owning commands" 'out=$(CLAUDE_FILE_PATH="knowledge/product-facts/recharge.md" "$HOOK"); [[ "$out" == *"Product/Domain 修复按证据来源走 /learn、/distill、/intake"* && "$out" == *"只有终版 PRD 已评审通过且上线落地才走 /harvest"* ]]'
check "module global graph advisory hints are preserved" 'grep -q "知识图谱提示" "$HOOK" && out=$(CLAUDE_FILE_PATH="knowledge/modules/global.md" "$HOOK"); [[ "$out" == *"[graph]"* && "$out" == *"知识图谱提示"* ]]'
check "learned-rules focused boundary stays scoped without stale active references" 'out=$(CLAUDE_FILE_PATH="knowledge/domain/learned-rules.md" "$HOOK"); [[ "$out" == *"[boundary]"* && "$out" == *"[graph]"* && "$out" != *"knowledge-interview"* && "$out" != *"Product 层技术实现口径（51 项）"* ]]'

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
