---
name: prd-output-format
enabled: true
event: file
pattern: docs/prd/.*/(draft/v[0-9]+|output)\.md
---

Draft/output PRD 文件必须包含 9 个标准章节（背景与动机 / 用户故事 / 功能需求 / 验收标准 / 非功能需求 / 🔧 待产研讨论 / 待确认事项 / 溯源记录 / 知识库变更提议）。缺失任何章节视为不完整，补齐后再写入。交付版 `deliver/final.md` 使用单独的 deliver-output-format 规则。

> 适配层薄规则 · 完整标准见 `common/knowledge/standards/prd-output-format.md`
