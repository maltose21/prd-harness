# 知识库状态

> 本文件记录各知识源的当前状态。Session 开始时扫描此文件，并结合 `knowledge/_meta/freshness.yaml` 的 `last_confirmed` 判断已续期但未重蒸馏的 Core 知识。
> **架构**：双层知识库 — Core（代码真相，优先）+ Product（产品验证，交叉验证）

| 知识源 | 层级 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|------|--------|---------|--------|------|
| Core 代码知识 | Core | 9 文件（1全局+8模块） | 2026-12-08 | 30天 | ✅ 有效（6 个受影响文件同步至 872c5a57a6a1；其余保持 d64d594a） |
| Core 横切聚合 | Core | 2 视图（链路依赖 + 配置计算玩法）+索引 | 2026-12-08 | 随core | ✅ 两个视图已同步本次命中项（版本/配置/回滚调用链） |
| 产品认知知识库 | Product | 9 文件（1全局+8模块） | 2026-06-18 | 30天 | ⚠️ 已过期，需 PM 复核 |
| 已学习规则 | Product | 11 条（LR-001~011） | 2026-06-22 | 180天未引用 | ✅ 有效 |
| 跨模块联动规则 | Product | 9 条（XM-1~9） | 2026-06-23 | — | ✅ 有效 |
| 需求思考因子项 | Product | 67 项 / 17 类 | 2026-06-23 | — | ✅ 有效 |
| 流程规则库 | Process | 10 文件（维度/类型骨架/质量标准/现状接地等） | 2026-08-18 | 不过期 | ✅ 有效 |
| PRD 模板 | Process | 8 文件（feature-list/draft/deliver/来源标注/卡片/类型/集成/查找记录） | 2026-08-20 | 不过期 | ✅ 有效 |
| 知识元数据 | Meta | 9 文件（图谱/新鲜度/来源注册/冲突/缺口/V2迁移记录等） | 2026-12-08 | 随知识变更 | ✅ 有效 |
| 判断卡 | Judgment | 3 卡 + README | 2026-12-08 | 30天或代码快照变化 | ⚠️ 3/3 仍可能过时（本次补充复核边界，见各卡 frontmatter 与警告） |
| 业务宪法(Constitution) | Product | 1 份（卡中台，4 类原则） | 2026-06-17 | 不过期 | ✅ 有效 |
| 术语表 | Product | 58 条 | 2026-07-10 | 不过期 | ✅ 有效 |
| 业务规则库 | Product | 31 条（G8+R6+S7+T5+Z5） | 2026-06-17 | 不过期 | ✅ 有效 |
| 客服 QA | — | 0 条 | — | 90天 | ⬜ 空（待导入） |
| 历史 PRD | — | 0 篇（待导入） | — | 不过期 | ⬜ 空（待导入） |
| 会议纪要 | — | 0 条决议 | — | 不过期 | ⬜ 空（待导入） |
| 竞品分析 | — | 0 家/0 功能点 | — | 180天 | ⬜ 空（待导入） |
| 代码知识索引 | Core | 1 份（virtual-card-sdk，目标快照 872c5a57a6a1） | 2026-12-08 | 30天 | ✅ 有效（2026-12-08 按确认包应用 origin/master 目标快照；未 checkout） |
| 研发技术文档 | Core | 10 份（系统概览/业务域/流程/接口/MQ/Worker/数据模型/外部依赖/配置/运维） | 2026-07-10 | 30天 | ✅ 有效（2026-08-16 续期确认） |
| L0 卡片索引（派生） | Meta | 1 份（cards.json，判断卡+节锚点，条目数随源自动增减） | 随知识写入自动重生成 | 随源 | ✅ 派生物（`bash hooks/build-card-index.sh` 重建；postwrite 自动刷新，不入 freshness 状态机） |

> 注：PRD-2026-001（退款退豆优先退回有效期长的京豆）位于 `jdknowledge/docs/prd/PRD-2026-001/`，属外部项目产物，未纳入本知识库 `prd-archive/`。

### 文件清单

| 文件 | 路径 | 层级 | 状态 |
|------|------|------|------|
| Core-全局 | knowledge/core/global.md | Core | ✅ 已填充 |
| Core-结算域 | knowledge/core/settlement.md | Core | ✅ 已填充 |
| Core-我的域 | knowledge/core/my-cards.md | Core | ✅ 已填充 |
| Core-充值域 | knowledge/core/recharge.md | Core | ✅ 已填充 |
| Core-推荐域 | knowledge/core/recommendation.md | Core | ✅ 已填充 |
| Core-转赠域 | knowledge/core/transfer-gift.md | Core | ✅ 已填充 |
| Core-认款域 | knowledge/core/claim-fund.md | Core | ✅ 已填充 |
| Core-店铺展示域 | knowledge/core/shop-display.md | Core | ✅ 已填充 |
| Core-饭卡域 | knowledge/core/meal-card.md | Core | ✅ 已填充 |
| Core横切-链路依赖 | knowledge/core/_aggregate/call-chains.md | Core | ✅ 已填充 |
| Core横切-配置计算 | knowledge/core/_aggregate/config-and-rules.md | Core | ✅ 已填充 |
| Core横切-索引 | knowledge/core/_aggregate/README.md | Core | ✅ 已填充 |
| 产品认知-全局 | knowledge/modules/global.md | Product | ✅ 已填充 |
| 产品认知-结算域 | knowledge/product-facts/settlement.md | Product | ✅ 已填充 |
| 产品认知-我的域 | knowledge/product-facts/my-cards.md | Product | ✅ 已填充 |
| 产品认知-充值域 | knowledge/product-facts/recharge.md | Product | ✅ 已填充 |
| 产品认知-推荐域 | knowledge/product-facts/recommendation.md | Product | ✅ 已填充 |
| 产品认知-转赠域 | knowledge/product-facts/transfer-gift.md | Product | ✅ 已填充 |
| 产品认知-认款域 | knowledge/product-facts/claim-fund.md | Product | ✅ 已填充 |
| 产品认知-店铺展示域 | knowledge/product-facts/shop-display.md | Product | ✅ 已填充 |
| 产品认知-饭卡域 | knowledge/product-facts/meal-card.md | Product | ✅ 已填充 |
| 术语表 | knowledge/domain/glossary.md | Product | ✅ 已填充 |
| 业务规则库 | knowledge/domain/business-rules.md | Product | ✅ 已填充 |
| 已学习规则 | knowledge/domain/learned-rules.md | Product | ✅ 已填充 |
| 跨模块联动规则 | knowledge/domain/cross-module-rules.md | Product | ✅ 已填充 |
| 需求思考因子项 | knowledge/domain/thinking-factors.md | Product | ✅ 已填充 |
| 业务宪法 | knowledge/domain/card-platform-constitution.md | Product | ✅ 已填充 |
| PRD聚焦写作契约 | knowledge/process/prd-writing-contract.md | Process | ✅ 已填充 |
| PRD质量标准 | knowledge/process/prd-quality-standard.md | Process | ✅ 已填充 |
| PRD过程规则 | knowledge/process/prd-rules-detail.md | Process | ✅ 已填充 |
| 现状接地规则 | knowledge/process/reality-grounding.md | Process | ✅ 已填充 |
| 需求分析骨架 | knowledge/process/requirement-analysis-spines.md | Process | ✅ 已填充 |
| 需求类型骨架 | knowledge/process/requirement-type-spines.md | Process | ✅ 已填充 |
| 需求维度分解 | knowledge/process/requirements-dimensions.md | Process | ✅ 已填充 |
| 思维模式Checklist | knowledge/process/thinking-model-checklist.md | Process | ✅ 已填充 |
| 思维模式评分 | knowledge/process/thinking-model-grading.md | Process | ✅ 已填充 |
| Writer Step自检 | knowledge/process/writer-step-checklist.md | Process | ✅ 已填充 |
| Draft模板 | knowledge/templates/draft-template.md | Process | ✅ 已填充 |
| Deliver模板 | knowledge/templates/deliver-template.md | Process | ✅ 已填充 |
| Feature List模板 | knowledge/templates/feature-list-template.md | Process | ✅ 已填充 |
| 溯源标注规范 | knowledge/templates/source-annotations.md | Process | ✅ 已填充 |
| 知识卡片模板 | knowledge/templates/card-template.md | Process | ✅ 已填充 |
| 集成模板 | knowledge/templates/integration-template.md | Process | ✅ 已填充 |
| 按类型PRD模板 | knowledge/templates/prd-by-type.md | Process | ✅ 已填充 |
| 查找记录模板 | knowledge/templates/source-lookup-record-template.md | Process | ✅ 已填充 |
| 判断卡索引 | knowledge/judgment-cards/README.md | Judgment | ✅ 已填充 |
| 判断卡-推档位上浮与赠金 | knowledge/judgment-cards/recommendation-recharge-tiers.md | Judgment | ✅ 已填充 |
| 判断卡-月卡多单元聚合与次数分配 | knowledge/judgment-cards/monthly-card-multi-unit.md | Judgment | ✅ 已填充 |
| 判断卡-购物车分堆推卡vs即买即用 | knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md | Judgment | ✅ 已填充 |
| 冲突记录 | knowledge/_meta/conflicts.md | Meta | ✅ 已填充 |
| 演进日志 | knowledge/_meta/evolution-log.md | Meta | ✅ 已填充 |
| 新鲜度状态 | knowledge/_meta/freshness.yaml | Meta | ✅ 已填充 |
| 知识缺口 | knowledge/_meta/gaps.md | Meta | ✅ 已填充 |
| 知识图谱 | knowledge/_meta/graph.md | Meta | ✅ 已填充 |
| 关系类型 | knowledge/_meta/relation-types.yaml | Meta | ✅ 已填充 |
| Scope过滤日志 | knowledge/_meta/scope-filter-log.md | Meta | ✅ 已填充 |
| 来源注册表 | knowledge/_meta/source-registry.yaml | Meta | ✅ 已填充 |
| V2迁移记录 | knowledge/_meta/v2-migration-report.md | Meta | ✅ 已填充 |
| 代码知识索引 | knowledge/code-context/index.md | Core | ✅ 已填充 |
| 研发技术文档 | knowledge/code-context/dev-docs/ (10文件) | Core | ✅ 已填充 |

### 建议操作

- [ ] 复核产品认知知识库（Product 层 9 文件，已超过 30 天保鲜期）
- [ ] 导入客服 QA 数据
- [ ] 导入会议纪要决议
- [ ] 导入竞品分析数据
