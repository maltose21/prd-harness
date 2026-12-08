---
name: source-annotation
enabled: true
event: file
pattern: docs/prd/.*/(draft/v[0-9]+|output)\.md
---

Draft/output PRD 中每个业务规则、边界条件、异常场景必须有溯源标注 `[from:xxx]`；无明确来源的内容必须标记为 `⚠️ [需确认:产品]`。禁止无标注的业务规则，禁止编造来源。交付版 `deliver/final.md` 必须去掉 `[from:]`、`[ref:]`、`[来源:]`、置信度、代码验证/三角验证和 `⚠️ [需确认]` / `⚠️ [需验证]` / `[需研发确认]` 标记。

> 适配层薄规则 · 完整标准（合法标注类型清单）见 `common/knowledge/standards/source-annotation.md`
