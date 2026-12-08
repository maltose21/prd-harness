#!/usr/bin/env bash
# Test suite for hooks/validate-prd-type-structure.sh
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VALIDATOR="$SCRIPT_DIR/hooks/validate-prd-type-structure.sh"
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

run_validator_json_top_level() {
  local file="$1"
  python3 - <<'PY' "$file" | "$VALIDATOR"
import json
import sys
print(json.dumps({"file_path": sys.argv[1]}))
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
### 3.1 充值状态流转
需求类型：状态流转类
| 状态 | 触发事件/操作 | 下一状态 | 是否终态 | 失败去向 |
|------|-------------|---------|---------|---------|
| 待支付 | 用户支付成功 | 履约中 | 否 | 支付失败→已关闭 |
| 履约中 | 充值到账 | 已完成 | 是 | 充值失败→已回滚 |
终态清单：已完成、已回滚。
逆向路径：充值失败只做充值状态机补偿，退款不经卡中台，卡中台残余职责为状态同步。
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v2.md" <<'PRD'
## 3. 功能需求
### 3.1 充值状态流转
需求类型：状态流转类
- 业务规则：订单从待支付到已完成。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v3.md" <<'PRD'
## 3. 功能需求
### 3.1 用卡抵扣
需求类型：消费写类
业务去重：同一用户对同一订单使用同一张卡发起的同一次抵扣只扣减一次；重复提交返回首次抵扣结果，不重复扣款；重复消息触发已处理过的抵扣时跳过。
| 卡种/场景 | 抵扣顺序 | 部分抵扣处理 | 回滚退还顺序 |
|----------|---------|------------|------------|
| 超市卡 | 先赠金后本金 | 不足部分走其他支付 | 逆序退还 |
逆向路径：结算回滚只处理用卡回滚，退款不经卡中台。
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v4.md" <<'PRD'
## 3. 功能需求
### 3.1 用卡抵扣
需求类型：消费写类
| 卡种/场景 | 抵扣顺序 |
|----------|---------|
| 超市卡 | 先赠金后本金 |
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v5.md" <<'PRD'
## 3. 功能需求
### 3.1 卡包展示
需求类型：展示聚合类
| 展示信息 | 来源系统 | 直接提供/本系统加工 |
|---------|---------|----------|
| 余额 | 礼品卡系统 | 直接来自礼品卡系统 |
| 场景 | 排序 | 空状态 | 部分源失败降级 |
|------|------|--------|--------------|
| 卡包列表 | 最近使用在前 | 暂无可用卡 | 展示已得并提示部分失败 |
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v6.md" <<'PRD'
## 3. 功能需求
### 3.1 普通决策功能
- 业务规则：按既定策略判断是否展示。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v7.md" <<'PRD'
## 3. 功能需求
### 3.1 回滚处理
- 业务规则：失败后执行回滚。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v8.md" <<'PRD'
## 3. 功能需求
### 3.1 用卡抵扣
需求类型：消费写类
幂等键：pin + cardId + orderId。
| 卡种/场景 | 抵扣顺序 | 部分抵扣处理 | 回滚退还顺序 |
|----------|---------|------------|------------|
| 超市卡 | 先赠金后本金 | 不足部分走其他支付 | 逆序退还 |
逆向路径：结算回滚只处理用卡回滚，退款不经卡中台。
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v9.md" <<'PRD'
## 3. 功能需求
### 3.1 转赠领取
需求类型：转移变体
- 方向与目标：发起人将卡权益转给收礼人，领取成功后归属收礼人。
- 多写一致性：发起人可见状态、收礼人可见状态和卡权益归属必须保持一致。
- 重复领取：同一收礼人对同一份礼品重复点击领取时返回首次领取结果，不重复转移。
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v10.md" <<'PRD'
## 3. 功能需求
### 3.1 转赠领取
需求类型：转移变体
- 方向与目标：发起人将卡权益转给收礼人，领取成功后归属收礼人。
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v11.md" <<'PRD'
## 3. 功能需求
### 3.1 普通决策功能
<!--	@reasoning
需求类型：消费写类
业务去重：内部推导示例，不属于正文输出。
-->
- 业务规则：按既定策略判断是否展示。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v12.md" <<'PRD'
## 3. 功能需求
### 3.1 达标发放赠金
- 业务规则：达标后发放赠金，重复触发时返回首次发放结果。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v13.md" <<'PRD'
## 3. 功能需求
### 3.1 库存预占
- 业务规则：下单前预占活动库存，失败后释放占用。[from:Q1]
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v14.md" <<'PRD'
## 3. 功能需求
### 3.1 返卡冲正
- 业务规则：返卡到账后失败需冲正。[from:Q1]
## 4. 验收标准
PRD

python3 - <<'PY' "$TMP_DIR/docs/prd/test/draft/v15.md"
from pathlib import Path
import sys

Path(sys.argv[1]).write_text("""## 3. 功能需求
### 3.1 全角消费写
需求类型：ＣＯＮＳＵＭＥ
- 业务规则：返\u200b卡到账后失败需冲\u200b正。[from:Q1]
## 4. 验收标准
""", encoding="utf-8")
PY

python3 - <<'PY' "$TMP_DIR/docs/prd/test/draft/v16.md"
from pathlib import Path
import sys

Path(sys.argv[1]).write_text("""## 3. 功能需求
### 3.1 普通决策功能
<!-- ＠rea\u200bsoning
需求类型：消费写类
业务去重：内部推导示例，不属于正文输出。
-->
- 业务规则：按既定策略判断是否展示。[from:Q1]
## 4. 验收标准
""", encoding="utf-8")
PY

cat > "$TMP_DIR/docs/prd/test/draft/v17.md" <<'PRD'
## 3. 功能需求
### 3.1 旧口径卡包展示
需求类型：展示聚合类
| 展示字段 | 来源系统 | 直接提供/本系统加工 |
|---------|---------|----------|
| 余额 | 礼品卡系统 | 直接来自礼品卡系统 |
| 场景 | 排序 | 空状态 | 部分源失败降级 |
|------|------|--------|--------------|
| 卡包列表 | 最近使用在前 | 暂无可用卡 | 展示已得并提示部分失败 |
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/draft/v18.md" <<'PRD'
## 3. 功能需求
### 3.1 用卡抵扣缺重复结果
需求类型：消费写类
业务去重：同一用户对同一订单使用同一张卡。
| 卡种/场景 | 抵扣顺序 | 部分抵扣处理 | 回滚退还顺序 |
|----------|---------|------------|------------|
| 超市卡 | 先赠金后本金 | 不足部分走其他支付 | 逆序退还 |
## 4. 验收标准
PRD

cat > "$TMP_DIR/docs/prd/test/deliver/final.md" <<'PRD'
## 3. 功能需求
### 3.1 交付版
需求类型：消费写类
PRD

cat > "$TMP_DIR/docs/prd/test/design/feature-list-v1.md" <<'DESIGN'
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

## 迭代状态
- reviewer findings：0/0/0
- 收敛轮次：1
- 是否可进入 Phase 2（draft）：是
DESIGN

cat > "$TMP_DIR/docs/prd/test/design/feature-list-v2.md" <<'DESIGN'
## 需求池映射（extract 需求点 → 功能点）
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| 推荐优化 | 3.1 | 单一展示位 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与订单金额 | 配置 | [from:extract-v1 需求点1] |

## 迭代状态
- reviewer findings：0/0/0
DESIGN

cat > "$TMP_DIR/docs/prd/test/design/feature-list-v3.md" <<'DESIGN'
## 需求池映射（extract 需求点 → 功能点）
| extract 需求点 | 拆出的功能点 # | 拆分依据 |
|---|---|---|
| 推荐优化 | 3.1 | 单一展示位 |

## 功能点清单
| # | 功能点 | 需求类型 | 主拆分轴 | 输入业务信息 | 输出业务结果 | 复用/配置/真新增 | 来源 |
|---|---|---|---|---|---|---|---|
| 3.1 | 结算页推荐档位 | 决策类 | 调用场景×用户分群 | 用户身份与订单金额 |  | 配置 | [from:extract-v1 需求点1] |

### 拆分决策注释（@reasoning）
<!-- @reasoning
decision: 按展示位拆一个功能点
why: 单一展示位
alt-rejected: 不拆
trade-off: 简洁优先
confidence: 中
-->

## 迭代状态
- 是否可进入 Phase 2（draft）：是
DESIGN

cat > "$TMP_DIR/docs/prd/test/design/review-v1.md" <<'DESIGN'
## Findings
| 功能点 | 问题 |
|---|---|
| 3.1 | review 文件不参与 feature list 结构检查 |
DESIGN

echo "=== Test Suite: validate-prd-type-structure.sh ==="

echo ""
echo "--- Advisory behavior ---"
check "script exists" "test -f '$VALIDATOR'"
check "script is executable" "test -x '$VALIDATOR'"
check "non-artifact path produces no output" "test -z \"\$(run_validator '$TMP_DIR/docs/prd/test/deliver/final.md')\""

echo ""
echo "--- Structure detection ---"
check "complete state flow passes" "run_validator '$TMP_DIR/docs/prd/test/draft/v1.md' | grep -q '✅'"
check "missing state table warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v2.md' | grep -q '状态转移表'"
check "complete consume with reverse passes" "run_validator '$TMP_DIR/docs/prd/test/draft/v3.md' | grep -q '✅'"
check "consume missing business dedupe warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v4.md' | grep -q '业务去重语义'"
check "complete display passes" "run_validator '$TMP_DIR/docs/prd/test/draft/v5.md' | grep -q '✅'"
check "JSON hook payload file_path is supported" "run_validator_json '$TMP_DIR/docs/prd/test/draft/v5.md' | grep -q '✅'"
check "JSON hook payload filePath is supported" "run_validator_json_camel '$TMP_DIR/docs/prd/test/draft/v4.md' | grep -q '业务去重语义'"
check "JSON hook payload toolInput is supported" "run_validator_json_tool_input_camel '$TMP_DIR/docs/prd/test/draft/v4.md' | grep -q '业务去重语义'"
check "top-level JSON file_path is supported" "run_validator_json_top_level '$TMP_DIR/docs/prd/test/draft/v4.md' | grep -q '业务去重语义'"
check "relative JSON file_path resolves via CLAUDE_PROJECT_DIR" "run_validator_json_relative '$TMP_DIR' 'docs/prd/test/draft/v4.md' | grep -q '业务去重语义'"
check "decision-only feature is skipped" "run_validator '$TMP_DIR/docs/prd/test/draft/v6.md' | grep -q '未识别到需结构化检查'"
check "reverse without path warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v7.md' | grep -q '逆向路径辨别'"
check "technical key without business repeat behavior warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v8.md' | grep -q '业务去重语义'"
check "complete transfer variant passes" "run_validator '$TMP_DIR/docs/prd/test/draft/v9.md' | grep -q '✅'"
check "transfer missing repeat result warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v10.md' | grep -q '重复触发结果'"
check "tabbed reasoning block does not affect type detection" "run_validator '$TMP_DIR/docs/prd/test/draft/v11.md' | grep -q '未识别到需结构化检查'"
check "granting assets is detected as consume-write" "run_validator '$TMP_DIR/docs/prd/test/draft/v12.md' | grep -q '资产处理结构'"
check "pre-occupy and release is detected as consume-write" "run_validator '$TMP_DIR/docs/prd/test/draft/v13.md' | grep -q '业务去重语义'"
check "cashback correction is detected as consume-write" "run_validator '$TMP_DIR/docs/prd/test/draft/v14.md' | grep -q '资产处理结构'"
check "unicode-obfuscated consume-write signals are normalized" "run_validator '$TMP_DIR/docs/prd/test/draft/v15.md' | grep -q '资产处理结构'"
check "unicode-obfuscated reasoning block is stripped" "run_validator '$TMP_DIR/docs/prd/test/draft/v16.md' | grep -q '未识别到需结构化检查'"
check "legacy display field wording warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v17.md' | grep -q '旧口径'"
check "consume dedupe identity without repeat outcome warns" "run_validator '$TMP_DIR/docs/prd/test/draft/v18.md' | grep -q '业务去重语义'"
check "warnings remain soft exit 0" "run_validator '$TMP_DIR/docs/prd/test/draft/v2.md' >/dev/null"
check "complete design feature-list structure passes" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v1.md' | grep -q '结构完整（2 个功能点条目）'"
check "design feature-list missing output column warns" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '缺少表头列：输出业务结果'"
check "design feature-list missing reasoning section warns" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '缺少 ### 拆分决策注释'"
check "design feature-list missing phase decision warns" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '是否可进入 Phase 2'"
check "design feature-list empty required cell warns" "run_validator '$TMP_DIR/docs/prd/test/design/feature-list-v3.md' | grep -q '缺少：输出业务结果'"
check "design review files stay out of structure check" "out=\$(run_validator '$TMP_DIR/docs/prd/test/design/review-v1.md'); test -z \"\$out\""
check "JSON hook payload supports design feature-list structure" "run_validator_json '$TMP_DIR/docs/prd/test/design/feature-list-v2.md' | grep -q '输出业务结果'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
