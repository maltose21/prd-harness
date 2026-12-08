---
name: deliver-output-format
enabled: true
event: file
pattern: docs/prd/.*/deliver/final\.md
---

交付版 PRD 是面向评审/交付的裁剪产物，必须使用 6 个章节（背景与动机 / 用户故事 / 功能需求 / 验收标准 / 非功能需求 / 待确认事项），禁止保留 draft 的分析过程、三方路由、溯源记录、知识库变更提议、`[from:xxx]` / `[ref:xxx]` / `[来源:xxx]` 来源标注、`[已确认:...]` / `[高置信]` 等置信度标记、`[代码验证 ...]` / `[三角验证:...]` 验证标记和 `⚠️ [需确认]` / `⚠️ [需验证]` / `[需研发确认]` 路由标记。

> 适配层薄规则 · 完整模板见 `common/templates/deliver-prd.md`
