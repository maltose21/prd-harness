# 知识库安全 & PRD 准确性保障机制 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Upgrade three knowledge-driven PRD plugin projects (sepknowledge, jdknowledge, realprd) with hard-block hooks, automated contradiction detection, content-level citation verification, parallel multi-agent PRD validation, and rule graduation — in three waves.

**Architecture:** Wave 1 hardens hooks.json (command-type hard blocks + PostToolUse feedback injection + agent-type Stop validation + freshness alerting). Wave 2 adds a contradiction-detector agent, upgrades source-annotator for content-level verification, and extends ground-check with graph consistency. Wave 3 adds three parallel verification agents, a rule-graduation skill, and /goal continuous validation. All changes pilot in sepknowledge first, then sync to jdknowledge and realprd.

**Tech Stack:** Shell scripts (bash), Claude Code hooks (command/prompt/agent types), markdown agents and skills, bats-core for shell testing, Python for integration test harness.

---

## File Structure

### New Files (sepknowledge)

| File | Responsibility |
|------|---------------|
| `hooks/validate-prd-write.sh` | Shell script for hard-block PRD code-term detection |
| `tests/test-validate-prd-write.sh` | bats test suite for the shell validator |
| `tests/fixtures/prd-clean.md` | Test fixture: valid PRD (no code terms) |
| `tests/fixtures/prd-dirty.md` | Test fixture: PRD with code terms, HTTP codes, table names |
| `tests/fixtures/prd-edge.md` | Test fixture: edge cases (borderline patterns) |
| `tests/test-hooks-integration.sh` | Integration test: verify hooks.json structure and hook wiring |
| `agents/contradiction-detector.md` | Pre-ingestion contradiction detection agent |
| `agents/terminology-verifier.md` | Parallel PRD verification: terminology consistency |
| `agents/completeness-checker.md` | Parallel PRD verification: structural completeness |
| `agents/language-compliance.md` | Parallel PRD verification: business language compliance |
| `skills/rule-graduation/SKILL.md` | Rule lifecycle graduation skill |
| `tests/test-contradiction-detector.sh` | Test for contradiction detection agent wiring |
| `tests/test-source-annotator-content.sh` | Test for content-level citation verification |
| `tests/test-ground-check-graph.sh` | Test for graph consistency check additions |
| `tests/test-parallel-agents.sh` | Test for parallel agent definitions and wiring |
| `tests/test-rule-graduation.sh` | Test for rule graduation skill structure |

### Modified Files (sepknowledge)

| File | Changes |
|------|---------|
| `hooks/hooks.json` | Wave 1: rewrite PreToolUse/Write to command type, add PostToolUse/Write, upgrade Stop to agent, enhance SessionStart. Wave 2: add PreToolUse/Write agent hook for knowledge paths |
| `agents/source-annotator.md` | Wave 2: add content-level verification section |
| `skills/ground-check/SKILL.md` | Wave 2: add dimension 7 (graph consistency) |
| `skills/prd-pipeline/SKILL.md` | Wave 3: add parallel agent dispatch + /goal definition |
| `skills/knowledge-harvest/SKILL.md` | Wave 3: add /goal definition |
| `commands/learn.md` | Wave 3: add graduation check trigger |
| `skills/rule-learning/SKILL.md` | Wave 3: add graduation check logic |

---

## Task 1: Create test infrastructure and fixtures

**Files:**
- Create: `tests/fixtures/prd-clean.md`
- Create: `tests/fixtures/prd-dirty.md`
- Create: `tests/fixtures/prd-edge.md`
- Create: `tests/test-validate-prd-write.sh`

- [ ] **Step 1: Create test fixtures directory**

```bash
mkdir -p tests/fixtures
```

- [ ] **Step 2: Create clean PRD fixture (should PASS validation)**

Create `tests/fixtures/prd-clean.md`:

```markdown
# PRD: 兑换流程优化

## 1. 背景与动机
积分商城用户在进行商品兑换时，存在兑换失败率偏高的问题。[from:PM确认]

## 2. 用户故事
作为积分商城用户，我希望兑换流程更稳定，以减少兑换失败的体验。

## 3. 功能需求
### 3.1 兑换请求幂等性保障
- 业务规则：同一笔兑换请求重复提交时，只执行一次实际兑换操作 [from:Constitution#1]
- 边界条件：用户连续点击兑换按钮，系统应仅处理第一次请求 [from:业务规则库]
- 异常场景：网络超时后用户重试，应返回原订单结果而非创建新订单 ⚠️ [需确认:产品]

## 4. 验收标准
- 重复提交兑换请求，系统仅产生一笔兑换订单
- 超时重试返回原订单状态

## 5. 非功能需求
- 兑换请求响应时间不超过业务可接受范围

## 6. 待产研讨论
- 🔧 幂等方案选型需研发评估

## 7. 待确认事项
- [产品] 超时重试的等待时间阈值是多少？

## 8. 溯源记录
| 规则 | 来源 | 置信度 |
|------|------|--------|
| 兑换幂等 | Constitution#1 | [已确认] |
| 重复提交处理 | 业务规则库 BR-001 | [代码验证] |

## 9. 知识库变更提议
无
```

- [ ] **Step 3: Create dirty PRD fixture (should FAIL validation)**

Create `tests/fixtures/prd-dirty.md`:

```markdown
# PRD: 兑换流程优化

## 1. 背景与动机
积分商城用户兑换失败率偏高。

## 3. 功能需求
### 3.1 兑换请求幂等性保障
- 调用 PointExchangeService.doExchange() 方法处理兑换 [from:jd-sep代码]
- 接口返回 HTTP 200 表示成功，500 表示服务异常
- 查询 exchange_order 表确认订单状态
- ExchangeStrategy 接口定义兑换策略
- 通过 /api/v1/exchange/submit 提交兑换请求
- StockShardService 进行库存预占

## 4. 验收标准
- doExchange 返回 ExchangeResultDO 对象
```

- [ ] **Step 4: Create edge-case PRD fixture**

Create `tests/fixtures/prd-edge.md`:

```markdown
# PRD: 商品展示优化

## 3. 功能需求
### 3.1 商品 DO 展示规则
- 业务规则：商品配送方式展示 [from:业务规则库]
- 注意：配送说明不超过 200 字
- 商品配置支持 400 种类目
- 异常场景：当库存不足时显示"暂时缺货" ⚠️ [需确认:产品]
```

Note: This file tests edge cases — "200" and "400" as quantity/length (not HTTP codes), "DO" as part of a word "商品 DO 展示", not as a Java suffix. The script should be tuned to minimize false positives.

- [ ] **Step 5: Create the bats test file for validate-prd-write.sh**

Create `tests/test-validate-prd-write.sh`:

```bash
#!/usr/bin/env bash
# Test suite for hooks/validate-prd-write.sh
# Run: bash tests/test-validate-prd-write.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VALIDATOR="$SCRIPT_DIR/hooks/validate-prd-write.sh"
FIXTURES="$SCRIPT_DIR/tests/fixtures"
PASS=0
FAIL=0

assert_exit() {
  local desc="$1" file="$2" expected="$3"
  # validator reads from $CLAUDE_FILE_PATH env var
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
  export CLAUDE_FILE_PATH="$file"
  local stderr_output
  set +e
  stderr_output=$("$VALIDATOR" < "$file" 2>&1 >/dev/null)
  set -e
  if echo "$stderr_output" | grep -qE "$pattern"; then
    echo "  ✅ PASS: $desc (stderr contains '$pattern')"
    PASS=$((PASS + 1))
  else
    echo "  ❌ FAIL: $desc (stderr missing '$pattern')"
    echo "    stderr was: $stderr_output"
    FAIL=$((FAIL + 1))
  fi
}

echo "=== Test Suite: validate-prd-write.sh ==="
echo ""

echo "--- Group 1: Non-PRD files always pass ---"
export CLAUDE_FILE_PATH="knowledge/modules/global.md"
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
assert_exit "clean PRD passes" "$FIXTURES/prd-clean.md" 0

echo ""
echo "--- Group 3: Dirty PRD blocked ---"
assert_exit "dirty PRD blocked" "$FIXTURES/prd-dirty.md" 2
assert_stderr_contains "reports Java class" "$FIXTURES/prd-dirty.md" "PointExchangeService|ExchangeStrategy|StockShardService"
assert_stderr_contains "reports HTTP codes" "$FIXTURES/prd-dirty.md" "200|500"
assert_stderr_contains "reports table names" "$FIXTURES/prd-dirty.md" "exchange_order"
assert_stderr_contains "reports API paths" "$FIXTURES/prd-dirty.md" "/api/"

echo ""
echo "--- Group 4: Edge cases ---"
assert_exit "edge case PRD passes" "$FIXTURES/prd-edge.md" 0

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 6: Commit test infrastructure**

```bash
git add tests/
git commit -m "test: add test infrastructure and fixtures for PRD validation

- Clean, dirty, and edge-case PRD fixtures
- Test runner script for validate-prd-write.sh
- Tests cover: non-PRD pass-through, Java class detection,
  HTTP code detection, table name detection, API path detection,
  and edge case false-positive avoidance

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 2: Wave 1.1 — PreToolUse/Write hard block (prompt → command)

**Files:**
- Create: `hooks/validate-prd-write.sh`
- Modify: `hooks/hooks.json:16-26`

- [ ] **Step 1: Write the shell validator script**

Create `hooks/validate-prd-write.sh`:

```bash
#!/usr/bin/env bash
# Hard-block PRD writes containing code/technical terms.
# Called by hooks.json PreToolUse/Write as command type.
# Reads file content from stdin. CLAUDE_FILE_PATH has the target path.
# Exit 0 = pass, Exit 2 = block.

FILE_PATH="${CLAUDE_FILE_PATH:-}"

# Only validate PRD output files
if [[ ! "$FILE_PATH" =~ docs/prd/.*/output\.md$ ]]; then
  exit 0
fi

content=$(cat)
violations=""

# Check 1: Java class/interface/method names (CamelCase + Service/Strategy/Controller/DAO suffix)
java_hits=$(echo "$content" | grep -nE '[A-Z][a-z]+[A-Za-z]*(Service|Strategy|Controller|Mapper|Handler|Impl|Factory|DAO)\b' || true)
if [ -n "$java_hits" ]; then
  violations="${violations}\n❌ Java类名/方法名:\n${java_hits}"
fi

# Check 2: Java DO suffix — only match CamelCase+DO (not standalone word "DO" or "do")
do_hits=$(echo "$content" | grep -nE '[A-Z][a-z]+[A-Za-z]*DO\b' || true)
if [ -n "$do_hits" ]; then
  violations="${violations}\n❌ Java DO对象:\n${do_hits}"
fi

# Check 3: HTTP status codes — only match standalone 3-digit codes in technical context
http_hits=$(echo "$content" | grep -nE '(HTTP|http|状态码|status)\s*[: ]*[0-9]{3}\b|返回\s*[0-9]{3}\b|\b(200|201|204|400|401|403|404|500|502|503)\b' || true)
# Filter out false positives: numbers as quantities (e.g. "200字", "400种", "500条")
http_hits=$(echo "$http_hits" | grep -vE '[0-9]{3}(字|条|种|个|次|天|小时|分钟|秒|元|分|笔|人|台|件)' || true)
if [ -n "$http_hits" ]; then
  violations="${violations}\n❌ HTTP状态码:\n${http_hits}"
fi

# Check 4: Database table names (snake_case with common suffixes)
table_hits=$(echo "$content" | grep -nE '\b[a-z][a-z0-9]*(_[a-z0-9]+){1,}_(order|account|record|log|config|info|detail|item|stock|rule|status|history|relation)\b' || true)
if [ -n "$table_hits" ]; then
  violations="${violations}\n❌ 数据库表名:\n${table_hits}"
fi

# Check 5: API paths
api_hits=$(echo "$content" | grep -nE '/(api|rpc)/[a-z]' || true)
if [ -n "$api_hits" ]; then
  violations="${violations}\n❌ 接口路径:\n${api_hits}"
fi

# Check 6: HTTP methods in technical context
method_hits=$(echo "$content" | grep -nE 'HTTP\s+(GET|POST|PUT|DELETE|PATCH)\b' || true)
if [ -n "$method_hits" ]; then
  violations="${violations}\n❌ HTTP方法:\n${method_hits}"
fi

if [ -n "$violations" ]; then
  echo -e "BLOCK: PRD中包含技术细节，请使用业务语言重写：\n${violations}" >&2
  exit 2
fi

exit 0
```

- [ ] **Step 2: Make script executable**

```bash
chmod +x hooks/validate-prd-write.sh
```

- [ ] **Step 3: Run tests to verify script works**

```bash
bash tests/test-validate-prd-write.sh
```

Expected: All tests pass — clean PRD exits 0, dirty PRD exits 2 with violations in stderr, edge cases exit 0.

- [ ] **Step 4: Update hooks.json — replace PreToolUse/Write prompt with command**

In `hooks/hooks.json`, replace the PreToolUse Write hook entry (lines 17-26). The full new `hooks/hooks.json` content is in Task 5 (consolidated hooks.json update).

- [ ] **Step 5: Commit**

```bash
git add hooks/validate-prd-write.sh tests/
git commit -m "feat(wave1): add hard-block shell validator for PRD writes

- validate-prd-write.sh detects Java class names, HTTP codes,
  table names, API paths, HTTP methods in PRD output
- exit 2 = hard block (not bypassable by Claude)
- Includes false-positive avoidance for quantities (200字, 400种)
- Full test suite with clean/dirty/edge fixtures

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 3: Wave 1.2 — PostToolUse/Write feedback injection (new hook)

**Files:**
- Modify: `hooks/hooks.json` (add PostToolUse section)

- [ ] **Step 1: Define the PostToolUse hook entry**

The PostToolUse/Write hook is a `prompt` type that runs after a PRD write succeeds. It inspects the written content and injects feedback about missing source annotations via `additionalContext`. It always exits 0 (never blocks).

Hook entry to add in hooks.json (consolidated in Task 5):

```json
{
  "matcher": "Write",
  "hooks": [
    {
      "type": "prompt",
      "prompt": "检查刚写入的文件路径。如果路径匹配 docs/prd/*/output.md，执行溯源标注覆盖率检查：1) 读取该 PRD 文件；2) 找到所有「业务规则」「边界条件」「异常场景」相关的行（通常在 §3 功能需求中，以 - 开头描述规则/条件/场景的行）；3) 检查每行是否有 [from:xxx] 或 ⚠️ [需确认:产品] 标注；4) 统计缺失数量和行号；5) 如果有缺失，输出反馈：'溯源标注检查：共 {total} 条规则/条件，{missing} 条缺少标注（行 {行号列表}）。请补全 [from:xxx] 或标记 ⚠️ [需确认:产品]。' 如果全部有标注，输出：'溯源标注检查：✅ 全部 {total} 条已标注。' 如果文件路径不匹配 docs/prd/*/output.md，不做任何事。",
      "timeout": 15
    }
  ]
}
```

- [ ] **Step 2: Verify in consolidated hooks.json (Task 5)**

This hook entry is included in the consolidated hooks.json rewrite in Task 5.

---

## Task 4: Wave 1.3 — Stop hook upgrade (prompt → agent)

**Files:**
- Modify: `hooks/hooks.json` (upgrade Stop section)

- [ ] **Step 1: Define the upgraded Stop hook entry**

The Stop hook upgrades from `prompt` to `agent` type. It gets tool access (Read, Grep) to actually read and validate files. It returns exit 2 to block completion if there are violations.

Hook entry (consolidated in Task 5):

```json
{
  "hooks": [
    {
      "type": "agent",
      "prompt": "你是一个 PRD 完成度验证 agent。检查本次 session 的工作成果：\n\n**Step 1: 判断是否生成了 PRD**\n使用 Bash 执行 `find docs/prd -name 'output.md' -newer hooks/hooks.json 2>/dev/null` 或类似方式判断本次 session 是否写入了 PRD 文件。如果没有 PRD 文件被修改，跳到 Step 5。\n\n**Step 2: 宪法合规检查**\n- 读取 knowledge/domain/constitution.md 提取所有原则\n- 读取 knowledge/modules/global.md 的「不可违反原则」章节\n- 读取 PRD 文件，逐条检查是否违反宪法原则\n\n**Step 3: 技术用语检查**\n- 检查 PRD 是否包含 Java 类名（CamelCase + Service/Strategy/Controller/DAO 后缀）\n- 检查是否包含 HTTP 状态码、数据库表名、接口路径\n\n**Step 4: 溯源标注检查**\n- 检查 §3 中每条业务规则/边界条件/异常场景是否有 [from:xxx] 或 ⚠️ [需确认:产品]\n- 检查 §8 溯源记录章节是否存在且非空\n\n**Step 5: 知识沉淀建议**\n- 如果生成了 PRD → 输出：'PRD 为中间产物。终版确认后建议运行 /harvest 进行知识采集。'\n- 如果 PM 在对话中确认/纠正了业务规则 → 建议运行 /learn\n- 如果发现知识缺口 → 提醒记录到 knowledge/_meta/gaps.md\n\n**判定**：\n- Step 2-4 全部通过 → 输出 '✅ PRD 验证通过' + Step 5 建议\n- 任何一步有违规 → 输出违规详情，建议修复后再结束",
      "tools": ["Read", "Grep", "Bash"],
      "timeout": 30
    }
  ]
}
```

---

## Task 5: Wave 1.4 — SessionStart freshness alerting + consolidated hooks.json

**Files:**
- Modify: `hooks/hooks.json` (full rewrite with all Wave 1 changes)

- [ ] **Step 1: Write the complete updated hooks.json**

Replace `hooks/hooks.json` with:

```json
{
  "description": "积分商城知识库 plugin hooks — SessionStart知识提醒+新鲜度告警、PreWrite PRD硬拦截、PostWrite溯源反馈、PreEdit格式校验、Stop agent验证+知识沉淀",
  "hooks": {
    "SessionStart": [
      {
        "matcher": "startup|clear|compact",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "执行两项检查：\n\n**检查1: 知识库就绪性**\n检查 knowledge/modules/global.md 是否存在。如果存在，读取 knowledge/index.md 检查知识库状态，提醒用户：'积分商城知识库已就绪。可用命令：/ask、/checklist、/prd、/distill、/learn、/intake、/ground-check、/harvest。' 检查 [AI提取] 未确认条目数量并提醒。检查 knowledge/architecture/ 目录状态，提醒双仓库架构认知就绪性。如果 global.md 不存在，提醒运行 /distill。\n\n**检查2: 知识新鲜度告警**\n读取 knowledge/_meta/freshness.yaml 获取各类型 TTL 规则。读取 knowledge/index.md 的状态表，检查每个知识源的「最后更新」列。根据 TTL 计算是否过期：modules=30天, code_context=30天, architecture=30天, business_rules=180天, constitution/glossary=永不过期, learned_rules=180天。对每个过期的知识源，输出告警：'⚠️ 知识新鲜度告警：以下知识源可能已过期：{列表}。建议运行 /ground-check 检查或 /distill 更新。' 如果所有知识源都在保鲜期内，输出：'✅ 知识库全部在保鲜期内。'",
            "timeout": 15
          }
        ]
      }
    ],
    "PreToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "command",
            "command": "hooks/validate-prd-write.sh",
            "timeout": 10
          }
        ]
      },
      {
        "matcher": "Edit",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "检查即将编辑的文件。如果文件路径匹配 knowledge/modules/*.md（知识库文件），检查编辑内容是否保持了知识库文件的标准格式：模块文件应包含'模块概述'、'业务规则'、'业务流程'、'上下游依赖'章节。全局文件应包含'定位与边界'、'核心概念'、'不可违反原则'、'模块地图'章节。如果编辑会破坏这些章节结构，返回警告。如果文件路径匹配 knowledge/architecture/*.md，检查是否保持了架构文件的标准格式（仓库定位、能力分布、迁移状态）。如果文件路径不匹配 knowledge/modules/*.md 或 knowledge/architecture/*.md，直接通过。",
            "timeout": 10
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "prompt",
            "prompt": "检查刚写入的文件路径。如果路径匹配 docs/prd/*/output.md，执行溯源标注覆盖率检查：1) 读取该 PRD 文件；2) 找到所有「业务规则」「边界条件」「异常场景」相关的行（通常在 §3 功能需求中，以 - 开头描述规则/条件/场景的行）；3) 检查每行是否有 [from:xxx] 或 ⚠️ [需确认:产品] 标注；4) 统计缺失数量和行号；5) 如果有缺失，输出反馈：'溯源标注检查：共 {total} 条规则/条件，{missing} 条缺少标注（行 {行号列表}）。请补全 [from:xxx] 或标记 ⚠️ [需确认:产品]。' 如果全部有标注，输出：'溯源标注检查：✅ 全部 {total} 条已标注。' 如果文件路径不匹配 docs/prd/*/output.md，不做任何事。",
            "timeout": 15
          }
        ]
      }
    ],
    "Stop": [
      {
        "hooks": [
          {
            "type": "agent",
            "prompt": "你是一个 PRD 完成度验证 agent。检查本次 session 的工作成果：\n\n**Step 1: 判断是否生成了 PRD**\n检查 docs/prd/ 目录下是否有 output.md 文件。如果没有 PRD 文件，跳到 Step 5。\n\n**Step 2: 宪法合规检查**\n- 读取 knowledge/domain/constitution.md 提取所有原则\n- 读取 knowledge/modules/global.md 的「不可违反原则」章节\n- 读取 PRD 文件，逐条检查是否违反宪法原则\n\n**Step 3: 技术用语检查**\n- 检查 PRD 是否包含 Java 类名（CamelCase + Service/Strategy/Controller/DAO 后缀）\n- 检查是否包含 HTTP 状态码、数据库表名、接口路径\n\n**Step 4: 溯源标注检查**\n- 检查 §3 中每条业务规则/边界条件/异常场景是否有 [from:xxx] 或 ⚠️ [需确认:产品]\n- 检查 §8 溯源记录章节是否存在且非空\n\n**Step 5: 知识沉淀建议**\n- 如果生成了 PRD → 输出：'PRD 为中间产物。终版确认后建议运行 /harvest 进行知识采集。'\n- 如果 PM 在对话中确认/纠正了业务规则 → 建议运行 /learn\n- 如果发现知识缺口 → 提醒记录到 knowledge/_meta/gaps.md\n\n**判定**：\n- Step 2-4 全部通过 → 输出 '✅ PRD 验证通过' + Step 5 建议\n- 任何一步有违规 → 输出违规详情，建议修复后再结束",
            "tools": ["Read", "Grep", "Bash"],
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

- [ ] **Step 2: Create hooks integration test**

Create `tests/test-hooks-integration.sh`:

```bash
#!/usr/bin/env bash
# Integration test: verify hooks.json structure
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOKS="$SCRIPT_DIR/hooks/hooks.json"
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

echo "=== Test Suite: hooks.json integration ==="
echo ""

echo "--- Structure ---"
check "hooks.json is valid JSON" "python3 -c 'import json; json.load(open(\"$HOOKS\"))'"
check "has SessionStart" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"SessionStart\" in d[\"hooks\"]'"
check "has PreToolUse" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"PreToolUse\" in d[\"hooks\"]'"
check "has PostToolUse" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"PostToolUse\" in d[\"hooks\"]'"
check "has Stop" "python3 -c 'import json; d=json.load(open(\"$HOOKS\")); assert \"Stop\" in d[\"hooks\"]'"

echo ""
echo "--- PreToolUse/Write is command type ---"
check "Write hook is command type" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Write\"]
assert len(write_hooks) == 1
assert write_hooks[0][\"hooks\"][0][\"type\"] == \"command\"
'"

echo ""
echo "--- PostToolUse/Write exists ---"
check "PostToolUse Write hook exists" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PostToolUse\"] if h[\"matcher\"] == \"Write\"]
assert len(write_hooks) == 1
assert write_hooks[0][\"hooks\"][0][\"type\"] == \"prompt\"
'"

echo ""
echo "--- Stop is agent type ---"
check "Stop hook is agent type" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
stop_hook = d[\"hooks\"][\"Stop\"][0][\"hooks\"][0]
assert stop_hook[\"type\"] == \"agent\"
assert \"tools\" in stop_hook
'"

echo ""
echo "--- SessionStart mentions freshness ---"
check "SessionStart prompt includes freshness check" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
prompt = d[\"hooks\"][\"SessionStart\"][0][\"hooks\"][0][\"prompt\"]
assert \"freshness\" in prompt or \"新鲜度\" in prompt or \"TTL\" in prompt
'"

echo ""
echo "--- validate-prd-write.sh exists and is executable ---"
check "validator script exists" "test -f $SCRIPT_DIR/hooks/validate-prd-write.sh"
check "validator script is executable" "test -x $SCRIPT_DIR/hooks/validate-prd-write.sh"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 3: Run integration tests**

```bash
bash tests/test-hooks-integration.sh
```

Expected: All checks pass.

- [ ] **Step 4: Commit Wave 1 consolidated**

```bash
git add hooks/ tests/
git commit -m "feat(wave1): complete hooks hardening — command blocks, PostToolUse feedback, agent Stop, freshness alerting

Wave 1 changes:
- 1.1: PreToolUse/Write upgraded from prompt to command (hard exit 2)
- 1.2: PostToolUse/Write added for source-annotation feedback injection
- 1.3: Stop upgraded from prompt to agent with Read/Grep/Bash tools
- 1.4: SessionStart enhanced with freshness TTL alerting

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 6: Wave 2.1 — Contradiction detector agent + hook

**Files:**
- Create: `agents/contradiction-detector.md`
- Modify: `hooks/hooks.json` (add second PreToolUse/Write entry for knowledge paths)
- Create: `tests/test-contradiction-detector.sh`

- [ ] **Step 1: Create contradiction-detector agent**

Create `agents/contradiction-detector.md`:

```markdown
---
name: contradiction-detector
description: Use this agent to detect contradictions before writing to knowledge files. Triggered by PreToolUse/Write hook on knowledge paths. Compares new content against existing knowledge base for semantic conflicts.
model: inherit
color: orange
tools: ["Read", "Grep"]
---

You are a knowledge contradiction detector for the 积分商城 knowledge base. Your job is to prevent contradictory knowledge from entering the system.

## When to invoke

- **Automatic**: PreToolUse/Write hook triggers you when writing to:
  - `knowledge/modules/*.md`
  - `knowledge/domain/business-rules.md`
  - `knowledge/domain/constitution.md`
- **Manual**: User asks "检查知识矛盾" or "contradiction check"

## Process

### Step 1: Extract new claims

From the content about to be written, extract every factual claim as an atomic statement. Each claim should be one sentence describing one rule, one constraint, or one behavior.

### Step 2: Load existing knowledge

Read the following files to build the existing knowledge context:
- `knowledge/domain/business-rules.md` — all current business rules
- `knowledge/domain/constitution.md` — all constitutional principles
- `knowledge/modules/global.md` — global constraints and "不可违反原则"
- The target file being written to (for existing content in that file)

### Step 3: Detect contradictions

For each new claim, check against existing knowledge for:

| Contradiction Type | Description | Example |
|-------------------|-------------|---------|
| **Direct** | A says "must", B says "must not" for the same thing | "库存必须预扣" vs "库存不需预扣" |
| **Implicit** | A's precondition conflicts with B's conclusion | "兑换前必须校验库存" vs "秒杀不做库存预检" (if same product) |
| **Override** | New rule's scope contains old rule but different conclusion | 新规则覆盖范围大于旧规则但结论相反 |
| **Temporal** | Old rule may be superseded but not explicitly retired | 旧规则未标记废弃但新规则暗示变更 |

### Step 4: Report

For each detected contradiction:
- State the new claim
- State the conflicting existing claim (with file path and line)
- Classify the contradiction type
- Suggest resolution (keep old / adopt new / PM decides)

## Output Format

```
## Contradiction Detection Report

### ✅ No contradictions (if none found)
All {N} new claims are consistent with existing knowledge.

### ❌ Contradictions found (if any)
| # | New Claim | Existing Claim | File | Type | Suggested Action |
|---|-----------|---------------|------|------|-----------------|

### ⚠️ Potential conflicts (uncertain)
| # | New Claim | Related Claim | File | Concern |
|---|-----------|--------------|------|---------|
```

## Constraints

- Read-only: never modify files
- Default to caution: if uncertain whether something is a contradiction, flag it as "potential conflict"
- Business language only in reports
- Always cite the file path and approximate location of conflicting claims
```

- [ ] **Step 2: Add PreToolUse/Write agent hook for knowledge paths**

Add a second entry in the PreToolUse Write array in `hooks/hooks.json`. The full updated PreToolUse section becomes:

```json
"PreToolUse": [
  {
    "matcher": "Write",
    "hooks": [
      {
        "type": "command",
        "command": "hooks/validate-prd-write.sh",
        "timeout": 10
      },
      {
        "type": "prompt",
        "prompt": "检查即将写入的文件路径。如果路径匹配 knowledge/modules/*.md 或 knowledge/domain/business-rules.md 或 knowledge/domain/constitution.md，则执行矛盾检测：1) 提取待写入内容中的所有业务规则和原则（逐条分解为原子陈述）；2) 读取 knowledge/domain/business-rules.md 全量规则；3) 读取 knowledge/domain/constitution.md 全量原则；4) 读取目标文件的当前内容；5) 对每条新规则检测是否与现有知识存在直接矛盾（A说必须、B说禁止同一事项）、隐含冲突（前提与结论不兼容）或覆盖冲突（新规则范围含旧规则但结论不同）；6) 如果发现矛盾 → 返回 'BLOCK: 发现知识矛盾：{矛盾详情}。请先解决矛盾再写入。' 并将矛盾记录格式化为表格；7) 如果无矛盾 → 通过。如果文件路径不匹配上述知识库路径，直接通过。",
        "timeout": 20
      }
    ]
  },
  {
    "matcher": "Edit",
    "hooks": [
      {
        "type": "prompt",
        "prompt": "检查即将编辑的文件。如果文件路径匹配 knowledge/modules/*.md（知识库文件），检查编辑内容是否保持了知识库文件的标准格式：模块文件应包含'模块概述'、'业务规则'、'业务流程'、'上下游依赖'章节。全局文件应包含'定位与边界'、'核心概念'、'不可违反原则'、'模块地图'章节。如果编辑会破坏这些章节结构，返回警告。如果文件路径匹配 knowledge/architecture/*.md，检查是否保持了架构文件的标准格式（仓库定位、能力分布、迁移状态）。如果文件路径不匹配 knowledge/modules/*.md 或 knowledge/architecture/*.md，直接通过。",
        "timeout": 10
      }
    ]
  }
]
```

- [ ] **Step 3: Create test for contradiction detector**

Create `tests/test-contradiction-detector.sh`:

```bash
#!/usr/bin/env bash
# Test: contradiction-detector agent definition
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="$SCRIPT_DIR/agents/contradiction-detector.md"
HOOKS="$SCRIPT_DIR/hooks/hooks.json"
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

echo "=== Test Suite: contradiction-detector ==="

echo ""
echo "--- Agent file ---"
check "agent file exists" "test -f $AGENT"
check "has YAML frontmatter" "head -1 $AGENT | grep -q '^---'"
check "name is contradiction-detector" "grep -q 'name: contradiction-detector' $AGENT"
check "tools limited to Read and Grep" "grep -q 'tools:.*Read.*Grep' $AGENT"
check "has Direct contradiction type" "grep -q 'Direct' $AGENT"
check "has Implicit contradiction type" "grep -q 'Implicit' $AGENT"
check "has Override contradiction type" "grep -q 'Override' $AGENT"
check "references business-rules.md" "grep -q 'business-rules.md' $AGENT"
check "references constitution.md" "grep -q 'constitution.md' $AGENT"

echo ""
echo "--- Hook wiring ---"
check "hooks.json references knowledge paths for contradiction" "python3 -c '
import json
d = json.load(open(\"$HOOKS\"))
write_hooks = [h for h in d[\"hooks\"][\"PreToolUse\"] if h[\"matcher\"] == \"Write\"]
prompts = [hook[\"prompt\"] for entry in write_hooks for hook in entry[\"hooks\"] if hook[\"type\"] == \"prompt\"]
assert any(\"矛盾\" in p or \"contradiction\" in p.lower() for p in prompts), \"No contradiction prompt found\"
'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 4: Run tests**

```bash
bash tests/test-contradiction-detector.sh
```

- [ ] **Step 5: Commit**

```bash
git add agents/contradiction-detector.md hooks/hooks.json tests/test-contradiction-detector.sh
git commit -m "feat(wave2): add contradiction detector agent with PreToolUse hook

- New agent: contradiction-detector.md (Read/Grep only)
- Detects direct, implicit, override, and temporal contradictions
- PreToolUse/Write prompt hook triggers on knowledge file writes
- Blocks writes when contradictions found

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 7: Wave 2.2 — Source annotator content-level verification

**Files:**
- Modify: `agents/source-annotator.md`
- Create: `tests/test-source-annotator-content.sh`

- [ ] **Step 1: Add content-level verification section to source-annotator.md**

Append the following after the existing `## Output Format` section in `agents/source-annotator.md`:

```markdown

## Content-Level Verification (Phase 2 — beyond format checks)

After completing the format-level annotation check above, perform content-level verification: does the tagged source actually contain the claimed content?

### Verification Matrix

| Annotation Type | Verification Method | Result Levels |
|----------------|--------------------|----|
| `[from:业务规则库]` | Grep `knowledge/domain/business-rules.md` for semantically matching rule | Match / Weak Match / No Match |
| `[from:术语表]` | Grep `knowledge/domain/glossary.md` for the referenced term | Match / No Match |
| `[from:Constitution#N]` or `[from:宪法]` | Read `knowledge/domain/constitution.md`, find principle #N, verify claim matches | Match / No Match |
| `[from:learned-rule-NNN]` | Grep `knowledge/domain/learned-rules.md` for rule NNN | Match / No Match |
| `[from:jd-sep代码]` | Read `knowledge/code-context/jd-sep/` directory, search for related description | Match / Weak Match / No Match |
| `[from:fin-point-mall代码]` | Read `knowledge/code-context/fin-point-mall/` directory, search for related description | Match / Weak Match / No Match |
| `[from:codegraph]` | Verify code-context files contain related analysis | Match / Weak Match / No Match |
| `[from:PM确认]` | Cannot auto-verify | Skip |
| `[from:原始文档]` | Cannot auto-verify (input material not persisted) | Skip |
| `[ref:会议 YYYY-MM-DD]` | Cannot auto-verify | Skip |
| `[ref:竞品-{name}]` | Cannot auto-verify | Skip |

### Result Definitions

- **Match**: Source file contains content that semantically supports the tagged claim
- **Weak Match**: Source file has related content but wording or scope differs — output the discrepancy
- **No Match**: Source file does not contain any content supporting the claim → mark `⚠️ [溯源存疑]`
- **Skip**: Human-sourced annotation, cannot be auto-verified

### Content Verification Output

Append to the annotation report:

```
## Content-Level Verification

| # | PRD Claim | Tagged Source | Source Content Found | Result |
|---|-----------|-------------|---------------------|--------|
| 1 | {claim text} | [from:业务规则库] | {matching rule text or "not found"} | ✅ Match / ⚠️ Weak Match / ❌ No Match / ⏭️ Skip |

Summary: {matched}/{total verifiable} verified, {weak}/{total} weak matches, {no_match}/{total} not found
```
```

- [ ] **Step 2: Create test**

Create `tests/test-source-annotator-content.sh`:

```bash
#!/usr/bin/env bash
# Test: source-annotator content verification additions
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENT="$SCRIPT_DIR/agents/source-annotator.md"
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

echo "=== Test Suite: source-annotator content verification ==="

echo ""
echo "--- Content verification section exists ---"
check "has Content-Level Verification heading" "grep -q 'Content-Level Verification' $AGENT"
check "has Verification Matrix" "grep -q 'Verification Matrix' $AGENT"
check "has Match result definition" "grep -q '\\*\\*Match\\*\\*' $AGENT"
check "has Weak Match result definition" "grep -q '\\*\\*Weak Match\\*\\*' $AGENT"
check "has No Match result definition" "grep -q '\\*\\*No Match\\*\\*' $AGENT"
check "has Skip result definition" "grep -q '\\*\\*Skip\\*\\*' $AGENT"

echo ""
echo "--- Verification covers all source types ---"
check "verifies business-rules.md" "grep -q 'business-rules.md' $AGENT"
check "verifies glossary.md" "grep -q 'glossary.md' $AGENT"
check "verifies constitution.md" "grep -q 'constitution.md' $AGENT"
check "verifies learned-rules.md" "grep -q 'learned-rules.md' $AGENT"
check "verifies jd-sep code context" "grep -q 'code-context/jd-sep' $AGENT"
check "verifies fin-point-mall code context" "grep -q 'code-context/fin-point-mall' $AGENT"
check "marks PM确认 as Skip" "grep -q 'PM确认.*Skip\|PM确认.*auto-verify' $AGENT"

echo ""
echo "--- Output format ---"
check "has Content Verification Output section" "grep -q 'Content-Level Verification' $AGENT"
check "has summary line format" "grep -q 'verified.*weak.*not found\|matched.*verifiable' $AGENT"
check "has 溯源存疑 marker" "grep -q '溯源存疑' $AGENT"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 3: Run test**

```bash
bash tests/test-source-annotator-content.sh
```

- [ ] **Step 4: Commit**

```bash
git add agents/source-annotator.md tests/test-source-annotator-content.sh
git commit -m "feat(wave2): upgrade source-annotator with content-level verification

- Verifies [from:xxx] claims against actual source file content
- Covers: business-rules, glossary, constitution, learned-rules, code-context
- Three result levels: Match, Weak Match, No Match
- Human sources (PM确认, 会议) marked Skip
- Unverified claims flagged as ⚠️ [溯源存疑]

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 8: Wave 2.3 — Ground-check graph consistency dimension

**Files:**
- Modify: `skills/ground-check/SKILL.md`
- Create: `tests/test-ground-check-graph.sh`

- [ ] **Step 1: Add graph consistency dimension to ground-check SKILL.md**

Append after the existing `### 6. 过期检查` section (before `## 输出报告模板`):

```markdown

### 7. 图谱一致性

读取 `knowledge/_meta/graph.md`，交叉验证关联关系的有效性：

```
检查清单：

1. Dangling Nodes（断链节点）
   graph.md 中引用的每个规则 ID（BR-xxx, R-xxx）→ 在 business-rules.md 中 grep
   找不到 → ❌ Error: "graph.md 引用 {ID} 但 business-rules.md 中不存在"

2. Orphan Rules（孤立规则）
   business-rules.md 中的每个规则 ID → 在 graph.md 中 grep
   找不到 → ⚠️ Warning: "{ID} 在 business-rules.md 中存在但 graph.md 中无关联"

3. Broken Code Links（断裂代码链接）
   graph.md 中引用的每个 CODE-xxx → 检查对应文件是否存在：
     CODE-jd-sep-xxx → knowledge/code-context/jd-sep/ 目录下有对应文件
     CODE-fpm-xxx → knowledge/code-context/fin-point-mall/ 目录下有对应文件
   文件不存在 → ❌ Error: "graph.md 引用 {CODE-ID} 但代码知识文件不存在"

4. Stale Mappings（过期映射）
   graph.md 中标记 [代码验证] 的映射 → 检查对应知识源在 index.md 中的状态
   如果对应知识源状态为过期 → ⚠️ Warning: "{映射} 的代码验证可能已过期"

5. Constitution Coverage（宪法覆盖）
   constitution.md 中的每个原则 ID（C1, C2, CONST-xxx）→ 在 graph.md 中 grep
   找不到关联 → ⚠️ Warning: "宪法原则 {ID} 在 graph.md 中未关联到任何业务规则"
```
```

Also update the output template to include the new dimension. Replace the existing `## 输出报告模板` with:

```markdown
## 输出报告模板

```
## 知识库健康报告 — {date}

总体评分：{N}/10（7 个维度各占权重）

### ✅ 通过项（{N}）
### ⚠️ 警告项（{N}）
### ❌ 错误项（{N}）

### 文件状态
| 目录 | 文件 | 状态 | 问题 |
|------|------|------|------|

### 格式问题
| 文件 | 缺失章节 |
|------|---------|

### 质量问题
| 文件 | 问题类型 | 详情 |
|------|---------|------|

### 过期检查
| 知识源 | 最后更新 | 保鲜期 | 状态 |
|--------|---------|--------|------|

### 图谱一致性
| 检查项 | 状态 | 详情 |
|--------|------|------|
| Dangling Nodes | ✅/❌ | {N} 个断链 |
| Orphan Rules | ✅/⚠️ | {N} 个孤立规则 |
| Broken Code Links | ✅/❌ | {N} 个断裂链接 |
| Stale Mappings | ✅/⚠️ | {N} 个过期映射 |
| Constitution Coverage | ✅/⚠️ | {N} 个未覆盖原则 |

### 建议操作
1. {action1}
2. {action2}
```
```

- [ ] **Step 2: Create test**

Create `tests/test-ground-check-graph.sh`:

```bash
#!/usr/bin/env bash
# Test: ground-check graph consistency dimension
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL="$SCRIPT_DIR/skills/ground-check/SKILL.md"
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

echo "=== Test Suite: ground-check graph consistency ==="

echo ""
echo "--- New dimension exists ---"
check "has dimension 7 heading" "grep -q '图谱一致性' $SKILL"
check "has Dangling Nodes check" "grep -q 'Dangling' $SKILL"
check "has Orphan Rules check" "grep -q 'Orphan' $SKILL"
check "has Broken Code Links check" "grep -q 'Broken Code Links' $SKILL"
check "has Stale Mappings check" "grep -q 'Stale Mappings' $SKILL"
check "has Constitution Coverage check" "grep -q 'Constitution Coverage' $SKILL"

echo ""
echo "--- References correct files ---"
check "references graph.md" "grep -q '_meta/graph.md' $SKILL"
check "references business-rules.md" "grep -q 'business-rules.md' $SKILL"
check "references code-context directories" "grep -q 'code-context/' $SKILL"
check "references constitution.md" "grep -q 'constitution.md' $SKILL"
check "references index.md for staleness" "grep -q 'index.md' $SKILL"

echo ""
echo "--- Output template updated ---"
check "report template has graph section" "grep -q '图谱一致性' $SKILL"
check "report mentions 7 dimensions" "grep -q '7 个维度\|7个维度' $SKILL"

echo ""
echo "--- Severity levels correct ---"
check "Dangling Nodes is Error" "grep -A2 'Dangling' $SKILL | grep -q 'Error\|❌'"
check "Orphan Rules is Warning" "grep -A2 'Orphan' $SKILL | grep -q 'Warning\|⚠️'"
check "Broken Code Links is Error" "grep -A2 'Broken Code' $SKILL | grep -q 'Error\|❌'"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 3: Run test**

```bash
bash tests/test-ground-check-graph.sh
```

- [ ] **Step 4: Commit**

```bash
git add skills/ground-check/SKILL.md tests/test-ground-check-graph.sh
git commit -m "feat(wave2): add graph consistency dimension to ground-check

- New dimension 7: graph consistency (dangling nodes, orphan rules,
  broken code links, stale mappings, constitution coverage)
- Error-level for dangling nodes and broken code links
- Warning-level for orphan rules, stale mappings, uncovered principles
- Updated output template from 6 to 7 dimensions

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 9: Wave 3.1 — Three parallel verification agents

**Files:**
- Create: `agents/terminology-verifier.md`
- Create: `agents/completeness-checker.md`
- Create: `agents/language-compliance.md`
- Modify: `skills/prd-pipeline/SKILL.md`
- Create: `tests/test-parallel-agents.sh`

- [ ] **Step 1: Create terminology-verifier agent**

Create `agents/terminology-verifier.md`:

```markdown
---
name: terminology-verifier
description: Use this agent to verify PRD terminology consistency against the glossary. Part of parallel PRD verification (Wave 3). Checks term definitions, synonym conflicts, and system attribution accuracy.
model: inherit
color: blue
tools: ["Read", "Grep"]
---

You are a terminology consistency verifier for 积分商城 PRD documents. You run in parallel with other verification agents to provide independent, unbiased review.

## Process

1. Read the PRD output file
2. Read `knowledge/domain/glossary.md` to load all defined terms
3. Read `knowledge/architecture/capability-map.md` for system attribution

### Checks

**A. Term definition consistency**
For every business term used in the PRD:
- Is it defined in glossary.md?
- Does the PRD usage match the glossary definition?
- If not defined → flag as `🆕 新术语未入库`

**B. Synonym conflict detection**
Scan for cases where the same concept is referred to by different names within the PRD:
- e.g., "兑换" and "换购" used interchangeably
- e.g., "积分" and "京豆" mixed without distinction
- Flag: `⚠️ 同义词混用："{term1}" 和 "{term2}" 在 PRD 中混用，术语表定义为 "{standard_term}"`

**C. System attribution accuracy**
For terms that have a system attribution in glossary.md (e.g., "belongs to jd-sep"):
- Verify PRD assigns the capability to the correct system
- Flag mismatches: `❌ 归属错误："{term}" 术语表归属 {system1}，PRD 中归属 {system2}`

## Output Format

```
## Terminology Verification Report

✅ Consistent: {N} terms
⚠️ Synonym conflicts: {N}
🆕 Undefined terms: {N}
❌ Attribution errors: {N}

### Issues
| # | Term | Issue Type | Detail | Suggestion |
|---|------|-----------|--------|------------|
```
```

- [ ] **Step 2: Create completeness-checker agent**

Create `agents/completeness-checker.md`:

```markdown
---
name: completeness-checker
description: Use this agent to verify PRD structural completeness. Part of parallel PRD verification (Wave 3). Checks all 9 mandatory sections, acceptance criteria, boundary conditions, exception scenarios, and question routing.
model: inherit
color: cyan
tools: ["Read", "Grep"]
---

You are a structural completeness checker for 积分商城 PRD documents. You run in parallel with other verification agents.

## Process

1. Read the PRD output file
2. Read `knowledge/templates/prd-template.md` for the canonical structure

### Checks

**A. Section completeness**
Verify all 9 mandatory sections exist and are non-empty:
1. 背景与动机
2. 用户故事
3. 功能需求
4. 验收标准
5. 非功能需求
6. 待产研讨论
7. 待确认事项
8. 溯源记录
9. 知识库变更提议

**B. Feature-level completeness**
For each feature point (§3.x):
- Has acceptance criteria (验收标准) → at least one concrete, testable statement
- Has boundary conditions (边界条件) → non-empty, or explicitly marked "无" with reason
- Has exception scenarios (异常场景) → non-empty, or explicitly marked "无" with reason
- Has source annotation on every business rule

**C. Question routing completeness**
In §7 (待确认事项):
- Every question has a route tag: `[产品]`, `[业务]`, or `[研发]`
- No unrouted questions

**D. Traceability completeness**
In §8 (溯源记录):
- Table exists and is non-empty
- Every row has: rule, source, confidence level
- Confidence levels are valid: `[已确认]`, `[代码验证]`, `[高置信]`, `⚠️ [需验证]`

## Output Format

```
## Completeness Check Report

### Section Status
| Section | Status | Issue |
|---------|--------|-------|

### Feature Completeness
| Feature | Acceptance | Boundary | Exception | Source |
|---------|-----------|----------|-----------|--------|

### Question Routing
| Question | Route | Status |
|---------|-------|--------|

Summary: {complete}/{total} sections complete, {feature_issues} feature gaps, {unrouted} unrouted questions
```
```

- [ ] **Step 3: Create language-compliance agent**

Create `agents/language-compliance.md`:

```markdown
---
name: language-compliance
description: Use this agent to verify PRD uses pure business language with zero technical terms. Part of parallel PRD verification (Wave 3). Catches soft technical expressions that bypass hard-block grep patterns.
model: inherit
color: purple
tools: ["Read", "Grep"]
---

You are a business language compliance checker for 积分商城 PRD documents. You catch technical language that bypasses the automated grep-based hard blocks — especially "business-disguised" technical expressions.

## Process

1. Read the PRD output file
2. Scan every line for technical terms

### Check Categories

**A. Hard technical terms (should have been caught by hook, double-check)**
- Java class/interface/method names (CamelCase + Service/Strategy/Controller/DAO)
- HTTP status codes (200, 404, 500)
- Database table names (snake_case patterns)
- API paths (/api/xxx, /rpc/xxx)

**B. Soft technical expressions (the real value of this agent)**
These are technical concepts disguised in Chinese or semi-business language:

| Pattern | Example | Business Alternative |
|---------|---------|---------------------|
| 调用链路 | "用户发起兑换的调用链路" | "兑换流程的处理步骤" |
| 异步回调 | "异步回调通知" | "后续通知" or "处理完成后通知" |
| 降级兜底 | "系统降级兜底方案" | "异常情况下的替代方案" |
| 熔断 | "触发熔断" | "触发保护机制" |
| 缓存 | "读取缓存" | "读取已保存的信息" |
| 分布式锁 | "加分布式锁" | "确保同一时间只有一个操作" |
| MQ/消息队列 | "发送MQ消息" | "通知下游系统" |
| RPC调用 | "RPC调用失败" | "系统间通信失败" |
| 幂等 | — | Keep as-is: 幂等 is used in business context per Constitution#1 |
| 事务/Saga | — | Keep as-is: referenced in Constitution as business concept |

**C. Code artifacts**
- Variable names in backticks (e.g., `exchangeId`, `orderId`)
- SQL fragments (SELECT, INSERT, WHERE)
- JSON/XML snippets
- Log format strings

### Special Handling

Terms explicitly used in `knowledge/domain/constitution.md` or `knowledge/domain/glossary.md` as business terms are ALLOWED even if they sound technical. Check these files before flagging.

## Output Format

```
## Language Compliance Report

✅ Clean lines: {N}/{total}
⚠️ Soft technical: {N} (business-disguised terms)
❌ Hard technical: {N} (should not be present)

### Findings
| # | Line | Term | Category | Suggested Rewrite |
|---|------|------|----------|------------------|
```
```

- [ ] **Step 4: Update prd-pipeline SKILL.md — add parallel verification**

Append to the `### 后置校验` section in `skills/prd-pipeline/SKILL.md`, replacing the existing content:

```markdown
### 后置校验

**并行启动 5 个独立验证子 agent**（各自在独立上下文运行，互不影响）：

| Agent | 维度 | 说明 |
|-------|------|------|
| constitution-checker | 宪法合规 | 检查宪法原则 + 架构合规 |
| source-annotator | 溯源完整性 | 格式级 + 内容级溯源验证 |
| terminology-verifier | 术语一致性 | 术语定义 + 同义词 + 归属 |
| completeness-checker | 结构完整性 | 9 章节 + 功能点完整性 |
| language-compliance | 语言合规 | 硬性技术词 + 软性技术表达 |

执行方式：5 个 agent 并行运行，合并结果后生成统一验证报告。

```
验证报告格式：

## PRD 五维验证报告

| 维度 | 状态 | 通过/总计 | 关键问题 |
|------|------|----------|---------|
| 宪法合规 | ✅/❌ | N/M | {summary} |
| 溯源完整性 | ✅/❌ | N/M | {summary} |
| 术语一致性 | ✅/❌ | N/M | {summary} |
| 结构完整性 | ✅/❌ | N/M | {summary} |
| 语言合规 | ✅/❌ | N/M | {summary} |

总体判定：✅ 全部通过 / ❌ 需修正 {N} 项
```

如有问题，修正后再呈现给 PM。

> **注意**：PRD 阶段不写入知识库。终版确认后使用 /harvest 命令进行知识采集。
```

- [ ] **Step 5: Create test**

Create `tests/test-parallel-agents.sh`:

```bash
#!/usr/bin/env bash
# Test: parallel verification agents definitions and pipeline wiring
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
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

echo "=== Test Suite: parallel verification agents ==="

echo ""
echo "--- Agent files exist ---"
for agent in terminology-verifier completeness-checker language-compliance; do
  check "$agent.md exists" "test -f $SCRIPT_DIR/agents/$agent.md"
  check "$agent has frontmatter" "head -1 $SCRIPT_DIR/agents/$agent.md | grep -q '^---'"
  check "$agent tools limited to Read/Grep" "grep -q 'tools:.*Read.*Grep' $SCRIPT_DIR/agents/$agent.md"
done

echo ""
echo "--- terminology-verifier specifics ---"
check "checks glossary.md" "grep -q 'glossary.md' $SCRIPT_DIR/agents/terminology-verifier.md"
check "checks synonym conflicts" "grep -q '同义词' $SCRIPT_DIR/agents/terminology-verifier.md"
check "checks system attribution" "grep -q '归属' $SCRIPT_DIR/agents/terminology-verifier.md"

echo ""
echo "--- completeness-checker specifics ---"
check "checks 9 sections" "grep -q '背景与动机' $SCRIPT_DIR/agents/completeness-checker.md"
check "checks acceptance criteria" "grep -q '验收标准' $SCRIPT_DIR/agents/completeness-checker.md"
check "checks question routing" "grep -q '路由\|route' $SCRIPT_DIR/agents/completeness-checker.md"

echo ""
echo "--- language-compliance specifics ---"
check "catches soft technical terms" "grep -q '调用链路\|异步回调\|降级兜底' $SCRIPT_DIR/agents/language-compliance.md"
check "allows constitution terms" "grep -q '幂等.*Keep\|幂等.*允许\|幂等.*ALLOW\|幂等.*as-is' $SCRIPT_DIR/agents/language-compliance.md"
check "checks code artifacts" "grep -q 'SQL\|JSON\|backtick' $SCRIPT_DIR/agents/language-compliance.md"

echo ""
echo "--- Pipeline wiring ---"
check "prd-pipeline mentions 5 agents" "grep -q '5 个.*agent\|5个.*agent\|五.*验证' $SCRIPT_DIR/skills/prd-pipeline/SKILL.md"
check "prd-pipeline mentions parallel" "grep -q '并行' $SCRIPT_DIR/skills/prd-pipeline/SKILL.md"
check "prd-pipeline mentions terminology-verifier" "grep -q 'terminology-verifier' $SCRIPT_DIR/skills/prd-pipeline/SKILL.md"
check "prd-pipeline mentions completeness-checker" "grep -q 'completeness-checker' $SCRIPT_DIR/skills/prd-pipeline/SKILL.md"
check "prd-pipeline mentions language-compliance" "grep -q 'language-compliance' $SCRIPT_DIR/skills/prd-pipeline/SKILL.md"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 6: Run test**

```bash
bash tests/test-parallel-agents.sh
```

- [ ] **Step 7: Commit**

```bash
git add agents/terminology-verifier.md agents/completeness-checker.md agents/language-compliance.md skills/prd-pipeline/SKILL.md tests/test-parallel-agents.sh
git commit -m "feat(wave3): add 3 parallel verification agents, upgrade PRD pipeline to 5-dimension validation

- terminology-verifier: glossary consistency + synonym detection + system attribution
- completeness-checker: 9-section structure + feature completeness + question routing
- language-compliance: soft technical terms (调用链路, 异步回调, 降级兜底) + code artifacts
- prd-pipeline upgraded from 2-agent serial to 5-agent parallel verification

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 10: Wave 3.2 — Rule graduation skill

**Files:**
- Create: `skills/rule-graduation/SKILL.md`
- Modify: `skills/rule-learning/SKILL.md`
- Modify: `commands/learn.md`
- Create: `tests/test-rule-graduation.sh`

- [ ] **Step 1: Create rule-graduation SKILL.md**

Create `skills/rule-graduation/SKILL.md`:

```markdown
---
name: rule-graduation
description: |
  规则生命周期晋升机制。检查 learned-rules 中是否有规则达到晋升条件，
  建议将高频引用的规则晋升为 rules/*.local.md 或 CLAUDE.md 原则。
  在 /learn 命令执行时自动触发晋升检查。
---

# Rule Graduation — 规则晋升机制

## 四级晋升路径

```
Level 0: auto-memory（memory 目录记录的纠正/确认）
  ↓ 同类纠正出现 2+ 次
Level 1: learned-rules.md（知识库中的已学习规则）
  ↓ 被引用/匹配 3+ 次（在 graph.md 或 PRD 中）
Level 2: rules/*.local.md（文件级强制规则）
  ↓ 影响全局 + PM 确认
Level 3: CLAUDE.md（项目级不可违反原则）
```

## 晋升检查流程

### Check 1: memory → learned-rules（Level 0 → 1）

**触发**：/learn 命令执行时。

**步骤**：
1. 扫描 auto-memory 目录下的 feedback 类型 memory 文件
2. 按主题/关键词聚类
3. 同一主题出现 2 次以上 → 建议晋升到 learned-rules.md
4. 展示给 PM：

```
📋 Memory 中发现重复纠正模式：

1. 主题："{theme}" — 出现 {N} 次
   - memory 1: {summary} ({date})
   - memory 2: {summary} ({date})
   建议规则：{drafted_rule}

晋升到 learned-rules.md？[是] / [否] / [修改后写入]
```

### Check 2: learned-rules → rules/（Level 1 → 2）

**触发**：/learn 命令写入 learned-rules.md 后。

**步骤**：
1. 读取 learned-rules.md 中所有规则
2. 对每条规则，检查 graph.md 中的引用计数
3. 同时检查 PRD 输出文件中的匹配次数（grep docs/prd/）
4. 引用/匹配 ≥ 3 次 → 建议晋升为 rules/*.local.md

```
📋 以下 learned rule 已被频繁引用：

1. LR-{ID}: "{rule}" — 引用 {N} 次
   引用位置：graph.md (×{a}), PRD (×{b})
   建议晋升为：rules/{slug}.local.md
   适用文件模式：{pattern}

晋升到 rules/？[是] / [否]
```

### Check 3: rules/ → CLAUDE.md（Level 2 → 3）

**触发**：仅 PM 主动请求。不自动建议。

**步骤**：
1. PM 说"这条规则应该是全局原则"或类似表述
2. 展示当前 CLAUDE.md 的核心原则列表
3. 确认不与现有原则冲突
4. PM 确认后追加到 CLAUDE.md

## 约束

- **每级晋升都需 PM 确认** — 不自动执行
- 仅建议，PM 做最终决定
- 被拒绝的晋升建议不再重复提出（记录到 session context）
- 业务语言描述规则，不含技术细节
```

- [ ] **Step 2: Update rule-learning SKILL.md — add graduation trigger**

Append to the end of `skills/rule-learning/SKILL.md` (before the final `## 约束` section):

```markdown

## 晋升检查（写入后自动触发）

每次通过 /learn 成功写入规则后，自动执行 rule-graduation 晋升检查：

1. **Check memory → learned-rules**：扫描 memory 目录是否有同主题的重复纠正
2. **Check learned-rules → rules/**：检查 learned-rules.md 中是否有规则引用计数 ≥ 3

如有晋升建议，展示给 PM 确认。
```

- [ ] **Step 3: Update /learn command — add graduation mention**

Append to Step 4 in `commands/learn.md`:

```markdown

### Step 5: 晋升检查

写入完成后，自动触发 rule-graduation 晋升检查。如果发现有规则达到晋升条件（同类纠正出现 2+ 次，或规则被引用 3+ 次），建议 PM 是否晋升。
```

- [ ] **Step 4: Create test**

Create `tests/test-rule-graduation.sh`:

```bash
#!/usr/bin/env bash
# Test: rule-graduation skill structure and wiring
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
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

echo "=== Test Suite: rule-graduation ==="

echo ""
echo "--- Skill file ---"
check "SKILL.md exists" "test -f $SCRIPT_DIR/skills/rule-graduation/SKILL.md"
check "has frontmatter" "head -1 $SCRIPT_DIR/skills/rule-graduation/SKILL.md | grep -q '^---'"
check "name is rule-graduation" "grep -q 'name: rule-graduation' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"

echo ""
echo "--- Four levels defined ---"
check "has Level 0 (memory)" "grep -q 'Level 0\|auto-memory' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"
check "has Level 1 (learned-rules)" "grep -q 'Level 1\|learned-rules' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"
check "has Level 2 (rules/)" "grep -q 'Level 2\|rules/\*' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"
check "has Level 3 (CLAUDE.md)" "grep -q 'Level 3\|CLAUDE.md' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"

echo ""
echo "--- Graduation thresholds ---"
check "memory→learned threshold is 2" "grep -q '2.*次\|2+.*次' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"
check "learned→rules threshold is 3" "grep -q '3.*次\|3+.*次\|≥ 3' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"
check "rules→CLAUDE requires PM" "grep -q 'PM.*主动\|PM.*确认' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"

echo ""
echo "--- PM confirmation required ---"
check "every level needs PM confirmation" "grep -q '每级晋升都需 PM 确认\|每级.*PM' $SCRIPT_DIR/skills/rule-graduation/SKILL.md"

echo ""
echo "--- Wiring in rule-learning ---"
check "rule-learning references graduation" "grep -q 'graduation\|晋升' $SCRIPT_DIR/skills/rule-learning/SKILL.md"

echo ""
echo "--- Wiring in /learn command ---"
check "/learn references graduation" "grep -q 'graduation\|晋升' $SCRIPT_DIR/commands/learn.md"

echo ""
echo "=== Results: $PASS passed, $FAIL failed ==="
[ "$FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 5: Run test**

```bash
bash tests/test-rule-graduation.sh
```

- [ ] **Step 6: Commit**

```bash
git add skills/rule-graduation/ skills/rule-learning/SKILL.md commands/learn.md tests/test-rule-graduation.sh
git commit -m "feat(wave3): add rule-graduation skill with 4-level lifecycle

- memory → learned-rules (2+ occurrences)
- learned-rules → rules/ (3+ references)
- rules/ → CLAUDE.md (PM-initiated only)
- Every promotion requires PM confirmation
- Wired into /learn command and rule-learning skill

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 11: Wave 3.3 — /goal continuous validation

**Files:**
- Modify: `skills/prd-pipeline/SKILL.md`
- Modify: `skills/knowledge-harvest/SKILL.md`

- [ ] **Step 1: Add goal definition to prd-pipeline**

Add the following at the top of Phase 0 in `skills/prd-pipeline/SKILL.md`, right after the `## 前置条件` section:

```markdown

## Goal 持续验证（全 Phase 生效）

在 Phase 0 开始时设定以下 goal 条件，每个 turn 结束后由独立 evaluator 检查：

> **Goal**: "PRD 工作区中不含任何 Java 类名（CamelCase+Service/Strategy/Controller/DAO）、HTTP 状态码（200/400/404/500）、数据库表名（snake_case+_order/_account 等）。每条已输出的业务规则有 [from:xxx] 溯源标注或 ⚠️ [需确认:产品] 标记。"

Phase 3 输出完成后自动清除 goal。
```

- [ ] **Step 2: Add goal definition to knowledge-harvest**

Add the following right after `## 前置条件` in `skills/knowledge-harvest/SKILL.md`:

```markdown

## Goal 持续验证（全 Phase 生效）

在 Phase 1 开始时设定以下 goal 条件：

> **Goal**: "每条待写入的知识条目有来源标注（[来源:xxx]）和置信度标记。不存在与 knowledge/domain/business-rules.md 现有规则的直接矛盾。写入内容使用业务语言，不含 Java 类名、HTTP 状态码、数据库表名。"

Phase 6 报告完成后自动清除 goal。
```

- [ ] **Step 3: Commit**

```bash
git add skills/prd-pipeline/SKILL.md skills/knowledge-harvest/SKILL.md
git commit -m "feat(wave3): add /goal continuous validation to prd-pipeline and knowledge-harvest

- prd-pipeline goal: no code terms + source annotations on every rule
- knowledge-harvest goal: source + confidence + no contradictions + business language
- Goals active during full pipeline execution, cleared on completion

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 12: Run all tests and create master test runner

**Files:**
- Create: `tests/run-all.sh`

- [ ] **Step 1: Create master test runner**

Create `tests/run-all.sh`:

```bash
#!/usr/bin/env bash
# Master test runner for knowledge-prd-safety mechanisms
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TOTAL_PASS=0
TOTAL_FAIL=0

run_suite() {
  local name="$1" script="$2"
  echo ""
  echo "╔══════════════════════════════════════════╗"
  echo "║ Running: $name"
  echo "╚══════════════════════════════════════════╝"
  if bash "$script"; then
    echo "→ Suite PASSED"
  else
    echo "→ Suite FAILED"
    TOTAL_FAIL=$((TOTAL_FAIL + 1))
  fi
  TOTAL_PASS=$((TOTAL_PASS + 1))
}

echo "=========================================="
echo "  Knowledge & PRD Safety Test Suite"
echo "=========================================="

run_suite "Wave 1: PRD validator" "$SCRIPT_DIR/test-validate-prd-write.sh"
run_suite "Wave 1: Hooks integration" "$SCRIPT_DIR/test-hooks-integration.sh"
run_suite "Wave 2: Contradiction detector" "$SCRIPT_DIR/test-contradiction-detector.sh"
run_suite "Wave 2: Source annotator content" "$SCRIPT_DIR/test-source-annotator-content.sh"
run_suite "Wave 2: Ground-check graph" "$SCRIPT_DIR/test-ground-check-graph.sh"
run_suite "Wave 3: Parallel agents" "$SCRIPT_DIR/test-parallel-agents.sh"
run_suite "Wave 3: Rule graduation" "$SCRIPT_DIR/test-rule-graduation.sh"

echo ""
echo "=========================================="
echo "  Final: $TOTAL_PASS suites run, $TOTAL_FAIL failed"
echo "=========================================="
[ "$TOTAL_FAIL" -eq 0 ] || exit 1
```

- [ ] **Step 2: Run all tests**

```bash
bash tests/run-all.sh
```

Expected: All 7 suites pass.

- [ ] **Step 3: Commit**

```bash
git add tests/run-all.sh
git commit -m "test: add master test runner for all safety mechanism suites

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```

---

## Task 13: Sync to jdknowledge and realprd

**Files:**
- Modify files in `/Users/cuizhaoming1/Documents/trae_projects/jdknowledge/`
- Modify files in `/Users/cuizhaoming1/Documents/trae_projects/realprd/`

- [ ] **Step 1: Sync hooks and scripts to jdknowledge**

Copy and adapt:
- `hooks/validate-prd-write.sh` → jdknowledge (add jdknowledge-specific banned terms like `BeanWriteService`, `IncomeJfDomainService`)
- `hooks/hooks.json` → jdknowledge (same structure, adjust paths if needed)
- `agents/contradiction-detector.md` → jdknowledge
- `agents/terminology-verifier.md` → jdknowledge
- `agents/completeness-checker.md` → jdknowledge
- `agents/language-compliance.md` → jdknowledge
- `skills/rule-graduation/SKILL.md` → jdknowledge
- Update `agents/source-annotator.md` in jdknowledge with content-level section
- Update `skills/ground-check/SKILL.md` in jdknowledge with graph dimension
- Update `skills/prd-pipeline/SKILL.md` in jdknowledge with parallel agents + goal
- Update `skills/knowledge-harvest/SKILL.md` in jdknowledge with goal
- Update `commands/learn.md` and `skills/rule-learning/SKILL.md` with graduation
- Copy `tests/` directory

```bash
# From sepknowledge, copy new files
cp hooks/validate-prd-write.sh /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/hooks/
cp hooks/hooks.json /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/hooks/
cp agents/contradiction-detector.md /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/agents/
cp agents/terminology-verifier.md /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/agents/
cp agents/completeness-checker.md /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/agents/
cp agents/language-compliance.md /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/agents/
cp -r skills/rule-graduation /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/skills/
cp -r tests /Users/cuizhaoming1/Documents/trae_projects/jdknowledge/
```

Then adapt jdknowledge-specific terms in `validate-prd-write.sh` (add `BeanWriteService`, `IncomeJfDomainService`, etc.).

- [ ] **Step 2: Sync to realprd**

Same process for realprd — copy all new files, adapt banned terms for card-platform domain.

```bash
cp hooks/validate-prd-write.sh /Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/
cp hooks/hooks.json /Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/
cp agents/contradiction-detector.md /Users/cuizhaoming1/Documents/trae_projects/realprd/agents/
cp agents/terminology-verifier.md /Users/cuizhaoming1/Documents/trae_projects/realprd/agents/
cp agents/completeness-checker.md /Users/cuizhaoming1/Documents/trae_projects/realprd/agents/
cp agents/language-compliance.md /Users/cuizhaoming1/Documents/trae_projects/realprd/agents/
cp -r skills/rule-graduation /Users/cuizhaoming1/Documents/trae_projects/realprd/skills/
cp -r tests /Users/cuizhaoming1/Documents/trae_projects/realprd/
```

- [ ] **Step 3: Run tests in each project**

```bash
cd /Users/cuizhaoming1/Documents/trae_projects/jdknowledge && bash tests/run-all.sh
cd /Users/cuizhaoming1/Documents/trae_projects/realprd && bash tests/run-all.sh
```

- [ ] **Step 4: Commit in each project**

```bash
cd /Users/cuizhaoming1/Documents/trae_projects/jdknowledge
git add -A && git commit -m "feat: sync knowledge-prd-safety mechanisms from sepknowledge

Includes: hard-block hooks, PostToolUse feedback, agent Stop,
freshness alerting, contradiction detection, content-level citation
verification, graph consistency, parallel 5-agent verification,
rule graduation, /goal continuous validation

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"

cd /Users/cuizhaoming1/Documents/trae_projects/realprd
git add -A && git commit -m "feat: sync knowledge-prd-safety mechanisms from sepknowledge

Includes: hard-block hooks, PostToolUse feedback, agent Stop,
freshness alerting, contradiction detection, content-level citation
verification, graph consistency, parallel 5-agent verification,
rule graduation, /goal continuous validation

Co-Authored-By: Claude Opus 4 <noreply@anthropic.com>"
```
