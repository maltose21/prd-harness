#!/usr/bin/env bash
# Test: @reasoning 块内的技术术语不触发 write-hook BLOCK；正文技术术语仍 BLOCK。
# Uses real hook JSON stdin shape, not CLAUDE_FILE_PATH-only simulation.
set -euo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-write.sh"
fail=0

run_json() {
  local content="$1"
  python3 -c 'import json, sys; print(json.dumps({"tool_input": {"file_path": "docs/prd/PRD-TEST/draft/v1.md", "content": sys.stdin.read()}}))' <<<"$content" | bash "$HOOK"
}

# Case A: 技术术语只出现在 @reasoning 块内 → 应 PASS (exit 0)
a_in='## 3. 功能需求
### 3.1 结算页推档位
<!--@reasoning
decision: 判为决策类-选取型
why: 推卡场景多选一
alt-rejected: 非选取型直接提供既有信息—排除，因 queryVirtualCard 不下放
confidence: 高
-->
- 业务规则：按订单金额推荐档位'
run_json "$a_in"; rc=$?
if [ $rc -eq 0 ]; then echo "PASS A: reasoning 内类名不 BLOCK"; else echo "FAIL A: 期望 exit 0 得 $rc"; fail=1; fi

# Case B: 技术术语出现在正文 → 应 BLOCK (exit 2)
b_in='## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：调用 queryVirtualCard 查卡'
set +e
run_json "$b_in"; rc=$?
set -e
if [ $rc -eq 2 ]; then echo "PASS B: 正文类名仍 BLOCK"; else echo "FAIL B: 期望 exit 2 得 $rc"; fail=1; fi

exit $fail
