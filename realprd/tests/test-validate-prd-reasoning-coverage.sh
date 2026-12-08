#!/usr/bin/env bash
# Test suite for hooks/validate-prd-reasoning-coverage.sh.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOK="$SCRIPT_DIR/hooks/validate-prd-reasoning-coverage.sh"
ROOT="$SCRIPT_DIR/docs/prd/PRD-REASONING-TEST"
DRAFT_DIR="$ROOT/draft"
DESIGN_DIR="$ROOT/design"
PASS=0
FAIL=0

cleanup() {
  rm -rf "$ROOT"
}
trap cleanup EXIT
cleanup
mkdir -p "$DRAFT_DIR" "$DESIGN_DIR"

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

run_hook_json_relative() {
  local project_dir="$1"
  local file="$2"
  (
    cd /
    python3 - <<'PY' "$file" | CLAUDE_PROJECT_DIR="$project_dir" "$HOOK"
import json
import sys
print(json.dumps({"tool_input": {"file_path": sys.argv[1]}}))
PY
  )
}

run_hook_json_top_level() {
  local file="$1"
  python3 - <<'PY' "$file" | "$HOOK"
import json
import sys
print(json.dumps({"file_path": sys.argv[1]}))
PY
}

write_complete() {
  cat > "$DRAFT_DIR/v1.md" <<'PRD'
## 0. BRD 充分性评估
## 0.5 维度分解
## 0.6 功能点蓝图
	| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 |
	|---|--------|----------|----------|--------------|--------------|
| 3.1 | 结算页推档 | 决策类 | 场景×人群 | 订单 | 档位 |
| 3.2 | 商详页展示 | 展示聚合类 | 展示位×字段 | 用户 | 展示信息 |
<!-- @reasoning
decision: 按展示位拆两个功能点
why: BRD 两个入口不同
alt-rejected: 合并写一个功能点会掩盖展示差异
trade-off: 工作量与可读性优先，拆入口不拆策略
confidence: 高
-->
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求
<!-- @reasoning
decision: 3.1 判为决策类
why: 存在是否推荐与推荐档位选择
alt-rejected: 展示聚合只展示信息，不含选取
trade-off: 风险优先，按决策类写可暴露完整选取链路
confidence: 高
-->
### 3.1 结算页推档
- 需求类型：决策类
- 业务规则：按订单金额推荐档位 [from:core]
<!-- @reasoning
decision: 3.2 判为展示聚合类
why: 只聚合字段供用户查看
alt-rejected: 决策类不适用
trade-off: 体验优先，展示聚合只要求展示信息来源和降级
confidence: 高
-->
### 3.2 商详页展示
- 需求类型：展示聚合类
- 业务规则：展示可用卡信息 [from:core]
PRD
}

write_missing_feature() {
  write_complete
  python3 - "$DRAFT_DIR/v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
block = """<!-- @reasoning
decision: 3.2 判为展示聚合类
why: 只聚合字段供用户查看
alt-rejected: 决策类不适用
trade-off: 体验优先，展示聚合只要求展示信息来源和降级
confidence: 高
-->
"""
path.write_text(text.replace(block, ""))
PY
}

write_mismatched_feature_reasoning() {
  write_complete
  python3 - "$DRAFT_DIR/v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
text = text.replace('decision: 3.2 判为展示聚合类', 'decision: 3.1 判为展示聚合类', 1)
path.write_text(text)
PY
}

write_missing_tradeoff() {
  write_complete
  python3 - "$DRAFT_DIR/v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
text = text.replace('trade-off: 风险优先，按决策类写可暴露完整选取链路\n', '')
path.write_text(text)
PY
}

write_missing_blueprint() {
  write_complete
  python3 - "$DRAFT_DIR/v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
start = text.index('<!-- @reasoning\ndecision: 按展示位拆两个功能点')
end = text.index('-->', start) + 4
path.write_text(text[:start] + text[end:])
PY
}

write_tab_reasoning() {
  write_complete
  python3 - "$DRAFT_DIR/v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
text = text.replace('<!-- @reasoning\ndecision: 3.1 判为决策类', '<!--\t@reasoning\ndecision: 3.1 判为决策类', 1)
path.write_text(text)
PY
}

write_unicode_reasoning() {
  write_complete
  python3 - "$DRAFT_DIR/v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
text = text.replace('<!-- @reasoning', '<!-- ＠rea\u200bsoning')
text = text.replace('decision:', 'dec\u200bision:', 1)
text = text.replace('trade-off:', 'trade\u200b－off:', 1)
path.write_text(text)
PY
}

write_missing_feature_headings() {
  cat > "$DRAFT_DIR/v1.md" <<'PRD'
## 0.6 功能点蓝图
| 功能点 | 需求类型 | 主拆分轴 |
|-------|---------|----------|
| 3.1 | 决策类 | 场景 |
<!-- @reasoning
decision: 按业务场景拆功能点
why: 不同入口规则不同
alt-rejected: 合并写会掩盖差异
trade-off: 可读性优先
confidence: 中
-->
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求
- 业务规则：按订单金额推荐档位 [from:core]
## 4. 验收标准
PRD
}

write_design_complete() {
  cat > "$DESIGN_DIR/feature-list-v1.md" <<'DESIGN'
## 需求池映射（extract 需求点 → 功能点）
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| 推荐优化 | 3.1、3.2 | 不同展示位 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与订单金额 | 推荐档位与不可推荐原因 | 配置 | [from:extract-v1 需求点1] |
| 3.2 | 商详页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与商品金额 | 推荐档位 | 配置 | [from:extract-v1 需求点2] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 按展示位拆两个功能点
why: 结算页与商详页的业务协作方、前置条件和输出形态不同
alt-rejected: 合并为一个功能点会掩盖场景差异
trade-off: 清单更长，但 draft 可直接照清单写正文
confidence: 高
-->

## 组合矩阵（多维拆分时列出每个单元）
DESIGN
}

write_design_missing_reasoning() {
  write_design_complete
  python3 - "$DESIGN_DIR/feature-list-v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text()
start = text.index('<!-- @reasoning')
end = text.index('-->', start) + 4
path.write_text(text[:start] + text[end:])
PY
}

write_design_missing_tradeoff() {
  write_design_complete
  python3 - "$DESIGN_DIR/feature-list-v1.md" <<'PY'
from pathlib import Path
path = Path(__import__('sys').argv[1])
text = path.read_text().replace('trade-off: 清单更长，但 draft 可直接照清单写正文\n', '')
path.write_text(text)
PY
}

echo "=== Test Suite: validate-prd-reasoning-coverage.sh ==="

write_complete
check "complete reasoning coverage passes with ✅" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '✅ 已覆盖'"

write_tab_reasoning
check "tabbed reasoning marker is recognized" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '✅ 已覆盖'"

write_unicode_reasoning
check "unicode-obfuscated reasoning marker and fields are normalized" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '✅ 已覆盖'"

write_missing_feature
check "missing §3.2 reasoning is reported" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '§3.2'"
check "missing feature remains soft exit 0" "'$HOOK' '$DRAFT_DIR/v1.md' >/dev/null"

write_mismatched_feature_reasoning
check "mismatched feature reasoning is reported" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '疑似指向其他功能点'"
check "mismatched feature reasoning names current feature" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '§3.2'"

write_missing_blueprint
check "missing §0.6 reasoning is reported" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '§0.6'"

write_missing_tradeoff
check "missing trade-off field is reported" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q 'trade-off'"
check "missing trade-off remains soft exit 0" "'$HOOK' '$DRAFT_DIR/v1.md' >/dev/null"

write_missing_feature_headings
check "missing §3.N feature headings are reported" "'$HOOK' '$DRAFT_DIR/v1.md' | grep -q '未识别到 ### 3.N'"
check "missing §3.N feature headings remain soft exit 0" "'$HOOK' '$DRAFT_DIR/v1.md' >/dev/null"

write_design_complete
check "complete design reasoning coverage passes with ✅" "'$HOOK' '$DESIGN_DIR/feature-list-v1.md' | grep -q 'design feature list'"

write_design_missing_reasoning
check "missing design split reasoning is reported" "'$HOOK' '$DESIGN_DIR/feature-list-v1.md' | grep -q '缺拆分决策 @reasoning'"
check "missing design split reasoning remains soft exit 0" "'$HOOK' '$DESIGN_DIR/feature-list-v1.md' >/dev/null"

write_design_missing_tradeoff
check "design reasoning missing trade-off is reported" "'$HOOK' '$DESIGN_DIR/feature-list-v1.md' | grep -q 'trade-off'"

write_missing_feature
json_payload=$(python3 - "$DRAFT_DIR/v1.md" <<'PY'
import json, sys
print(json.dumps({'tool_input': {'file_path': sys.argv[1]}}))
PY
)
json_payload_camel=$(python3 - "$DRAFT_DIR/v1.md" <<'PY'
import json, sys
print(json.dumps({'tool_input': {'filePath': sys.argv[1]}}))
PY
)
json_payload_tool_input=$(python3 - "$DRAFT_DIR/v1.md" <<'PY'
import json, sys
print(json.dumps({'toolInput': {'filePath': sys.argv[1]}}))
PY
)
check "JSON hook payload file_path is supported" "printf '%s' '$json_payload' | '$HOOK' | grep -q '§3.2'"
check "JSON hook payload filePath is supported" "printf '%s' '$json_payload_camel' | '$HOOK' | grep -q '§3.2'"
check "JSON hook payload toolInput is supported" "printf '%s' '$json_payload_tool_input' | '$HOOK' | grep -q '§3.2'"
check "top-level JSON file_path is supported" "run_hook_json_top_level '$DRAFT_DIR/v1.md' | grep -q '§3.2'"
check "relative JSON file_path resolves via CLAUDE_PROJECT_DIR" "run_hook_json_relative '$SCRIPT_DIR' 'docs/prd/PRD-REASONING-TEST/draft/v1.md' | grep -q '§3.2'"

write_design_missing_reasoning
design_json=$(python3 - "$DESIGN_DIR/feature-list-v1.md" <<'PY'
import json, sys
print(json.dumps({'tool_input': {'file_path': sys.argv[1]}}))
PY
)
check "JSON hook payload supports design feature list" "printf '%s' '$design_json' | '$HOOK' | grep -q '缺拆分决策 @reasoning'"

check "non-artifact path produces no output" "out=\$(\"$HOOK\" \"$SCRIPT_DIR/README.md\"); test -z \"\$out\""

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
