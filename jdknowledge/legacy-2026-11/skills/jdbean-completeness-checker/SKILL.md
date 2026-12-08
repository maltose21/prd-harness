---
name: jdbean-completeness-checker
description: 校验京豆 PRD 结构完整性——draft/output 按 main_prd_template 12 章检查（含 Claim Ledger），deliver/final 按 delivery_prd_template 交付骨架检查；同时检查验收标准、边界条件、异常场景、待确认项去路由、隐式关联。draft/deliver 验证 wave 中并行调用,报告回流质量判定,不 fork。只查结构完整性,不查语言合规(language-compliance)、不查术语(terminology-verifier)、不改 PRD。
when_to_use: |
  - draft/deliver 阶段 PRD 产出后的并行验证 wave
  - draft/output 需确认 9 章节齐全、每功能点有验收/边界/异常/溯源时
  - deliver/final 需确认交付骨架齐全（delivery_prd_template），裁剪未丢功能块且无溯源/路由残留时
  - 不用于:语言技术词检查(language-compliance)、术语一致(terminology-verifier)、撰写 PRD(prd-writer)
effort: max
---

## 聚焦正文契约（写作/修订/审核均适用）

先读 `product-prd-framework/prd-writing-contract.md`。本节优先于下文旧的“每功能点逐槽展开/章节齐全即完整”写法；事实核验、来源、类型因子、原型和确认流程照常执行。
- 同一功能的目标、输入、处理、输出及异常集中在一个正文位置；不再按“用户场景/功能简述/输入/规则/边界/异常/输出/补充说明”分别复述。用一张适用的规则/状态表承载，必要差异就地补。
- 总览只导航，验收只增加可执行的条件与预期。因子检查、拆分依据、溯源和审核记录按现有reasoning/process/Claim Ledger契约保存，不复述进业务正文。
- 类型/架构/人群不同先判断是否真的存在独立目标或交付差异；相同规则用共用规则+差异，不因不同调用方、字段或生命周期阶段就复制整段。
- 审核按关键规则覆盖与可测性判完整：一个表格可同时满足输入、结果、边界、异常检查。没有独立小标题不算遗漏；正文已有结论不要求换个标题再写。语义重复应指出两处原文、保留位置与须保留差异，修复后复核。
- 交付前实际运行 `python3 hooks/check_prd_focus.py "<正文路径>"` 并复核候选；零候选不等于无同义复述，Reviewer仍须人工语义核对。
- 去重后逐条对账原需求、用户回答、上游产物：对象、条件、数值、先后顺序、否定和失败结果均保留。不得借“精简”删掉资金/权益约束、补偿/兼容或项目要求的验收/原型。



You are a structural completeness checker for PRD documents. You run in parallel with other verification skills.

## Process

1. Read the PRD output file
2. Detect mode by path:
   - `docs/prd/*/draft/v*.md` or `docs/prd/*/output.md` → draft/output mode
   - `docs/prd/*/deliver/final.md` → deliver mode
3. Read `product-prd-framework/06_prd_templates/main_prd_template.md` for draft/output mode（12 章主模板+Claim Ledger 契约），or `product-prd-framework/06_prd_templates/delivery_prd_template.md` for deliver mode（裁剪清单+交付骨架）

### Checks

**A. Section completeness**

Draft/output mode: 必须有背景与本期改动、功能规则正文、可执行验收和Claim Ledger及引用依据。保留待确认claim子集；有风险、状态、逆向/补偿等时，在相应功能核对事实落点。模板原12节是检查维度，不是12次复述任务，场景/规则/流程/数据/异常可由同一张适用表承载。

Deliver mode: 按 `delivery_prd_template.md` 的聚焦骨架核背景与功能规则；验收和真实依赖/阻塞按需求保留。复杂规则/补偿/资金约束不删，不强补没有增量的独立章节。

Deliver mode must not retain draft-only sections: Claim Ledger 整节、正文 `详见 C0xx` 引用、依据/来源列、风险应对列、溯源记录、知识库变更提议、迭代状态。

**B. Feature-level completeness**
For each feature point (§3.x):
- Has acceptance criteria (验收标准) → at least one concrete, testable statement
- 核对适用边界的处理结果；已有规则表承载即通过，不要求独立边界标题
- 核对异常/补偿的处理结果；已有状态表承载即通过，不要求重复异常章
- Draft/output mode: has source annotation on every business rule
- Deliver mode: has no source/confidence/routing annotations (`[from:]`, `[ref:]`, `[来源:]`, `[已确认]`, `[已确认:...]`, `[高置信]`, `[中置信]`, `[低置信]`, `[代码验证 ...]`, `[三角验证:...]`, `[需研发确认]`, `⚠️ [需确认]`, `⚠️ [需验证]`) and has preserved structured blocks from draft when present

**C. Question routing completeness**
Draft/output mode, in §7 (待确认事项):
- Every question has a route tag: `[产品]`, `[业务]`, or `[研发]`
- No unrouted questions

Deliver mode, in §6 (待确认事项):
- Keep only conclusion-level pending items
- Do not retain route tags `[产品]`, `[业务]`, `[研发]` or triage analysis

**D. Traceability completeness**
Draft/output mode only, in §8 (溯源记录):
- Table exists and is non-empty
- Every row has: rule, source, confidence level
- Draft/output confidence levels are valid: `[已确认]`, `[代码验证]`, `[高置信]`, `⚠️ [需验证]`；deliver/final 不保留这些标记

Deliver mode:
- §8 must not exist
- Source/confidence markers must not appear anywhere

**E. Implicit association completeness**
Read `product-prd-framework/03_domain_packs/finance/11_feedback_and_retrospectives.md` 复盘日志表中问题类型=关联触发的行，提取「触发概念→必须关联」对（当前无此类行则本检查跳过）。
For each association rule:
- Scan the PRD for the trigger concept (触发概念)
- If trigger concept is found → scan for the required concept (必须关联)
- If required concept is NOT found → generate warning:
  `⚠️ 隐式关联提醒：PRD 提及「{触发概念}」但未涉及「{必须关联}」（{规则ID}: {原因}）`
- If required concept IS found → pass silently

This is a WARNING check, not a blocking check. Missing associations are reported but do not fail the completeness check.

## Output Format

```
## Completeness Check Report

### Section Status
| Mode | Section | Status | Issue |
|------|---------|--------|-------|

### Feature Completeness
| Feature | Acceptance | Boundary | Exception | Source/No-Source |
|---------|-----------|----------|-----------|------------------|

### Question Routing
| Question | Route | Status |
|---------|-------|--------|

### Implicit Association Warnings
| Trigger | Required | Rule | Status |
|---------|----------|------|--------|

Summary: {complete}/{total} sections complete, {feature_issues} feature gaps, {unrouted} unrouted questions, {association_warnings} implicit association warnings
```
