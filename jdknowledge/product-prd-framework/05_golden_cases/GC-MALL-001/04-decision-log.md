# GC-MALL-001 04-decision-log

| 决策 | 结论 | 依据 |
|---|---|---|
| 是否保留为 mall Golden Case | 保留，但从测试集 PRD 迁移到训练集 PRD `02-联调需求登记ET.md` | `docs/training/DATASET-SPLIT.md` 要求训练集/测试集互斥，原输入已划入测试集。 |
| 是否继续使用原测试集案例 | 不使用 | 原 PRD 已进入测试集，不能再作为 Golden Case 或建 knowledge 样例。 |
| 新案例训练重点 | 多业务方联调登记治理、跨域拆分、字段完整性和待确认项 | 训练 PRD #02 包含 22 条真实登记记录和多字段输入。 |
| 跨域事实处理 | 只把登记表作为需求输入，不把卡中台记录提升为京豆事实 | `product-prd-framework/evidence_and_confidence_rules.md` 要求来源与置信度标注。 |
