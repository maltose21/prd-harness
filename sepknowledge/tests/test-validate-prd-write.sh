#!/usr/bin/env bash
# Test suite for hooks/validate-prd-write.sh
# Run: bash tests/test-validate-prd-write.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VALIDATOR="$SCRIPT_DIR/common/hooks/validate-prd-write.sh"
FIXTURES="$SCRIPT_DIR/tests/fixtures"
PASS=0
FAIL=0

unset CODEX_FILE_PATH CLAUDE_FILE_PATH

assert_exit() {
  local desc="$1" file="$2" expected="$3"
  unset CODEX_FILE_PATH
  export CLAUDE_FILE_PATH="$file"
  local actual
  set +e
  "$VALIDATOR" < "$file" 2>/dev/null
  actual=$?
  set -e
  if [ "$actual" -eq "$expected" ]; then
    echo "  ✅ PASS: $desc (exit=$actual)"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (expected=$expected, got=$actual)"
    FAIL=$((FAIL + 1))
  fi
}

assert_stderr_contains() {
  local desc="$1" file="$2" pattern="$3"
  unset CODEX_FILE_PATH
  export CLAUDE_FILE_PATH="$file"
  local stderr_output
  set +e
  stderr_output=$("$VALIDATOR" < "$file" 2>&1 >/dev/null)
  set -e
  if echo "$stderr_output" | grep -qE "$pattern"; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (stderr missing pattern)"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: validate-prd-write.sh ==="
echo ""

echo "--- Group 1: Non-PRD files always pass ---"
export CLAUDE_FILE_PATH="domains/finance/knowledge/system-overview.md"
set +e; "$VALIDATOR" < /dev/null 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: non-PRD path passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: non-PRD path should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="README.md"
set +e; "$VALIDATOR" < /dev/null 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: README.md passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: README.md should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 2: Clean PRD passes ---"
export CLAUDE_FILE_PATH="docs/prd/test-001/draft/v1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-clean.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: clean PRD content passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: clean PRD content should pass (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

unset CLAUDE_FILE_PATH
export CODEX_FILE_PATH="docs/prd/test-001/draft/v1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-clean.md" 2>/dev/null; rc=$?; set -e
unset CODEX_FILE_PATH
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: clean PRD passes with CODEX_FILE_PATH (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: CODEX_FILE_PATH should be honored (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 3: Dirty PRD blocked ---"
export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: dirty PRD blocked (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: dirty PRD should be blocked (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

# Check stderr contains specific violations
export CLAUDE_FILE_PATH="docs/prd/test-002/draft/v1.md"
stderr_out=$("$VALIDATOR" < "$FIXTURES/prd-dirty.md" 2>&1 >/dev/null || true)

if echo "$stderr_out" | grep -q "PointExchangeService\|ExchangeStrategy\|StockShardService\|CouponFacadeProvider"; then
  echo "  ✅ PASS: reports Java class names"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report Java class names"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "HTTP\|200\|500"; then
  echo "  ✅ PASS: reports HTTP codes"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report HTTP codes"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "exchange_order" && echo "$stderr_out" | grep -q "stock_append_task"; then
  echo "  ✅ PASS: reports table names"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report table names"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "/api/"; then
  echo "  ✅ PASS: reports API paths"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report API paths"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "积分商城禁止类名"; then
  echo "  ✅ PASS: reports domain-specific banned names"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report domain-specific banned names"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "Java类型声明"; then
  echo "  ✅ PASS: reports Java type declarations"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report Java type declarations"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "业务伪装技术词" && echo "$stderr_out" | grep -q "软删"; then
  echo "  ✅ PASS: reports soft technical terms"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report soft technical terms"
  FAIL=$((FAIL + 1))
fi

if echo "$stderr_out" | grep -q "状态机" && echo "$stderr_out" | grep -q "worker"; then
  echo "  ✅ PASS: reports implementation wording"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: should report implementation wording"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 4: Edge cases (should pass, no false positives) ---"
export CLAUDE_FILE_PATH="docs/prd/test-003/draft/v1.md"
set +e; "$VALIDATOR" < "$FIXTURES/prd-edge.md" 2>/dev/null; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: edge case PRD passes (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: edge case PRD should pass (exit=$rc)"
  stderr_debug=$("$VALIDATOR" < "$FIXTURES/prd-edge.md" 2>&1 >/dev/null || true)
  echo "    stderr: $stderr_debug"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-gap/process/gap-evidence-v1.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# gap evidence
- 原始证据：ActivityLimitTypeEnum.java:123 / exchange_order 表
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: process gap-evidence permits raw code evidence (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: process gap-evidence should not be treated as PRD正文 (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-gap/draft/review-report-v1.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# review report
- Reviewer 证据：ActivityLimitTypeEnum.java:123 / exchange_order 表 / worker 状态机。
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: review-report permits raw code evidence (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: review-report should not be treated as PRD正文 (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-gap/extract/baseline-code-facts.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# baseline code facts
- Controller：ActivityLimitTypeEnum.java:123 / exchange_order 表 / RPC worker。
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: extract evidence files permit raw code evidence (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: extract evidence files should not be treated as PRD正文 (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-gap/extract/v1.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# extract
- 原始证据：ActivityLimitTypeEnum.java:123 / exchange_order 表
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: extract正文仍拦截 raw code evidence (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: extract正文应禁止 raw code evidence (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 5: deliver §3A 引用真实渲染原型正常放过 ---"
VALID_PNG_DIR="$(mktemp -d)"
trap 'rm -rf "$VALID_PNG_DIR"' EXIT
VALID_PNG="$VALID_PNG_DIR/docs/prototypes/test-real/frame-01.png"
mkdir -p "$(dirname "$VALID_PNG")"
python3 - "$VALID_PNG" <<'PY'
from pathlib import Path
import base64
import sys

Path(sys.argv[1]).write_bytes(base64.b64decode(
    'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/p9sAAAAASUVORK5CYII='
))
PY
printf '<html><body>prototype evidence</body></html>\n' > "${VALID_PNG%.png}.html"
deliver_real_content="$(cat "$FIXTURES/deliver-real-proto.md")"
# 真实 PNG 原型截图 → 放过(exit 0)
export CLAUDE_FILE_PATH="docs/prd/test-real/deliver/final.md"
set +e; CLAUDE_PROJECT_DIR="$VALID_PNG_DIR" "$VALIDATOR" <<< "$deliver_real_content" >/dev/null 2>&1; rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: 真实 PNG 原型截图放过 (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 真实 PNG 原型截图应放过 (expected=0, got=$rc)"
  rd=$("$VALIDATOR" <<< "$deliver_real_content" 2>&1 >/dev/null || true)
  echo "    stderr: $rd"
  FAIL=$((FAIL + 1))
fi

FOREIGN_PNG="$VALID_PNG_DIR/docs/prototypes/other-prd/frame-01.png"
mkdir -p "$(dirname "$FOREIGN_PNG")"
cp "$VALID_PNG" "$FOREIGN_PNG"
export CLAUDE_FILE_PATH="docs/prd/test-cross-png/deliver/final.md"
set +e; CLAUDE_PROJECT_DIR="$VALID_PNG_DIR" "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·跨 PRD 借图

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/other-prd/frame-01.png)
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 跨 PRD 借图被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 跨 PRD 借图应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-escape-png/deliver/final.md"
set +e; CLAUDE_PROJECT_DIR="$VALID_PNG_DIR" "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·路径逃逸借图

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/test-escape-png/../other-prd/frame-01.png)
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A ../ 路径逃逸借图被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A ../ 路径逃逸借图应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "--- Group 6: deliver §3A 硬闸负例 ---"
export CLAUDE_FILE_PATH="docs/prd/test-no-3a/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·缺 §3A

## 3. 功能需求
- 业务规则：后台任务只处理数据同步，无页面变更。

本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: 纯后端无新增UI信号→不强制§3A，放过 (exit=0) [2026-09-14 B改]"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 纯后端无新增UI应放过(§3A按需，不再无条件必备) (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

# 2026-09-14 B改新增：正文出现"新增页面/控件"但缺§3A → 仍须拦（防漏画新UI）
export CLAUDE_FILE_PATH="docs/prd/test-newui-no3a/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·新增页面缺 §3A

## 3. 功能需求
### 3.1 币种配置
本期新增页面「币种管理页」，运营在此配置屏蔽规则。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 新增页面但缺§3A仍被拦截(B改保留防漏画新UI) (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 新增页面缺§3A应拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

# 2026-09-14 B改新增：复用现有UI仅改文案、无§3A → 放过
export CLAUDE_FILE_PATH="docs/prd/test-reuse-ui/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·复用现有UI仅改文案

## 2. 功能需求
### 2.1 币种屏蔽
命中屏蔽时兑换入口置灰、展示提示文案，复用现有不可兑换提示、无新造 UI。
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: 复用现有UI仅改文案→无§3A放过 (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 复用现有UI应放过(§3A按需) (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-no-png/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·缺截图

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 无 png 被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 无 png 应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-fake-png/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·假截图

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/not-exists/frame-01.png)
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 假 png 路径被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 假 png 路径应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-invalid-png/deliver/final.md"
set +e; "$VALIDATOR" < "$FIXTURES/deliver-invalid-proto.md" >/dev/null 2>&1; rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 假 png 扩展名被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 假 png 扩展名应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

NO_HTML_PNG="$VALID_PNG_DIR/docs/prototypes/test-no-html-hook/frame-01.png"
mkdir -p "$(dirname "$NO_HTML_PNG")"
cp "$VALID_PNG" "$NO_HTML_PNG"
export CLAUDE_FILE_PATH="docs/prd/test-no-html-hook/deliver/final.md"
set +e; CLAUDE_PROJECT_DIR="$VALID_PNG_DIR" "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·缺 HTML 存证

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1](docs/prototypes/test-no-html-hook/frame-01.png)
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 原型缺同名 HTML 被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 原型缺同名 HTML 应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-mixed-png/deliver/final.md"
set +e; "$VALIDATOR" <<EOF >/dev/null 2>&1
# 交付版 PRD：测试用·真假截图混合

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
- 结果反馈：成功提示；失败提示；空态提示；二次确认。
- 真图：![帧1]($VALID_PNG)
- 真图：![帧2](docs/prototypes/not-exists/frame-02.png)
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 多图中任一假 png 被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 多图中任一假 png 应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-mixed-exempt/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·豁免混入页面内容

## 3. 功能需求
- 业务规则：新增页面入口。

## 3A. 用户交互与页面
本需求无页面变更。
- 入口：活动管理页新增操作按钮。
- 控件：按钮点击后展示配置弹窗。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: §3A 豁免混入页面内容被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 豁免混入页面内容应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-backend/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·纯后端豁免

## 3. 功能需求
- 业务规则：后台任务只处理数据同步，无页面入口。

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: §3A 内纯后端豁免放过 (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 内纯后端豁免应放过 (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-backend-todo/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·纯后端半成品

## 3. 功能需求
- 业务规则：后台任务只处理数据同步，TODO：补充失败口径。

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 纯后端豁免仍拦截半成品标记 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 纯后端豁免不应绕过半成品标记 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-backend-field/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·纯后端字段豁免

## 3. 功能需求
- 业务规则：后台任务新增内部字段用于对账，无页面入口。

## 3A. 用户交互与页面
本需求无页面变更，仅涉及后台内部字段处理。
EOF
rc=$?; set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: §3A 纯后端字段说明不误拦 (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: §3A 纯后端字段说明不应被拦截 (expected=0, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-source-marker/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·残留来源

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。[from:原始文档]

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留来源标注被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留来源标注应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-source-marker-fullwidth/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·全角残留来源

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。[来源：业务规则库]

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留全角来源标注被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留全角来源标注应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-source-marker-spaced/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·空格残留来源

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。[ 来源 ： 业务规则库 ]

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留空格来源标注被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留空格来源标注应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-source-marker-alias/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·别名来源残留

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。[source:code]
- 业务规则：结果页展示处理状态。【依据：历史 PRD】

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留来源别名被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留来源别名应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-inference-marker/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·残留推断

## 3. 功能需求
- 业务规则：后台任务只处理数据同步，失败文案为“处理失败”。⚠️[推断文案]
- 业务规则：异常提示为“稍后再试”。【推断：文案待坐实】

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留推断标记被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留推断标记应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-stale-knowledge-marker/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·过期知识残留

## 3. 功能需求
- 业务规则：当前页面入口沿用活动商品管理页。⚠️[过期知识待复核]
- 业务规则：库存字段来自历史前端档案，需 /sync-core 后确认。

## 3A. 用户交互与页面
本需求无页面变更。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留过期知识/待复核标记被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留过期知识/待复核标记应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-draft-decision-marker/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·残留代拍措辞

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。

## 6. 待确认事项
### 代拍决策（不对就改）
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留代拍/口语化决策标记被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留代拍/口语化决策标记应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-product-pending/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·产品待确认残留

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。

## 6. 待确认事项
- ⚠️[待确认:产品] 批量上限是否取 500 条。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留产品待确认项被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留产品待确认项应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

export CLAUDE_FILE_PATH="docs/prd/test-product-need-confirm/deliver/final.md"
set +e; "$VALIDATOR" <<'EOF' >/dev/null 2>&1
# 交付版 PRD：测试用·产品需确认残留

## 3. 功能需求
- 业务规则：后台任务只处理数据同步。

## 3A. 用户交互与页面
本需求无页面变更。

## 6. 待确认事项
- 【需确认：产品】批量上限是否取 500 条。
EOF
rc=$?; set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: 交付版残留产品需确认项被拦截 (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: 交付版残留产品需确认项应被拦截 (expected=2, got=$rc)"
  FAIL=$((FAIL + 1))
fi

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
