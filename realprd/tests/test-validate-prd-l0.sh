#!/usr/bin/env bash
# Test suite for hooks/validate-prd-l0.sh (deterministic L0 quality gate).
# Run: bash tests/test-validate-prd-l0.sh
#
# Two halves:
#  A. Fixture tests — synthetic draft/deliver PRDs exercising each hard/soft rule.
#  B. Golden-sample regression — REAL confirmed PRDs must NEVER be blocked.

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
GATE="$SCRIPT_DIR/hooks/validate-prd-l0.sh"
FIXTURES="$SCRIPT_DIR/tests/fixtures"
PASS=0
FAIL=0

# assert_exit <desc> <target-file> <expected-exit>
assert_exit() {
  local desc="$1" file="$2" expected="$3" actual
  set +e
  PRD_L0_TARGET="$file" "$GATE" >/dev/null 2>&1
  actual=$?
  set -e
  if [ "$actual" -eq "$expected" ]; then
    echo "  ✅ PASS: $desc (exit=$actual)"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (expected=$expected, got=$actual)"
    set +e; PRD_L0_TARGET="$file" "$GATE" 2>&1 >/dev/null | sed 's/^/        /' | head -6; set -e
    FAIL=$((FAIL + 1))
  fi
}

# assert_stderr <desc> <target-file> <regex>
assert_stderr() {
  local desc="$1" file="$2" pattern="$3" out
  set +e
  out=$(PRD_L0_TARGET="$file" "$GATE" 2>&1 >/dev/null)
  set -e
  if echo "$out" | grep -qE "$pattern"; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (stderr missing /$pattern/)"
    FAIL=$((FAIL + 1))
  fi
}

# assert_no_stderr <desc> <target-file> <regex>
assert_no_stderr() {
  local desc="$1" file="$2" pattern="$3" out
  set +e
  out=$(PRD_L0_TARGET="$file" "$GATE" 2>&1 >/dev/null)
  set -e
  if ! echo "$out" | grep -qE "$pattern"; then
    echo "  ✅ PASS: $desc"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (stderr unexpectedly matched /$pattern/)"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: validate-prd-l0.sh ==="
echo ""

echo "--- Group A1: complete fixtures pass ---"
assert_exit "draft complete passes" "$FIXTURES/prd-l0-draft-complete.md" 0
assert_exit "deliver complete passes" "$FIXTURES/prd-l0-deliver-complete.md" 0

echo ""
echo "--- Group A2: hard-blocked defects (exit 2) ---"
assert_exit   "draft missing §8 source blocked" "$FIXTURES/prd-l0-draft-missing-source.md" 2
assert_stderr "  → reason names §8"             "$FIXTURES/prd-l0-draft-missing-source.md" "§8"
assert_exit   "draft missing §0 is not satisfied by §0.5" "$FIXTURES/prd-l0-draft-missing-section0.md" 2
assert_stderr "  → reason names §0"             "$FIXTURES/prd-l0-draft-missing-section0.md" "§0([^.]|$)"
tmp_l0_dir="$(mktemp -d)"
trap 'rm -rf "$tmp_l0_dir"' EXIT
mkdir -p "$tmp_l0_dir/docs/prd/PRD-deliverable/draft"
cp "$FIXTURES/prd-l0-draft-missing-source.md" "$tmp_l0_dir/docs/prd/PRD-deliverable/draft/v1.md"
assert_exit   "draft path with deliver in PRD id still classified as draft" "$tmp_l0_dir/docs/prd/PRD-deliverable/draft/v1.md" 2
assert_stderr "  → classified draft reason names §8" "$tmp_l0_dir/docs/prd/PRD-deliverable/draft/v1.md" "§8"

mkdir -p "$tmp_l0_dir/auto-root/PRD-small-version/draft"
cp "$FIXTURES/prd-l0-draft-missing-source.md" "$tmp_l0_dir/auto-root/PRD-small-version/draft/v1.1.md"
set +e
PRD_L0_PRD_ROOT="$tmp_l0_dir/auto-root" PRD_L0_RECENT_MINUTES=1440 "$GATE" >/dev/null 2>&1
rc=$?
set -e
if [ "$rc" -eq 2 ]; then
  echo "  ✅ PASS: auto L0 gates formal small-version draft files (exit=2)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: auto L0 should gate formal small-version draft files (exit=$rc)"
  FAIL=$((FAIL + 1))
fi

mkdir -p "$tmp_l0_dir/sidecar-root/PRD-sidecar/draft"
cp "$FIXTURES/prd-l0-draft-missing-source.md" "$tmp_l0_dir/sidecar-root/PRD-sidecar/draft/v1.reasoning.md"
set +e
PRD_L0_PRD_ROOT="$tmp_l0_dir/sidecar-root" PRD_L0_RECENT_MINUTES=1440 "$GATE" >/dev/null 2>&1
rc=$?
set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: auto L0 ignores reasoning sidecar draft files (exit=0)"
  PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: auto L0 should ignore reasoning sidecar draft files (exit=$rc)"
  FAIL=$((FAIL + 1))
fi
assert_exit "explicit L0 target ignores reasoning sidecar draft files" "$tmp_l0_dir/sidecar-root/PRD-sidecar/draft/v1.reasoning.md" 0

assert_exit   "draft missing matrix blocked"    "$FIXTURES/prd-l0-draft-missing-matrix.md" 2
assert_stderr "  → reason names 组合矩阵"        "$FIXTURES/prd-l0-draft-missing-matrix.md" "组合矩阵"
assert_exit   "draft tech-term in body blocked" "$FIXTURES/prd-l0-draft-techterm.md" 2
assert_stderr "  → reason names L0-3"           "$FIXTURES/prd-l0-draft-techterm.md" "L0-3"
assert_stderr "  → reason names dedupe implementation" "$FIXTURES/prd-l0-draft-techterm.md" "业务去重研发实现细节|幂等键|uuid"
assert_stderr "  → reason names English field identifiers" "$FIXTURES/prd-l0-draft-techterm.md" "接口字段/英文标识|memberId|claim|revoke"
assert_exit   "deliver leaked analysis blocked" "$FIXTURES/prd-l0-deliver-leaked-analysis.md" 2
assert_stderr "  → reason names deliver leakage" "$FIXTURES/prd-l0-deliver-leaked-analysis.md" "L0-2|@reasoning|来源"
assert_stderr "  → reason names non-from source markers" "$FIXTURES/prd-l0-deliver-leaked-analysis.md" "\[ref:竞品A\]|\[FROM:Q2\]|\[来源:PRD-001\]|\[已确认\]|\[代码验证\]|\[推测：基于历史规则\]|需确认：产品"
assert_exit   "deliver analysis labels blocked" "$FIXTURES/prd-l0-deliver-analysis-label.md" 2
assert_stderr "  → reason names analysis labels" "$FIXTURES/prd-l0-deliver-analysis-label.md" "M-IMPACT|AI-loop|分析层标签"

echo ""
echo "--- Group A3: §8/§9 citation zone is EXEMPT from tech-term check ---"
# The techterm fixture cites code classes in §8/§9 (legit) AND leaks in §1 (illegit).
# It must be blocked, but the reason must come from the §1 leak, not the citations.
assert_stderr "body leak (queryVirtualCard/HTTP) is the cited violation" \
  "$FIXTURES/prd-l0-draft-techterm.md" "queryVirtualCard|HTTP"
assert_stderr "protocol/middleware leak (MQ/DUCC) is blocked" \
  "$FIXTURES/prd-l0-draft-techterm.md" "协议/中间件|MQ|DUCC"
# Negative: the §8/§9-only class names must NOT appear as violations on a clean draft.
assert_exit "draft-complete with no body leak passes despite §8 citations" \
  "$FIXTURES/prd-l0-draft-complete.md" 0

unicode_reasoning_l0="$tmp_l0_dir/docs/prd/PRD-unicode-reasoning/draft/v1.md"
mkdir -p "$(dirname "$unicode_reasoning_l0")"
python3 - <<'PY' "$FIXTURES/prd-l0-draft-complete.md" "$unicode_reasoning_l0"
from pathlib import Path
import sys

source = Path(sys.argv[1])
target = Path(sys.argv[2])
text = source.read_text()
reasoning = """<!-- ＠rea\u200bsoning
decision: 3.1 判为决策类
why: 正文只写业务结果，内部验证锚点不进入交付
alt-rejected: BrandCardSumInfo 与 queryVirtualCard 仅为内部核验证据
trade-off: 保留 draft 推理链但不污染正文
confidence: 高
-->
"""
target.write_text(text.replace('### 3.1 功能点A', reasoning + '### 3.1 功能点A'), encoding='utf-8')
PY
assert_exit "draft unicode-obfuscated @reasoning is stripped before L0 tech scan" \
  "$unicode_reasoning_l0" 0

echo ""
echo "--- Group A4: feature list provenance is SOFT warning ---"
assert_exit   "blueprint mismatch remains non-blocking" "$FIXTURES/prd-l0-draft-blueprint-mismatch.md" 0
assert_stderr "  → warning names legacy §0.6 blueprint" "$FIXTURES/prd-l0-draft-blueprint-mismatch.md" "历史 §0.6 功能点蓝图"
assert_exit   "missing feature list reference remains non-blocking" "$FIXTURES/prd-l0-draft-missing-blueprint.md" 0
assert_stderr "  → warning names missing design feature list" "$FIXTURES/prd-l0-draft-missing-blueprint.md" "缺少 design feature list 引用"

mkdir -p "$tmp_l0_dir/docs/prd/PRD-feature-align/design" "$tmp_l0_dir/docs/prd/PRD-feature-align/draft"
cat > "$tmp_l0_dir/docs/prd/PRD-feature-align/design/feature-list-v1.1.md" <<'DESIGN'
## 需求池映射
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| R1 | 3.1 | 单场景 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|--------|---------|---------|--------------|--------------|------|------|
| 3.1 | 功能点A | 决策类 | 调用场景 | 输入 | 输出 | 复用 | [from:Q1] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 3.1 判为决策类
why: 单场景单功能点
alt-rejected: 不按参数拆
trade-off: 保持拆分稳定
confidence: 高
-->

## 迭代状态
- 是否可进入 Phase 2（draft）：是
DESIGN
cp "$FIXTURES/prd-l0-draft-complete.md" "$tmp_l0_dir/docs/prd/PRD-feature-align/draft/v1.md"
python3 - <<'PY' "$tmp_l0_dir/docs/prd/PRD-feature-align/draft/v1.md"
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
text = text.replace('docs/prd/PRD-test/design/feature-list-v1.md', 'docs/prd/PRD-feature-align/design/feature-list-v1.1.md')
path.write_text(text, encoding='utf-8')
PY
assert_exit "draft aligns with decimal-version feature list" "$tmp_l0_dir/docs/prd/PRD-feature-align/draft/v1.md" 0
assert_no_stderr "  → no false missing-reference warning for v1.1" "$tmp_l0_dir/docs/prd/PRD-feature-align/draft/v1.md" "缺少 design feature list 引用|design feature list 不存在|对齐异常"

mkdir -p "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/design" "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/draft"
cat > "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/design/feature-list-v1.md" <<'DESIGN'
## 需求池映射
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| R1 | 3.1、3.2 | 场景差异 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|--------|---------|---------|--------------|--------------|------|------|
| 3.1 | 功能点B | 决策类 | 调用场景 | 输入 | 输出 | 复用 | [from:Q1] |
| 3.2 | 功能点C | 决策类 | 调用场景 | 输入 | 输出 | 真新增 | [from:Q2] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 拆成两个功能点
why: 两个场景差异
alt-rejected: 合并会掩盖差异
trade-off: 清单更长但边界更清楚
confidence: 高
-->

## 迭代状态
- 是否可进入 Phase 2（draft）：是
DESIGN
cp "$FIXTURES/prd-l0-draft-complete.md" "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/draft/v1.md"
python3 - <<'PY' "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/draft/v1.md"
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
text = text.replace('docs/prd/PRD-test/design/feature-list-v1.md', 'docs/prd/PRD-feature-mismatch/design/feature-list-v1.md')
path.write_text(text, encoding='utf-8')
PY
assert_exit "feature list mismatch remains non-blocking" "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/draft/v1.md" 0
assert_stderr "  → warning names design/draft alignment" "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/draft/v1.md" "draft 与 design feature list 对齐异常"
assert_stderr "  → warning names missing and title mismatch" "$tmp_l0_dir/docs/prd/PRD-feature-mismatch/draft/v1.md" "draft 缺少 3.2|标题不一致"

echo ""
echo "--- Group A5: financial-risk marker is SOFT warning ---"
assert_exit   "risk marker missing remains non-blocking" "$FIXTURES/prd-l0-draft-risk-missing.md" 0
assert_stderr "  → warning names 资损高危"              "$FIXTURES/prd-l0-draft-risk-missing.md" "资损高危"

echo ""
echo "--- Group B: GOLDEN-SAMPLE regression (real confirmed PRDs must pass) ---"
for gs in \
  "docs/prd/PRD-2026-009/draft/v3.md" \
  "docs/prd/PRD-2026-008/draft/v2.md" \
  "docs/prd/PRD-2026-007/draft/v2.md" \
  "docs/prd/PRD-2026-009/deliver/final.md" \
  "docs/prd/PRD-2026-008/deliver/final.md" \
  "docs/prd/PRD-2026-007/deliver/final.md" \
; do
  if [ -f "$SCRIPT_DIR/$gs" ]; then
    assert_exit "golden: $gs not blocked" "$SCRIPT_DIR/$gs" 0
  else
    echo "  ⏭️  SKIP: $gs (not present)"
  fi
done

echo ""
echo "--- Group C: explicit target and continuous headings ---"
assert_exit "explicit nonexistent target is blocked" "$tmp_l0_dir/missing/deliver/final.md" 2

assert_cli_exit() {
  local desc="$1" expected="$2" actual
  shift 2
  set +e
  env -u PRD_L0_TARGET bash "$GATE" "$@" >/dev/null 2>&1
  actual=$?
  set -e
  if [ "$actual" -eq "$expected" ]; then
    echo "  ✅ PASS: $desc (exit=$actual)"; PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (expected=$expected, got=$actual)"; FAIL=$((FAIL + 1))
  fi
}
PRD_L0_PRD_ROOT="$tmp_l0_dir/auto-root" assert_cli_exit "positional good target does not inspect recent bad draft" 0 "$FIXTURES/prd-l0-deliver-complete.md"
PRD_L0_PRD_ROOT="$tmp_l0_dir/sidecar-root" assert_cli_exit "positional bad target does not inspect another artifact" 2 "$FIXTURES/prd-l0-deliver-leaked-analysis.md"
assert_cli_exit "missing positional target cannot pass" 2 "$tmp_l0_dir/missing/deliver/final.md"

mkdir -p "$tmp_l0_dir/reading/deliver" "$tmp_l0_dir/no-artifacts"
cat > "$tmp_l0_dir/reading/deliver/final.md" <<'READING'
# 查询触点
## 1. 背景
查询用户可用的购物卡。
## 2. 功能需求
返回 200 元余额；无余额时返回空。
## 3. 依赖与未决
批量规模待研发确认。
## 7. 上线与依赖
上线按已确认的需求顺序。
READING
assert_exit "function chapter two and business chapter seven pass" "$tmp_l0_dir/reading/deliver/final.md" 0
cp "$tmp_l0_dir/reading/deliver/final.md" "$tmp_l0_dir/reading/deliver/chapter-eight.md"
printf '\n## 8. 查询结果\n返回状态码：404。\n' >> "$tmp_l0_dir/reading/deliver/chapter-eight.md"
assert_exit "reading chapter eight is not a citation exemption" "$tmp_l0_dir/reading/deliver/chapter-eight.md" 2
pushd "$tmp_l0_dir/reading" >/dev/null
PRD_L0_PRD_ROOT="$tmp_l0_dir/auto-root" assert_cli_exit "relative positional target resolves from caller directory" 0 "deliver/final.md"
popd >/dev/null
set +e
PRD_L0_PRD_ROOT="$tmp_l0_dir/no-artifacts" env -u PRD_L0_TARGET bash "$GATE" >/dev/null 2>&1
rc=$?
set -e
if [ "$rc" -eq 0 ]; then
  echo "  ✅ PASS: Stop without PRD artifacts remains not applicable"; PASS=$((PASS + 1))
else
  echo "  ❌ FAIL: Stop without PRD artifacts (exit=$rc)"; FAIL=$((FAIL + 1))
fi

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
