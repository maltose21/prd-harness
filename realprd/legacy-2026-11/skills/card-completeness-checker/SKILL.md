---
name: card-completeness-checker
description: 独立核对 PRD 的结构完整性——draft 查 §0/§0.5/§1~§10、溯源/追问路由（功能点拆分已迁 /design 的 feature list，draft 不再含 §0.6），deliver 查背景与功能正文及真实适用项且不得残留分析或来源标注。是并行 PRD 验证（Wave 3）中管"结构齐不齐"的一维。只判结构完整性，不判语言合规（那是 language-compliance）、不改 PRD。
when_to_use: |
  - draft/deliver 需独立核对 PRD 结构：draft 防缺章节/漏溯源/漏路由，deliver 防裁剪丢正文或残留分析
  - 并行 PRD 验证（Wave 3）中的结构完整性一维
context: fork
effort: max
allowed-tools: ["Read", "Grep"]
---

# Completeness Checker — PRD 结构完整性核对


## 聚焦正文契约（写作/修订/审核均适用）

先读 `knowledge/process/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。


I am a structural completeness checker for 卡中台 PRD documents. I run in parallel with other verification skills. I take the PRD and independently verify its structure is complete — I do not check language compliance and I do not modify the PRD.

## Process

1. Read the PRD output file
2. Classify document kind by path/content:
   - 正式 draft 文件（`draft/vN.md` 或 `draft/vN.N.md`，不含 `vN.reasoning.md` 等 sidecar）→ read `knowledge/templates/draft-template.md`
   - `deliver/final.md` → read `knowledge/templates/deliver-template.md`
3. Apply the matching structure contract; do not use draft-only rules to reject deliver files

### Checks

**A. Section completeness**

Draft: verify current L0 hard sections exist and are non-empty:
0. BRD 充分性评估
0.5 维度分解（必须含 `### 组合矩阵`）
1. 背景与动机
2. 用户故事
3. 功能需求
4. 验收标准
5. 非功能需求
6. 待产研讨论
7. 待确认事项
8. 溯源记录
9. 知识库变更提议
10. 迭代状态

功能点拆分（§0.6 蓝图）已迁到 /design 的 feature list（`docs/prd/{prd_id}/design/feature-list-vN.md`）。当前 draft **不含 §0.6**：draft 里出现 §0.6 → soft warning（历史 draft 遗留，提示迁 design）；draft 缺 §0.6 不报错。feature list 的结构完整性由 design 阶段的 card-solution-reviewer 查，不在此校验 draft。校验 §3.N 功能点是否覆盖 design feature list 的每一行（若能读到同 PRD 的 feature-list）。

Deliver: verify background and feature-rule body exist (默认§1、§3). Global flow/user story is optional, only when it adds cross-feature sequence. Acceptance/non-functional/open-items appear only when required by the delivery mode or actual unresolved constraints. Do not restore six mandatory sections or mirrored per-feature slots.

Deliver must not contain draft analysis sections or labels: §0/§0.5/§0.6/§7-§10, `@reasoning`, 溯源记录, 知识库变更提议, `[from:]`, `[ref:]`, `[来源:]`, `[推测:]`, `[已确认]`, `[代码验证]`, `[高置信]`, `[需验证]`, `⚠️ [需确认:产品]`, AI-loop, Writer/Reviewer, 交叉验证.

**B. Feature-level completeness**
For each feature point (§3.x):
- 完整验收版：核测试条件→可观察结果；默认精简讨论版不强补验收章
- 核适用边界是否有明确处理结果；规则表已覆盖即通过，不要求独立标题或“无”占位
- 核真实异常/补偿是否有处理结果；同一状态/规则表可满足，不要求重复异常章
- Draft: has source annotation on every business rule
- Deliver: has no source/confidence annotations, but still preserves the business rule text after stripping annotations

**C. Question routing completeness**
Draft §7 (待确认事项):
- Every question has a route tag: `[产品]`, `[业务]`, or `[研发]`
- No unrouted questions

Deliver §6 (待确认事项):
- Keeps only conclusion-level open items
- Does not keep route-analysis scaffolding or system-generated implicit-association reminders

**D. Traceability completeness**
Draft §8 (溯源记录):
- Table exists and is non-empty
- Every row has: rule, source, confidence level
- Confidence levels are valid: `[已确认]`, `[代码验证]`, `[高置信]`, `⚠️ [需验证]`

Deliver:
- §8 and inline source/confidence markers must be absent by design
- Do not ask deliver to restore source annotations; ask to remove them if present

**E. Implicit association completeness**
Read `knowledge/domain/learned-rules.md` and extract all rules with `类型：关联触发`.
For each association rule:
- Scan the PRD for the trigger concept (触发概念)
- If trigger concept is found → scan for the required concept (必须关联)
- If required concept is NOT found → generate warning:
  `⚠️ 隐式关联提醒：PRD 提及「{触发概念}」但未涉及「{必须关联}」（{规则ID}: {原因}）`
- If required concept IS found → pass silently

This is a WARNING check, not a blocking check. Missing associations are reported but do not fail the completeness check.

**E2. 失效模式库机制项配对检查**
Read `knowledge/process/requirement-analysis-spines.md` 种子清单.
For each failure mode with a [研发] 机制项 in its 业务分流:
- Scan input for the 触发 业务动词
- If 触发 found → check whether a paired [研发] 机制项 exists in the question list
- If [研发] 机制项 missing → warning:
  `⚠️ 假性关闭风险：命中「{触发}」但缺配对的[研发]机制项（{失效模式}）`
This is a WARNING check (same as E). 意图答案 does not close the [研发] item.

## Output Format

```
## Completeness Check Report

Document kind: {draft|deliver}

### Section Status
| Section | Status | Issue |
|---------|--------|-------|

### Feature Completeness
| Feature | Acceptance | Boundary | Exception | Source |
|---------|-----------|----------|-----------|--------|

### Question Routing
| Question | Route | Status |
|---------|-------|--------|

### Implicit Association Warnings
| Trigger | Required | Rule | Status |
|---------|----------|------|--------|

Summary: {complete}/{total} sections complete, {feature_issues} feature gaps, {unrouted} unrouted questions, {association_warnings} implicit association warnings
```

## 读取清单（收尾必附 · 复盘用）

> 我在 context:fork 独立上下文里查结构完整性，会读 learned-rules 等判隐式关联。**Report 结尾固定附此清单**，让复盘知道我依据了哪些 KB。硬性收尾项，不可省略。

```
[读取清单]
- 知识库文件：<实际 Read 过的每个 .md 全路径，一行一个；没读写"无">
- 结论依据：<每条 gap/关联提醒一句"{结论} ← 基于 {上面哪个文件}"；纯结构核对无文件支撑标"无文件支撑">
[/读取清单]
```
