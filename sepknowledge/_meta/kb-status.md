# 知识库状态

> 本文件记录各知识源的当前状态。Session 开始时扫描此文件。
> 五层架构：**common**（跨域通用方法/标准/产物格式）、**domains/finance**（积分商城域规则/审查，代码唯一来源）、**applications/{exchange,ware-stock,point-pay}**（单模块业务事实）、**node-contracts**（节点契约）、**pipeline-templates**（流程编排）。PRD 生成以 domains/finance + applications 的代码来源知识为准，不一致时抛出确认。

## domains/finance 层（代码来源 + 域规则）

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 系统全景 | 1 份 | 2026-06-26 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需 /sync-core 或 /ground-check) |
| 业务宪法(Constitution) | 4 条 | 2026-06-09 | 不过期 | ✅ 代码验证 |
| 术语表 | ~39 条 | 2026-06-26 | 不过期 | ✅ 代码提取 |
| 业务规则库 | 22 条(R001-R083) | 2026-06-09 | 不过期 | ✅ 代码验证 |
| 跨模块联动规则 | XM-1..9 | 2026-06-23 | 不过期 | ✅ 代码验证 |
| 错误码 | 300+ 条 | 2026-11-03 补 10 新码 | 30天 or commit变更 | ✅ 2026-11-03 sync-core 增量同步（P-0003/P-1063/P-3177/3178/P-7017/P-8025/P-2000210/211/6052/6053）|
| 架构协作层 | overview/capability-map/cross-calls/migration-status + _aggregate(3) | 2026-07-13 | 30天 | ⚠️ TTL到期(2026-08-18扫描，需 /sync-core 或 /ground-check) |
| 前端渲染档案(frontend-context) | 44 文件(index/design-tokens + man-fe/shop-brand/jdreact-client；含新建 saga-transaction) | 2026-12-08 3 仓源码增量 | 30天 | ⚠️ 本轮 15 项源码事实已写入；受影响旧截图标历史/待重截，未生成新渲染图；未改档案不刷新 |
| 能力贯通线(capability-graph) | capability-graph.yaml(34能力) + validate脚本 | 2026-11-03 stock-append-task 补批量4接口 | 30天 | ✅ 2026-11-03 sync-core 更新（validate 0 hard error）|
| 代码知识索引(23后端仓) | index + 23 后端仓 code-context（另保留看板前端历史档） | 2026-12-08 7 后端仓增量同步 | 30天 or commit变更 | ⚠️ 45 项代码事实已写入；新建 jingbean_erp 档；8 项 PM 冲突待裁决；point-shop 等无变化仓基线不刷新 |
| 思维框架(10) | requirement-type-spines/analysis-spines/thinking-factors/factor-index/checklist/grading/writer-step(域7) + 通用3 | 2026-07-13 | 不过期 | ✅ realprd对标 |
| **L0 卡片索引(_index/cards.json)** | 1139 卡（common 147 + exchange 72 + finance 812 + point-pay 45 + ware-stock 63） | 2026-12-08 生成 | 派生物·随知识文件重建 | ✅ build-card-index.sh 可重建（--check 漂移检测；tests/test-card-index-consistency.sh 守卫；知识文件编辑后需重跑 build） |
| 产品定位 | 1 份 | 2026-06-12 | 不过期 | ⚠️ AI推断待PM确认 |
| 已学习规则 | 4 条 | 2026-06-12 | 180天未引用 | ⚠️ 代码提取待PM确认(weak) |

## applications 层（单模块业务事实）

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 兑换模块(exchange) | 3 文件 | 2026-12-08 三文件代码增量 | 30天 | ⚠️ 已同步 Saga 运维/恢复、风控、查询与履约约束；PM-01/02 待裁决，不代表 DUCC/线上调度已生效 |
| 商品库存模块(ware-stock) | 3 文件 | 2026-12-08 三文件代码增量 | 30天 | ✅ 已同步失败重试/状态筛选/防重时机/商品查询保护/ES 一致性；jd-sep `0fc07665df02` |
| 积分支付模块(point-pay) | 3 文件（本轮改 business-rules/common-risks） | 2026-12-08 代码增量 | 30天 | ⚠️ 回滚 `_BACK` 追溯已订正；交易号 93/100 冲突 PM-03 待裁决；responsibilities 本轮无变化不刷新 |

## common 层（跨域通用方法/标准/产物格式）

| 知识源 | 条目数 | 最后更新 | 保鲜期 | 状态 |
|--------|--------|---------|--------|------|
| 过程指导(业务语言) | 1 份 | 2026-06-12 | 不过期 | ⚠️ 待PM确认 |
| PRD 质量标准 / 过程规则 | 2 份 | 2026-06-12 | 不过期 | ✅ |

## 待导入

| 知识源 | 状态 |
|--------|------|
| 客服 QA | ⬜ 空（待导入 → applications/{module}/knowledge/） |
| 历史 PRD | ⬜ 空（待导入 → domains/finance/knowledge/prd-archive） |
| 会议纪要 | ⬜ 空（待导入 → domains/finance/knowledge/meetings） |
| 产品决策记录 | ⬜ 空（待沉淀 → domains/finance/knowledge/decisions） |

### 文件清单

| 层 | 文件 | 路径 | 状态 |
|----|------|------|------|
| domains/finance | 系统全景 | domains/finance/knowledge/system-overview.md | ⚠️ TTL到期 |
| domains/finance | 业务宪法 | domains/finance/knowledge/constitution.md | ✅ |
| domains/finance | 术语表 | domains/finance/knowledge/glossary.md | ✅ |
| domains/finance | 业务规则库 | domains/finance/knowledge/business-rules.md | ✅ |
| domains/finance | 跨模块联动规则 | domains/finance/knowledge/cross-module-rules.md | ✅ |
| domains/finance | 错误码 | domains/finance/knowledge/error-codes.md | ⚠️ TTL到期 |
| domains/finance | 产品定位 | domains/finance/knowledge/product-scope.md | ⚠️ 待PM确认 |
| domains/finance | 已学习规则 | domains/finance/knowledge/learned-rules.md | ⚠️ weak |
| domains/finance | 架构全景 | domains/finance/knowledge/architecture/overview.md | ⚠️ TTL到期 |
| domains/finance | 能力矩阵 | domains/finance/knowledge/architecture/capability-map.md | ⚠️ TTL到期 |
| domains/finance | 跨系统调用 | domains/finance/knowledge/architecture/cross-calls.md | ⚠️ TTL到期 |
| domains/finance | 迁移状态 | domains/finance/knowledge/architecture/migration-status.md | ⚠️ TTL到期 |
| domains/finance | 代码索引(总) | domains/finance/knowledge/architecture/code-context/index.md | ✅ 2026-12-08 更新 7 后端仓基线并登记新建 jingbean_erp |
| domains/finance | 代码索引(jd-sep) | domains/finance/knowledge/architecture/code-context/jd-sep.md | ✅ 2026-12-08 同步至 0fc07665df02 |
| domains/finance | 代码索引(fin-point-mall) | domains/finance/knowledge/architecture/code-context/fin-point-mall.md | ⚠️ 2026-12-08 同步至 7a757f6ecbfc；PM-01/02 待裁决 |
| domains/finance | 代码索引(point-shop-sep) | domains/finance/knowledge/architecture/code-context/point-shop-sep.md | ⚠️ TTL到期(2026-07-13订正) |
| domains/finance | 代码索引(point-shop-sep-score) | domains/finance/knowledge/architecture/code-context/point-shop-sep-score.md | ⚠️ TTL到期(2026-07-13订正) |
| domains/finance | 代码索引(京豆生态其余后端仓；含新建 jingbean_erp) | domains/finance/knowledge/architecture/code-context/*.md | ⚠️ 本轮仅刷新 jifen-soa/jingbean_erp/marketingbeans/newadmin/newsoa，其他无变化仓不空刷 |
| domains/finance | 横切聚合层 | domains/finance/knowledge/architecture/_aggregate/ (README/call-chains/config-and-rules) | ⚠️ TTL到期(2026-07-13新增) |
| domains/finance | 前端渲染档案 | domains/finance/knowledge/architecture/frontend-context/ (44文件；含新建 man-fe/saga-transaction.md) | ⚠️ 2026-12-08 源码增量已同步；旧截图历史/待重截 |
| domains/finance | 能力贯通线 | domains/finance/knowledge/architecture/capability-graph.yaml (+ scripts/validate-capability-graph.py) | ⚠️ TTL到期(2026-07-16) |
| domains/finance | 需求失效模式库(证伪) | domains/finance/knowledge/requirement-analysis-spines.md | ✅ 2026-07-13新增 |
| domains/finance | 需求判定案例库 | domains/finance/knowledge/requirement-judgment-cases.md | ✅ 需求处理链入口 |
| applications | 兑换模块 | applications/exchange/knowledge/ (responsibilities/business-rules/common-risks) | ⚠️ 2026-12-08 已更新；PM-01/02 待裁决 |
| applications | 商品库存模块 | applications/ware-stock/knowledge/ (responsibilities/business-rules/common-risks) | ✅ 2026-12-08 三文件已更新 |
| applications | 积分支付模块 | applications/point-pay/knowledge/ (responsibilities/business-rules/common-risks) | ⚠️ 2026-12-08 已更新两文件；PM-03 待裁决 |
| common | 过程指导(业务语言) | common/knowledge/business-language-guide.md | ⚠️ 待PM确认 |
