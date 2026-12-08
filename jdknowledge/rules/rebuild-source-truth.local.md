---
name: rebuild-source-truth
enabled: true
event: file
pattern: .*
---

重建期事实来源规则：

- `legacy/` 只保留历史，不作为新库业务事实来源。
- `applications/<仓>/system_facts/` 只能由 P2 从 `~/jd-repos/<仓>` 源码重提。
- `product-prd-framework/03_domain_packs/<域>/` 的业务规则正文必须等 P3 基于 P2 事实、训练 PRD 和 PM 确认填充。
- `asset`、`asset-shop` 源码未到，涉及处必须标 `BLOCKED`。
