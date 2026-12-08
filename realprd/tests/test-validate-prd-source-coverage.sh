#!/usr/bin/env bash
# Test suite for hooks/validate-prd-source-coverage.sh
# Run: bash tests/test-validate-prd-source-coverage.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VALIDATOR="$SCRIPT_DIR/hooks/validate-prd-source-coverage.sh"
TMP_DIR="$(mktemp -d)"
PASS=0
FAIL=0

cleanup() { rm -rf "$TMP_DIR"; }
trap cleanup EXIT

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

run_validator() {
  local file="$1"
  CLAUDE_FILE_PATH="$file" "$VALIDATOR"
}

run_validator_json() {
  local file="$1"
  python3 - <<'PY' "$file" | "$VALIDATOR"
import json
import sys
print(json.dumps({"tool_input": {"file_path": sys.argv[1]}}))
PY
}

run_validator_json_camel() {
  local file="$1"
  python3 - <<'PY' "$file" | "$VALIDATOR"
import json
import sys
print(json.dumps({"tool_input": {"filePath": sys.argv[1]}}))
PY
}

run_validator_json_tool_input_camel() {
  local file="$1"
  python3 - <<'PY' "$file" | "$VALIDATOR"
import json
import sys
print(json.dumps({"toolInput": {"filePath": sys.argv[1]}}))
PY
}

run_validator_json_top_level_camel() {
  local file="$1"
  python3 - <<'PY' "$file" | "$VALIDATOR"
import json
import sys
print(json.dumps({"filePath": sys.argv[1]}))
PY
}

run_validator_json_relative() {
  local project_dir="$1"
  local file="$2"
  (
    cd /
    python3 - <<'PY' "$file" | CLAUDE_PROJECT_DIR="$project_dir" "$VALIDATOR"
import json
import sys
print(json.dumps({"tool_input": {"file_path": sys.argv[1]}}))
PY
  )
}

mkdir -p "$TMP_DIR/docs/prd/test/draft" "$TMP_DIR/docs/prd/test/deliver" "$TMP_DIR/docs/prd/test/design"

cat > "$TMP_DIR/docs/prd/test/draft/v1.md" <<'PRD'
## 3. 功能需求
### 3.1 功能点A
- 用户场景：用户从入口进入看到结果。[from:Q1]
- 业务规则：按既定规则处理。[from:core]
- 异常场景：上游不可用时提示稍后再试。⚠️ [需确认:产品]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v2.md" <<'PRD'
## 3. 功能需求
### 3.1 功能点A
- 用户场景：用户从入口进入看到结果。[from:Q1]
- 业务规则：按既定规则处理。
- 异常场景：上游不可用时提示稍后再试。⚠️ [需确认:产品]
## 4. 验收标准
PRD
cp "$TMP_DIR/docs/prd/test/draft/v2.md" "$TMP_DIR/docs/prd/test/draft/v1.1.md"
cp "$TMP_DIR/docs/prd/test/draft/v2.md" "$TMP_DIR/docs/prd/test/draft/v1.reasoning.md"

cat > "$TMP_DIR/docs/prd/test/draft/v3.md" <<'PRD'
## 3. 功能需求
### 3.1 功能点A
<!--@reasoning
- 业务规则：内部推导不需要溯源。
-->
- 业务规则：按既定规则处理。[from:core]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v4.md" <<'PRD'
## 3. 功能需求
### 3.1 功能点A
- 业务规则：按相同展示位沿用既有排序。[推测:基于历史PRD同展示位规则推,未验证]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/deliver/final.md" <<'PRD'
## 3. 功能需求
- 业务规则：交付版不应触发 draft 溯源检查。
PRD

cat > "$TMP_DIR/docs/prd/test/design/feature-list-v1.md" <<'PRD'
## 需求池映射（extract 需求点 → 功能点）
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| 结算页推荐优化 | 3.1 | 单一决策场景 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与订单金额 | 推荐档位与不可推荐原因 | 配置 | [from:extract-v1 需求点1] |
| 3.2 | 商详页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与商品金额 | 推荐档位 | 配置 | ⚠️ [需确认:产品] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 按展示位拆成功能点
why: 结算页和商详页业务协作方不同
alt-rejected: 合成一个功能点会掩盖前置条件差异
trade-off: 清单更长但 draft 更稳定
confidence: 高
-->
PRD

cat > "$TMP_DIR/docs/prd/test/design/feature-list-v2.md" <<'PRD'
## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与订单金额 | 推荐档位与不可推荐原因 | 配置 | [from:extract-v1 需求点1] |
| 3.2 | 商详页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与商品金额 | 推荐档位 | 配置 |  |
PRD

cat > "$TMP_DIR/docs/prd/test/design/review-v1.md" <<'PRD'
## Findings
| 功能点 | 问题 |
|---|---|
| 3.1 | reviewer 文件不参与 feature list 来源覆盖 |
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v5.md" <<'PRD'
## 3. 功能需求
### 3.1 状态流转
| 状态 | 触发条件 | 处理规则 |
|---|---|---|
| 待支付 | 用户支付成功 | 进入履约中。[from:Q1] |
| 履约中 | 充值失败 | 进入待回滚 |
| 待回滚 | 回滚完成 | 进入已关闭 |
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v6.md" <<'PRD'
## 3. 功能需求
### 3.1 功能点A
- 用户场景：用户从入口进入看到结果。［from:Q1］
- 业务规则：按相同展示位沿用既有排序。[推测：基于历史PRD同展示位规则推,未验证]
- 异常场景：上游不可用时提示稍后再试。⚠️ [需确认：产品]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v7.md" <<'PRD'
## 3. 功能需求
### 3.1 功能点A
- 用户场景：用户从入口进入看到结果。[from:]
- 业务规则：按既定规则处理。[来源： ]
- 异常场景：上游不可用时提示稍后再试。[推测:]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v8.md" <<'PRD'
## 3. 功能需求
### 3.1 展示聚合
| 展示信息 | 来源系统 | 直接提供/本系统加工 |
|---------|---------|----------|
| 余额 | 礼品卡系统 | 直接来自礼品卡系统。[from:Q1] |
| 场景 | 排序 | 空状态 | 部分源失败降级 |
|------|------|--------|--------------|
| 场景A | 最近使用在前 | 暂无可用卡 | 展示已得并提示部分失败。 |
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v9.md" <<'PRD'
## 3. 功能需求
### 3.1 编号规则
1. 业务规则：按既定规则处理。[from:Q1]
2. 异常场景：上游不可用时提示稍后再试。
3、边界：无可用卡时不展示入口。[推测:基于历史同入口规则推,未验证]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v10.md" <<'PRD'
## 3. 功能需求
### 3.1 引用块规则
> 业务规则：活动关闭时不展示入口。
> 异常场景：上游不可用时不展示入口。⚠[需确认:产品]
> 边界：无可用卡时不展示入口。⚠ [需确认： 产品]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v11.md" <<'PRD'
## 3. 功能需求
### 3.1 段落规则
业务规则：活动关闭时不展示入口。
**异常场景**：上游不可用时不展示入口。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v12.md" <<'PRD'
## 3. 功能需求
### 3.1 关键输出
返回信息：返回可用余额、卡面额和有效期。
**输出结果**：无可用卡时返回空态提示。[from:Q1]
- 关键输出：透出可用抵扣金额。[来源:BRD]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v13.md" <<'PRD'
## 3. 功能需求
- 业务规则：活动开启时展示入口。[from:Q1]
## 4. 验收标准
- 验收标准：用户完成充值后展示成功结果。
## 5. 非功能需求
非功能需求：上游不可用时展示降级提示。[from:Q2]
## 6. 待产研讨论
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v14.md" <<'PRD'
## 3. 功能需求
- 业务规则：活动开启时展示入口。[from:Q1]
## 7. 待确认事项
- 业务规则：这里不是 §3-§5，不应参与来源覆盖。
PRD

echo "=== Test Suite: validate-prd-source-coverage.sh ==="
echo ""

echo "--- Advisory behavior ---"
check "script exists" "test -f '$VALIDATOR'"
check "script is executable" "test -x '$VALIDATOR'"
check "non-draft path produces no output" "test -z \"\$(run_validator '$TMP_DIR/docs/prd/test/deliver/final.md')\""

echo ""
echo "--- Coverage detection ---"
check "fully annotated draft passes with ✅" "run_validator '$TMP_DIR/docs/prd/test/draft/v1.md' | grep -q '✅ 全部 3 条已标注'"
check "missing source is reported" "run_validator '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '1 条缺少标注'"
check "small-version draft is checked" "run_validator '$TMP_DIR/docs/prd/test/draft/v1.1.md' | grep -q '1 条缺少标注'"
check "reasoning sidecar is ignored" "test -z \"\$(run_validator '$TMP_DIR/docs/prd/test/draft/v1.reasoning.md')\""
check "missing source reports real file line" "run_validator '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '文件行 4'"
check "missing source advice mentions speculative marker" "run_validator '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '\[推测:基于X推,未验证\]'"
check "reasoning block is ignored" "run_validator '$TMP_DIR/docs/prd/test/draft/v3.md' | grep -q '✅ 全部 1 条已标注'"
check "speculative annotation is accepted" "run_validator '$TMP_DIR/docs/prd/test/draft/v4.md' | grep -q '✅ 全部 1 条已标注'"
check "fullwidth source markers are accepted" "run_validator '$TMP_DIR/docs/prd/test/draft/v6.md' | grep -q '✅ 全部 3 条已标注'"
check "empty source markers are rejected" "run_validator '$TMP_DIR/docs/prd/test/draft/v7.md' | grep -q '3 条规则/条件，3 条缺少标注'"
check "empty source marker lines are reported" "run_validator '$TMP_DIR/docs/prd/test/draft/v7.md' | grep -q '文件行 3,4,5'"
check "display source table headers are skipped" "run_validator '$TMP_DIR/docs/prd/test/draft/v8.md' | grep -q '2 条规则/条件，1 条缺少标注'"
check "display data rows starting with scenario are still counted" "run_validator '$TMP_DIR/docs/prd/test/draft/v8.md' | grep -q '文件行 8'"
check "numbered business rules are included in source coverage" "run_validator '$TMP_DIR/docs/prd/test/draft/v9.md' | grep -q '3 条规则/条件，1 条缺少标注'"
check "numbered missing source reports real file line" "run_validator '$TMP_DIR/docs/prd/test/draft/v9.md' | grep -q '文件行 4'"
check "blockquote business rules are included in source coverage" "run_validator '$TMP_DIR/docs/prd/test/draft/v10.md' | grep -q '3 条规则/条件，1 条缺少标注'"
check "warning marker without variation selector is accepted" "run_validator '$TMP_DIR/docs/prd/test/draft/v10.md' | grep -q '文件行 3'"
check "spaced confirm marker is accepted" "run_validator '$TMP_DIR/docs/prd/test/draft/v10.md' | grep -q '1 条缺少标注'"
check "paragraph business rules are included in source coverage" "run_validator '$TMP_DIR/docs/prd/test/draft/v11.md' | grep -q '2 条规则/条件，1 条缺少标注'"
check "paragraph missing source reports real file line" "run_validator '$TMP_DIR/docs/prd/test/draft/v11.md' | grep -q '文件行 3'"
check "paragraph key output info is included in source coverage" "run_validator '$TMP_DIR/docs/prd/test/draft/v12.md' | grep -q '3 条规则/条件，1 条缺少标注'"
check "paragraph key output missing source reports line" "run_validator '$TMP_DIR/docs/prd/test/draft/v12.md' | grep -q '文件行 3'"
check "acceptance and nonfunctional sections are included" "run_validator '$TMP_DIR/docs/prd/test/draft/v13.md' | grep -q '3 条规则/条件，1 条缺少标注'"
check "acceptance missing source reports real file line" "run_validator '$TMP_DIR/docs/prd/test/draft/v13.md' | grep -q '文件行 4'"
check "later sections are ignored even when section 6 is absent" "run_validator '$TMP_DIR/docs/prd/test/draft/v14.md' | grep -q '✅ 全部 1 条已标注'"
check "table data rows are included in source coverage" "run_validator '$TMP_DIR/docs/prd/test/draft/v5.md' | grep -q '3 条规则/条件，2 条缺少标注'"
check "table source coverage skips header and separator" "run_validator '$TMP_DIR/docs/prd/test/draft/v5.md' | grep -q '文件行 6,7'"
check "design feature list source rows are included" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v1.md' | grep -q '✅ 全部 2 条已标注'"
check "design feature list missing source is reported" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '2 条功能点条目，1 条缺少标注'"
check "design feature list reports real file line" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '文件行 5'"
check "design review files stay out of source coverage" "test -z \"\$(run_validator '$TMP_DIR/docs/prd/test/design/review-v1.md')\""
check "JSON hook payload file_path is supported" "run_validator_json '$TMP_DIR/docs/prd/test/draft/v1.md' | grep -q '✅ 全部 3 条已标注'"
check "JSON hook payload supports design feature list" "run_validator_json '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '1 条缺少标注'"
check "JSON hook payload filePath is supported" "run_validator_json_camel '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '1 条缺少标注'"
check "JSON hook payload toolInput is supported" "run_validator_json_tool_input_camel '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '1 条缺少标注'"
check "top-level JSON filePath is supported" "run_validator_json_top_level_camel '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '1 条缺少标注'"
check "relative JSON file_path resolves via CLAUDE_PROJECT_DIR" "run_validator_json_relative '$TMP_DIR' 'docs/prd/test/draft/v2.md' | grep -q '1 条缺少标注'"
check "missing source remains soft exit 0" "run_validator '$TMP_DIR/docs/prd/test/draft/v2.md' >/dev/null"

echo ""
echo "--- PRD-035 strict, table, multiline and scale regressions ---"
strict_exit() {
  local expected="$1"; shift
  local rc=0
  env -u CLAUDE_FILE_PATH bash "$VALIDATOR" "$@" </dev/null >/dev/null 2>&1 || rc=$?
  test "$rc" -eq "$expected"
}
cat > "$TMP_DIR/docs/prd/test/draft/v15.md" <<'PRD'
## 2. 功能需求
| 步骤 | 情况 | 处理规则 | 来源 |
|---|---|---|---|
| 1 | 状态为进行中 | 返回余额 | BRD §2.1 |
| 2 | 状态为关闭 | 返回空 | PM答复第3条 |
## 3. 性能要求
- 批量查询只失败对应对象。
  [from:PM答复第4条]
PRD
cat > "$TMP_DIR/docs/prd/test/draft/v16.md" <<'PRD'
## 2. 功能需求
| 状态 | 规则 | 来源 |
|---|---|---|
| 状态为进行中 | 返回余额 | |
| 步骤二 | 返回空 | [from:] |
PRD
cat > "$TMP_DIR/docs/prd/test/draft/v17.md" <<'PRD'
## 2. 功能需求
- 返回余额。
- 无候选时返回空。

[from:BRD尾部统一来源不能覆盖上文]
PRD
# Preserve the fenced fixture without raw shell backticks.
python3 -I - "$TMP_DIR/docs/prd/test/draft/v18.md" <<'PY'
from pathlib import Path
import sys
content = '''## 2. 功能需求
- 返回余额。
  金额为本金加赠金。
  [from:BRD §2.1]
- 无候选时返回空。[from:Q2]

__FENCE__markdown
- 返回错误的内部样例。
__FENCE__
<!-- @reasoning
- 无来源的内部推理。
-->
'''
Path(sys.argv[1]).write_text(content.replace('__FENCE__', chr(96) * 3))
PY
cat > "$TMP_DIR/docs/prd/test/draft/v19.md" <<'PRD'
## 1. 背景
这里只是背景，没有应检查的功能正文。
PRD
cat > "$TMP_DIR/docs/prd/test/draft/v20.md" <<'PRD'
## 2. 功能需求
| 情况 | 规则 | 来源 |
|---|---|---|
| 单卡 | 返回余额 | BRD | 多余列 |
PRD
check "strict accepts source column, chapter two and multiline items" "strict_exit 0 --strict '$TMP_DIR/docs/prd/test/draft/v15.md'"
check "strict flag can follow explicit file" "strict_exit 0 '$TMP_DIR/docs/prd/test/draft/v15.md' --strict"
check "arbitrary table headings do not become business rows" "run_validator '$TMP_DIR/docs/prd/test/draft/v15.md' | grep -q '✅ 全部 3 条已标注'"
check "data starting with state and empty source markers are blocked" "strict_exit 2 --strict '$TMP_DIR/docs/prd/test/draft/v16.md'"
check "source column does not accept empty source marker" "run_validator '$TMP_DIR/docs/prd/test/draft/v16.md' | grep -q '2 条缺少标注'"
check "document-ending source cannot cover preceding bullets" "strict_exit 2 --strict '$TMP_DIR/docs/prd/test/draft/v17.md'"
check "wrapped item keeps its own source; code and analysis are ignored" "run_validator '$TMP_DIR/docs/prd/test/draft/v18.md' | grep -q '✅ 全部 2 条已标注'"
check "strict rejects absent functional sections" "strict_exit 2 --strict '$TMP_DIR/docs/prd/test/draft/v19.md'"
check "strict rejects missing target" "strict_exit 2 --strict '$TMP_DIR/docs/prd/test/draft/missing.md'"
check "strict rejects not-applicable deliver" "strict_exit 2 --strict '$TMP_DIR/docs/prd/test/deliver/final.md'"
check "strict rejects malformed table" "strict_exit 2 --strict '$TMP_DIR/docs/prd/test/draft/v20.md'"
check "strict JSON reports counts and actual lines" "python3 - <<'PY'
import subprocess,json
p=subprocess.run(['bash','$VALIDATOR','--strict','--json','$TMP_DIR/docs/prd/test/draft/v16.md'],capture_output=True,text=True)
d=json.loads(p.stdout)
assert p.returncode==2 and d['total']==2 and d['missing_lines']==[4,5] and d['status']=='failed'
PY"
python3 - <<'PY' "$TMP_DIR/docs/prd/test/draft/v21.md"
from pathlib import Path
import sys
Path(sys.argv[1]).write_text('## 2. 功能需求\n'+''.join(f'- 返回第{i}项余额。[from:BRD §2.1]\n' for i in range(1200)))
PY
check "1200 rules finish strict parsing within ten seconds" "python3 - <<'PY'
import subprocess, json
p=subprocess.run(['bash','$VALIDATOR','--strict','--json','$TMP_DIR/docs/prd/test/draft/v21.md'],capture_output=True,text=True,timeout=10)
assert p.returncode==0, p.stdout+p.stderr
assert json.loads(p.stdout)['total']==1200
PY"
cat > "$TMP_DIR/docs/prd/test/draft/v22.md" <<'PRD'
## 2. 功能需求
| 情况 | 规则 | **来源** |
|---|---|---|
| 单卡 | 返回余额 | BRD §2.1 |
PRD
check "formatted source-column headings retain their pointers" "strict_exit 0 --strict '$TMP_DIR/docs/prd/test/draft/v22.md'"
echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
