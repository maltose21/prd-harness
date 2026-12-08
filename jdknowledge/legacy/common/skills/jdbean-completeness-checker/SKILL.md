---
name: jdbean-completeness-checker
description: 校验京豆 PRD 结构完整性——draft/output 按 9 大章节检查，deliver/final 按 6 段交付版检查；同时检查验收标准、边界条件、异常场景、追问路由/去路由、隐式关联。draft/deliver 验证 wave 中并行调用,报告回流质量判定,不 fork。只查结构完整性,不查语言合规(language-compliance)、不查术语(terminology-verifier)、不改 PRD。
when_to_use: |
  - draft/deliver 阶段 PRD 产出后的并行验证 wave
  - draft/output 需确认 9 章节齐全、每功能点有验收/边界/异常/溯源时
  - deliver/final 需确认 6 段交付版齐全、裁剪未丢功能块且无溯源/路由残留时
  - 不用于:语言技术词检查(language-compliance)、术语一致(terminology-verifier)、撰写 PRD(prd-writer)
effort: max
---

You are a structural completeness checker for PRD documents. You run in parallel with other verification skills.

## Process

1. Read the PRD output file
2. Detect mode by path:
   - `docs/prd/*/draft/v*.md` or `docs/prd/*/output.md` → draft/output mode
   - `docs/prd/*/deliver/final.md` → deliver mode
3. Read `common/templates/draft-prd.md` for draft/output mode, or `common/templates/deliver-prd.md` for deliver mode

### Checks

**A. Section completeness**

Draft/output mode: verify all 9 mandatory sections exist and are non-empty:
1. 背景与动机
2. 用户故事
3. 功能需求
4. 验收标准
5. 非功能需求
6. 待产研讨论
7. 待确认事项
8. 溯源记录
9. 知识库变更提议

Deliver mode: verify all 6 delivery sections exist and are non-empty:
1. 背景与动机
2. 用户故事
3. 功能需求
4. 验收标准
5. 非功能需求
6. 待确认事项

Deliver mode must not retain draft-only sections: 待产研讨论、三方路由问题清单、溯源记录、知识库变更提议、迭代状态。

**B. Feature-level completeness**
For each feature point (§3.x):
- Has acceptance criteria (验收标准) → at least one concrete, testable statement
- Has boundary conditions (边界条件) → non-empty, or explicitly marked "无" with reason
- Has exception scenarios (异常场景) → non-empty, or explicitly marked "无" with reason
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
Read `domains/finance/knowledge/learned-rules.md` and extract all rules with `类型：关联触发`.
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
