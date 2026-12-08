# PRD 蓝图阶段 + @reasoning 决策注释 Implementation Plan

> 历史参考：本计划曾按 Superpowers 执行流编写；当前仅作演进记录，不是当前执行指令源。若要恢复其中方案，必须先回到 `docs/superpowers/README.md` 的边界说明和当前 `commands/`、`skills/`、`hooks/`、`knowledge/` 核验。

**Goal:** 给 draft PRD 增加前置功能点蓝图（§0.6）和决策点 @reasoning 推理注释，deliver 版剥离，主要提升 PRD 生成质量并产出可训练的中间数据。

**Architecture:** 轻量方案——只改模板 + Writer 指令 + 2 个 hook 脚本，不新建 agent/skill/command。@reasoning 用 HTML 注释块（5 字段），Markdown 渲染天然隐藏。两个 hook 先 strip @reasoning 块再查技术术语（防误 BLOCK）；deliver 靠裁剪规则 + L0 全文扫描双保险剥离。

**Tech Stack:** Markdown 模板、Claude agent 指令（.md）、bash + awk + grep（hook 脚本）。

**Spec:** `docs/superpowers/specs/2026-07-09-prd-blueprint-and-reasoning-annotations-design.md`

---

## 文件结构

| 文件 | 职责 | 动作 |
|------|------|------|
| `hooks/validate-prd-write.sh` | PreWrite 硬拦截：strip @reasoning 后查技术术语 | Modify |
| `hooks/validate-prd-l0.sh` | Stop 门禁：strip @reasoning 后查技术术语（deliver 兜底不 strip） | Modify |
| `knowledge/templates/draft-template.md` | draft 结构定义：加 §0.6 蓝图 + @reasoning 规范 | Modify |
| `knowledge/templates/deliver-template.md` | deliver 裁剪规则：删 §0.6 + @reasoning | Modify |
| `agents/prd-writer.md` | Writer 指令：先蓝图后正文、决策点同步注 @reasoning | Modify |

**实现顺序**：先 hook（有客观退出码可测，是其他改动的安全网）→ 再模板（定义结构）→ 最后 Writer 指令（消费结构）。hook 先行确保后续任何含 @reasoning 的 draft 不被误拦。

**测试方式说明**：hook 脚本是纯文本处理，用构造输入跑脚本验退出码（真 TDD）。模板/agent 是文档，用"grep 关键锚点存在 + 真实 draft 过 hook 不 BLOCK"验收。所有 hook 测试用临时文件，不污染 `docs/prd/`。

---

## Task 1: validate-prd-write.sh strip @reasoning 块

**Files:**
- Modify: `hooks/validate-prd-write.sh:14`（`content=$(cat)` 之后加 strip）
- Test: `hooks/__tests__/test-reasoning-strip.sh`（新建，纯 bash 断言脚本）

**背景**：脚本从 stdin 读 `content`，`CLAUDE_FILE_PATH` 给路径。只校验 `docs/prd/*/draft/v*.md` 和 `deliver/final.md`。@reasoning 的 `alt-rejected` 字段常含类名/透传字段，必须在 grep 技术术语前删掉整个 `<!-- @reasoning ... -->` 块，否则误 BLOCK。

- [ ] **Step 1: 写失败测试**

Create `hooks/__tests__/test-reasoning-strip.sh`：

```bash
#!/usr/bin/env bash
# Test: @reasoning 块内的技术术语不触发 write-hook BLOCK；正文技术术语仍 BLOCK。
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-write.sh"
export CLAUDE_FILE_PATH="docs/prd/PRD-TEST/draft/v1.md"
fail=0

# Case A: 技术术语只出现在 @reasoning 块内 → 应 PASS (exit 0)
a_in='## 3. 功能需求
### 3.1 结算页推档位
<!-- @reasoning
decision: 判为决策类-选取型
why: 推卡场景多选一
alt-rejected: 非选取型透传—排除，因 queryVirtualCard 不下放
confidence: 高
-->
- 业务规则：按订单金额推荐档位'
echo "$a_in" | bash "$HOOK"; rc=$?
if [ $rc -eq 0 ]; then echo "PASS A: reasoning 内类名不 BLOCK"; else echo "FAIL A: 期望 exit 0 得 $rc"; fail=1; fi

# Case B: 技术术语出现在正文 → 应 BLOCK (exit 2)
b_in='## 3. 功能需求
### 3.1 结算页推档位
- 业务规则：调用 queryVirtualCard 查卡'
echo "$b_in" | bash "$HOOK"; rc=$?
if [ $rc -eq 2 ]; then echo "PASS B: 正文类名仍 BLOCK"; else echo "FAIL B: 期望 exit 2 得 $rc"; fail=1; fi

exit $fail
```

- [ ] **Step 2: 跑测试验证失败**

Run: `bash hooks/__tests__/test-reasoning-strip.sh`
Expected: `FAIL A`（当前脚本会把 reasoning 内的 `queryVirtualCard` 当正文违规，Case A 错误地 exit 2）。Case B 已 PASS。

- [ ] **Step 3: 实现——加 strip 管道**

在 `hooks/validate-prd-write.sh` 第 14 行 `content=$(cat)` 之后，新增一行 strip（在 `violations=""` 之前）：

```bash
content=$(cat)

# Strip @reasoning blocks before term checks: their alt-rejected field
# legitimately names code classes as decision rationale (draft-only,
# stripped from deliver). Same exemption spirit as §8/§9 source zones.
content=$(echo "$content" | awk '
  /<!-- @reasoning/{skip=1}
  skip{if(/-->/){skip=0}; next}
  {print}
')

violations=""
```

- [ ] **Step 4: 跑测试验证通过**

Run: `bash hooks/__tests__/test-reasoning-strip.sh`
Expected: `PASS A` 和 `PASS B` 都出现，脚本 exit 0。

- [ ] **Step 5: 真实 draft 回归**

Run: `CLAUDE_FILE_PATH="docs/prd/PRD-2026-014/draft/v1.md" bash hooks/validate-prd-write.sh < docs/prd/PRD-2026-014/draft/v1.md; echo "rc=$?"`
Expected: `rc=0`（现有真实 draft 无 @reasoning，strip 后行为不变，仍通过）。

---

## Task 2: validate-prd-l0.sh strip @reasoning 块（draft 域），deliver 兜底不 strip

**Files:**
- Modify: `hooks/validate-prd-l0.sh:141-147`（L0-3 的 body 提取 awk，追加 @reasoning skip）
- Test: `hooks/__tests__/test-l0-reasoning-strip.sh`（新建）

**背景**：L0-3 的 body 提取已有 §8/§9 skip 逻辑（141-147 行）。要在**同一个 awk** 里叠加 @reasoning skip（复用现有 skip 变量会冲突，用独立变量 `rskip`）。关键不对称：draft 的 §3 正文 strip @reasoning；但 **deliver/final.md 不 strip**——deliver 本不该有 @reasoning，泄漏进去的类名必须被 L0 全文扫描抓出（兜底保险，spec §4.2）。因 deliver 走的是同一段 body awk，需按 `$KIND` 区分。

- [ ] **Step 1: 写失败测试**

Create `hooks/__tests__/test-l0-reasoning-strip.sh`：

```bash
#!/usr/bin/env bash
# Test: L0 gate 对 draft strip @reasoning（内含类名不 BLOCK）；
#       对 deliver 不 strip（泄漏的 @reasoning 类名仍 BLOCK，兜底保险）。
set -uo pipefail
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
HOOK="$REPO_ROOT/hooks/validate-prd-l0.sh"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
# Fixtures MUST live under draft/ and deliver/ subdirs — l0.sh classifies KIND
# by path (*/deliver/* → deliver, else → draft). A flat final.md would be
# misclassified as draft and silently strip @reasoning, defeating case B.
mkdir -p "$TMP/draft" "$TMP/deliver"
fail=0

# --- Draft: 完整章节骨架 + @reasoning 内含类名 → L0 应放行 @reasoning 术语 ---
# （用 PRD_L0_TARGET 直接指向测试文件，绕过"最新 draft"定位）
draft="$TMP/draft/v1.md"
cat > "$draft" <<'EOF'
## 0. BRD 充分性评估
## 0.5 维度分解
### 组合矩阵
| # | 组合 | 覆盖 |
| 1 | 3.1 | ✅ |
## 0.6 功能点蓝图
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求
### 3.1 结算页推档位
<!-- @reasoning
decision: 决策类-选取型
alt-rejected: 透传—排除，因 queryVirtualCard 不下放
confidence: 高
-->
- 业务规则：按金额推档
## 4. 验收标准
## 5. 非功能需求
## 6. 待产研讨论
## 7. 待确认事项
## 8. 溯源记录
- 3.1 档位规则 [from:core]
## 9. 知识库变更提议
## 10. 迭代状态
EOF
PRD_L0_TARGET="$draft" bash "$HOOK"; rc=$?
if [ $rc -eq 0 ]; then echo "PASS A: draft @reasoning 内类名不 BLOCK"; else echo "FAIL A: 期望 0 得 $rc"; fail=1; fi

# --- Deliver: @reasoning 泄漏 + 内含类名 → L0 应 BLOCK（不 strip，兜底）---
# 断言必须精确到"因类名命中 L0-3 而 BLOCK"，不能只看 rc=2——否则缺章节等
# 无关原因也会 rc=2，变成假通过（本 fixture 章节故意补全，排除干扰）。
deliver="$TMP/deliver/final.md"
cat > "$deliver" <<'EOF'
## 1. 背景与动机
## 2. 用户故事
## 3. 功能需求
### 3.1 结算页推档位
<!-- @reasoning
alt-rejected: 透传—排除，因 queryVirtualCard 不下放
-->
- 业务规则：按金额推档
## 4. 验收标准
## 5. 非功能需求
## 6. 待确认事项
EOF
out="$(PRD_L0_TARGET="$deliver" bash "$HOOK" 2>&1)"; rc=$?
if [ $rc -eq 2 ] && echo "$out" | grep -q "queryVirtualCard"; then
  echo "PASS B: deliver 泄漏类名仍 BLOCK（L0-3 命中）"
else
  echo "FAIL B: 期望 rc=2 且因 queryVirtualCard 命中 L0-3，得 rc=$rc"; fail=1
fi

exit $fail
```

- [ ] **Step 2: 跑测试验证失败**

Run: `bash hooks/__tests__/test-l0-reasoning-strip.sh`
Expected: `FAIL A`（当前 L0-3 未 strip @reasoning，draft 内 `queryVirtualCard` 被当正文违规 → exit 2，Case A 失败）。Case B 已 PASS（deliver 本就全文扫描）。

- [ ] **Step 3: 实现——L0-3 body awk 按 KIND 追加 @reasoning skip**

把 `hooks/validate-prd-l0.sh` 第 141-147 行的 body 提取：

```bash
body="$(echo "$content" | awk '
  /^## 8[\. ]/{skip=1}
  /^## 9[\. ]/{skip=1}
  /^## 10[\. ]/{skip=0}
  /^## [0-7]([\. ]|$)/{skip=0}
  !skip{print}
')"
```

替换为（draft strip @reasoning，deliver 不 strip）：

```bash
# Draft: strip @reasoning blocks (decision rationale legitimately names code
# classes; draft-only). Deliver: do NOT strip — a leaked @reasoning in a
# delivered PRD must be caught by the full-text term scan (safety net, spec §4.2).
if [ "$KIND" = "draft" ]; then
  body="$(echo "$content" | awk '
    /<!-- @reasoning/{rskip=1}
    rskip{if(/-->/){rskip=0}; next}
    /^## 8[\. ]/{skip=1}
    /^## 9[\. ]/{skip=1}
    /^## 10[\. ]/{skip=0}
    /^## [0-7]([\. ]|$)/{skip=0}
    !skip{print}
  ')"
else
  body="$(echo "$content" | awk '
    /^## 8[\. ]/{skip=1}
    /^## 9[\. ]/{skip=1}
    /^## 10[\. ]/{skip=0}
    /^## [0-7]([\. ]|$)/{skip=0}
    !skip{print}
  ')"
fi
```

- [ ] **Step 4: 跑测试验证通过**

Run: `bash hooks/__tests__/test-l0-reasoning-strip.sh`
Expected: `PASS A` 和 `PASS B` 都出现，脚本 exit 0。

- [ ] **Step 5: 真实 draft + deliver 回归**

Run:
```bash
PRD_L0_TARGET="docs/prd/PRD-2026-014/draft/v1.md" bash hooks/validate-prd-l0.sh; echo "draft rc=$?"
PRD_L0_TARGET="docs/prd/PRD-2026-014/deliver/final.md" bash hooks/validate-prd-l0.sh; echo "deliver rc=$?"
```
Expected: 两个 `rc=0`（现有真实文件无 @reasoning，行为不变）。

- [ ] **Step 6: Commit（Task 1+2 一起提交 hook 层）**

```bash
git add hooks/validate-prd-write.sh hooks/validate-prd-l0.sh hooks/__tests__/
git commit -m "feat(hooks): strip @reasoning blocks before tech-term checks

Draft PRDs gain @reasoning decision-rationale blocks whose alt-rejected
field legitimately names code classes. Both PreWrite and L0 hooks now
strip these before term scanning. Deliver stays full-text-scanned as a
leak safety net."
```

> **注**：项目根 `realprd` 非 git 仓库（环境已知）。若 `git add` 报 not a repository，跳过 commit step，改为人工确认文件已改；后续 Task 同理。

---

## Task 3: draft-template.md 加 §0.6 蓝图 + @reasoning 规范

**Files:**
- Modify: `knowledge/templates/draft-template.md:15`（骨架 code block 内 §0.5 后插 §0.6）
- Modify: `knowledge/templates/draft-template.md`（"## 功能点拆分原则" 前新增 "## @reasoning 决策注释规范" 章节）

**背景**：模板第 5-52 行是 draft 章节骨架 code block。§0.6 插在 §0.5（第 15 行 `### 排除声明` 结尾）和 §1（第 16 行）之间。@reasoning 规范作为独立章节加在骨架 block 之后、"## 功能点拆分原则"（第 54 行）之前。

- [ ] **Step 1: 骨架 block 内插入 §0.6**

在 `knowledge/templates/draft-template.md` 第 15 行 `   ### 排除声明` 之后、第 16 行 `## 1. 背景与动机` 之前，插入：

```
## 0.6 功能点蓝图（先骨架后正文）
   | # | 功能点 | 需求类型 | 主拆分轴 | in(核心入参) | out(核心出参) |
   ### 拆分决策注释（每个拆分/类型判定用 @reasoning，见下方规范）
```

- [ ] **Step 2: 骨架 block 后新增 @reasoning 规范章节**

在第 52 行骨架 code block 结束（` ``` `）之后、第 54 行 `## 功能点拆分原则` 之前，插入完整章节：

````markdown
## @reasoning 决策注释规范

> draft 阶段专用。把 PRD 从"直接结果数据"升级为带推导链的中间产物——主要提升生成质量（写 why 倒逼推理走完整），顺带产出可训练数据。**deliver 版全部剥离。**

### 只注决策点，不逐条注（防噪音闸门）

判据同代码注释：**这条推导删掉，读者/训练能否自己还原？能→不注，不能→注。**

| 注（决策点） | 不注 |
|---|---|
| 为什么判这个需求类型 | 纯转录字段（本金=当单×比例，why 即 [from:core]） |
| 为什么这么拆功能点 | 显然的业务规则 |
| 为什么选这个骨架（选取型/非选取型等） | KB 直接命中、无推导的内容 |
| 为什么排除某个"看似该做"的点 | |
| **为什么没追问**（KB 已答/宪法已定） | |
| 非唯一解方案为什么这么选（M-IMPACT 推导） | |

"为什么没做 X"这类反向决策是结果数据里最缺、训练价值最高的信号，重点注。

### 结构（4 固定字段，HTML 注释块）

```
<!-- @reasoning
decision: {做了什么决策，一句话}
why: {为什么，回溯到 KB事实/宪法/BRD举例}
alt-rejected: {排除了什么看似合理的选项 + 为什么排除}
confidence: 高/中/低（+依据，如"Core §3.1 佐证"/"仅Product层无代码佐证"）
-->
```

- 用 HTML 注释 `<!-- -->`：Markdown 渲染天然隐藏，人读正文不碍眼，机器可提取。
- **放置位置**：紧贴被决策内容上方。功能点级注在 `### 3.N` 上方；功能点内细节决策（如选取规则）注在该规则上方；蓝图拆分决策注在 §0.6 表格下方。

### 示例

```markdown
## 0.6 功能点蓝图

| # | 功能点 | 需求类型 | 主拆分轴 | in(核心入参) | out(核心出参) |
|---|--------|---------|---------|--------------|--------------|
| 3.1 | 结算页新人推档位 | 决策类-选取型 | 场景×人群 | 订单金额+用户标 | 推荐档位 |
| 3.2 | 商详页新人推档位 | 决策类-选取型 | 场景×人群 | 商品价+用户标 | 推荐档位 |

<!-- @reasoning
decision: 拆 4 个功能点（结算/商详 × 新/老），不拆 8 个
why: 场景×人群是决策类主拆分轴；上浮vs固定是同一功能点内互斥配置，不拆 [from:draft-template 拆分原则]
alt-rejected: 按策略拆 8 个—排除，策略是配置项非独立单元
confidence: 高
-->
```
````

- [ ] **Step 3: 验证锚点存在**

Run:
```bash
grep -n "## 0.6 功能点蓝图" knowledge/templates/draft-template.md
grep -n "## @reasoning 决策注释规范" knowledge/templates/draft-template.md
grep -c "alt-rejected" knowledge/templates/draft-template.md
```
Expected: §0.6 出现 2 次（骨架 block 内 + 示例内），@reasoning 规范章节 1 次，`alt-rejected` = 2 次（结构定义块 + 蓝图示例块）。

- [ ] **Step 4: Commit**

```bash
git add knowledge/templates/draft-template.md
git commit -m "feat(template): add §0.6 blueprint + @reasoning annotation spec to draft"
```

---

## Task 4: deliver-template.md 加剥离规则

**Files:**
- Modify: `knowledge/templates/deliver-template.md:26-34`（"去掉" 列表）

**背景**：deliver 裁剪规则的"去掉"列表在第 26-34 行。需加两条：删 §0.6、删所有 @reasoning 块。这是主保险（L0 全文扫描是兜底）。

- [ ] **Step 1: 在"去掉"列表加两条**

在 `knowledge/templates/deliver-template.md` 第 26 行 `去掉：` 之后的列表内（`- §6 待产研讨论（技术分析）` 那组），追加两条。找到第 34 行 `- ⚠️ 隐式关联提醒（draft 中的系统提醒，交付版不保留）`，在其后插入：

```
- §0.6 功能点蓝图（draft 前置分析，交付版不保留）
- 所有 `<!-- @reasoning ... -->` 决策注释块（draft 专用推导链，交付版彻底剥离；L0 全文技术术语扫描是兜底保险）
```

- [ ] **Step 2: 验证锚点存在**

Run: `grep -n "@reasoning\|§0.6 功能点蓝图" knowledge/templates/deliver-template.md`
Expected: 两条剥离规则都出现在裁剪的"去掉"列表中。

- [ ] **Step 3: Commit**

```bash
git add knowledge/templates/deliver-template.md
git commit -m "feat(template): strip §0.6 blueprint + @reasoning blocks in deliver"
```

---

## Task 5: prd-writer.md 加蓝图先行 + @reasoning 产出指令

**Files:**
- Modify: `agents/prd-writer.md:29`（"## Writing Protocol" 之后、"### Rule 1" 之前，插入 Rule 0 蓝图先行 + @reasoning 产出指令）

**背景**：Writer 的 Writing Protocol 从第 29 行起，Rule 1 是第一条。蓝图先行是"写正文前的动作"，逻辑上应在所有 Rule 之前——设为 Rule 0。@reasoning 产出规则紧随其后。

- [ ] **Step 1: 插入 Rule 0（蓝图先行）+ @reasoning 产出指令**

在 `agents/prd-writer.md` 第 29 行 `## Writing Protocol` 之后、第 31 行 `### Rule 1: Knowledge-First Resolution` 之前，插入：

````markdown
### Rule 0: 蓝图先行 + 决策注释（写正文前必做）

**Step A — 先产出 §0.6 功能点蓝图，再展开 §1-§10 正文。**

蓝图只有骨架无正文：一张表（# / 功能点 / 需求类型 / 主拆分轴 / in核心入参 / out核心出参）+ 每个拆分决策的 @reasoning 块。目的：把结构性错误（漏功能点/拆错轴/判错类型）在"只写了一张表"时暴露，避免 §3 全文写完才返工。蓝图确认后再展开正文。

**Step B — 正文决策点同步产出 @reasoning 注释（5 字段结构块）。**

写正文时，在每个**决策点**紧贴上方产出：

```
<!-- @reasoning
decision: {做了什么决策，一句话}
why: {为什么，回溯到 KB事实/宪法/BRD举例}
alt-rejected: {排除了什么看似合理的选项 + 为什么排除}
trade-off: {本次选择牺牲/保留了什么，便于 Reviewer 对抗验证}
confidence: 高/中/低（+依据）
-->
```

**只注决策点，不逐条注**（判据：这条推导删掉，读者/训练能否自己还原？能→不注，不能→注）：

| 注 | 不注 |
|---|---|
| 为什么判这个需求类型 / 为什么这么拆 / 为什么选这个骨架 | 纯转录字段（why 即 [from:core]） |
| 为什么排除某个"看似该做"的点 | 显然的业务规则、KB 直接命中无推导的内容 |
| **为什么没追问**（KB 已答/宪法已定） | |
| 非唯一解方案为什么这么选（M-IMPACT 推导） | |

"为什么没做 X"这类反向决策训练价值最高，重点注。规范详见 `knowledge/templates/draft-template.md` 的「@reasoning 决策注释规范」。

> @reasoning 是 draft 专用中间产物，主要提升生成质量（写 why 倒逼推理走完整）。deliver 版全部剥离，不影响全文业务语言约束（Rule 6）——注释块被 hook 豁免、被 deliver 裁剪。

````

- [ ] **Step 2: 验证锚点存在 + 不破坏后续 Rule 编号**

Run:
```bash
grep -n "### Rule 0: 蓝图先行" agents/prd-writer.md
grep -n "### Rule 1: Knowledge-First" agents/prd-writer.md
grep -n "先产出 §0.6 功能点蓝图" agents/prd-writer.md
```
Expected: Rule 0 在 Rule 1 之前，蓝图指令存在。Rule 1-6 编号不变（Rule 0 是新增，不重排）。

- [ ] **Step 3: Commit**

```bash
git add agents/prd-writer.md
git commit -m "feat(writer): blueprint-first + @reasoning decision annotations"
```

---

## Task 6: 端到端验证（人工确认，非自动）

**Files:** 无（验证任务）

- [ ] **Step 1: 全 hook 测试套件绿**

Run: `for t in hooks/__tests__/test-*.sh; do echo "== $t =="; bash "$t"; done`
Expected: 所有 PASS，无 FAIL。

- [ ] **Step 2: 模板/agent 锚点齐全**

Run:
```bash
grep -l "§0.6 功能点蓝图" knowledge/templates/draft-template.md
grep -l "@reasoning" knowledge/templates/deliver-template.md
grep -l "Rule 0: 蓝图先行" agents/prd-writer.md
```
Expected: 三个文件都命中。

- [ ] **Step 3: 真实 draft 双 hook 回归**

Run:
```bash
CLAUDE_FILE_PATH="docs/prd/PRD-2026-014/draft/v1.md" bash hooks/validate-prd-write.sh < docs/prd/PRD-2026-014/draft/v1.md; echo "write rc=$?"
PRD_L0_TARGET="docs/prd/PRD-2026-014/draft/v1.md" bash hooks/validate-prd-l0.sh; echo "l0 rc=$?"
```
Expected: 两个 `rc=0`（改动对无 @reasoning 的存量 draft 零影响）。

- [ ] **Step 4: 冒烟——构造带 @reasoning 的 draft 过 write hook**

Run:
```bash
printf '## 3. 功能需求\n### 3.1 test\n<!-- @reasoning\nalt-rejected: 透传—排除因 queryVirtualCard 不下放\n-->\n- 业务规则：按金额推档\n' | CLAUDE_FILE_PATH="docs/prd/PRD-TEST/draft/v1.md" bash hooks/validate-prd-write.sh; echo "rc=$?"
```
Expected: `rc=0`（@reasoning 内类名被 strip，不 BLOCK）。这是本次改造的核心验收点。

---

## Self-Review 结果

**Spec 覆盖**：spec §3.1 只注决策点→Task 3/5 判据表；§3.2 @reasoning 5 字段→Task 3/5 结构块；§3.3 §0.6 蓝图→Task 3 骨架+Task 5 Rule 0；§4 改动清单 5 文件→Task 1-5 一一对应；§4.1 hook strip→Task 1/2；§4.2 deliver 双保险→Task 2（deliver 不 strip 兜底）+Task 4（裁剪主保险）；§5 决策记录→已落地为实现选择；§6 验证 4 项→Task 6 四个 step。无遗漏。

**占位符扫描**：无 TBD/TODO；所有 hook 代码、awk、测试断言、grep 命令均为完整可执行内容。

**类型一致性**：awk skip 变量在 write hook 用 `skip`（无冲突）、在 l0 hook 用独立 `rskip`（避开现有 `skip`）；`PRD_L0_TARGET`/`CLAUDE_FILE_PATH` 环境变量名与现有脚本一致；`@reasoning`/`alt-rejected`/§0.6 命名全文统一。

**git 兜底**：realprd 根非 git 仓库，每个 commit step 附"报错则跳过"说明。
