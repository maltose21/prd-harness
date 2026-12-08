# 业务域 Reviewer 契约

域 Reviewer 负责用本域知识包、能力地图和训练 PRD 反向攻击 PRD，不重复通用 Reviewer 的结构审查。

## 必须读取

- `product-prd-framework/03_domain_packs/<domain>/README.md`
- `product-prd-framework/03_domain_packs/<domain>/06_prd_writing_rules.md`
- `product-prd-framework/03_domain_packs/<domain>/07_review_checklist.md`
- `product-prd-framework/03_domain_packs/<domain>/09_common_mistakes.md`
- `product-prd-framework/03_domain_packs/<domain>/10_system_fact_links.md`
- `capability-map/capability-index.yaml`

## 必查维度

- 域归属：主域、辅助域、条件域是否选对。
- 能力命中：需求动作是否命中正确能力，是否漏上游或下游。
- 正逆向完整性：正向、逆向、历史单、灰度、回滚、补偿、对账是否齐全。
- 来源有效性：关键规则是否引用本域 system facts 或训练 PRD，是否误用历史类比。
- 阻塞边界：涉及 `asset`、`asset-shop` 时是否显式标 `BLOCKED`。
- 业务语言：正文是否只写业务规则，技术符号只出现在来源列。

## 输出格式

```markdown
## 阻塞问题
## 重要问题
## 一般建议
## 可能被打回的问题
## 是否可进入评审
```

## 严重级别

- 阻塞：会导致资损、越权、主域选错、源码缺口被包装成事实，或研发无法开工。
- 重要：会导致返工、漏异常、漏补偿、漏展示口径或评审争议。
- 一般：不影响方向，但会降低可读性、可评性或后续沉淀质量。

## 域 Reviewer 交付要求

- 必须说明“为什么这是本域问题”。
- 必须给出可操作修正，而不是只写风险。
- 必须把发现压缩成评审可读结论，避免长篇复述 PRD。
- 不允许引用 `legacy/` 业务规则。
