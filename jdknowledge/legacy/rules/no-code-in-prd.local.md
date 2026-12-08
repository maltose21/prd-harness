---
name: no-code-in-prd
enabled: true
event: file
pattern: docs/prd/.*/(draft/v[0-9]+|deliver/final|output)\.md
---

PRD 是产品交付物，全文必须使用业务语言。禁止出现 Java 类名/方法名、接口协议细节、HTTP 状态码、数据库表名、代码实现映射。允许业务语言级的系统调用与入参出参业务含义描述。发现违反时，将技术术语替换为业务语言后再写入。

> 适配层薄规则 · 完整标准 + 京豆专属违禁示例见 `common/knowledge/standards/no-code-in-prd.md`（权威违禁标识符清单在 `applications/<repo>/knowledge/` 代码真相层）
