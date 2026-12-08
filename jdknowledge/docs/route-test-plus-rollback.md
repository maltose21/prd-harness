# P4 路由验证：plus 积分回滚流水改造

更新时间：2026-08-29

## 1. 验收结论

新能力地图可以把“plus 积分回滚流水改造”路由出京豆侧影响模块、主辅关系和可证调用链；但 plus 资产侧源头仍不能闭环，因为 `asset`、`asset-shop` 源码未到，必须标记 `BLOCKED`。

结论拆开看：

- 能推出：回滚、消费、余额写、任务补偿会命中 `jifen-soa`、`jingbean-core`、`marketingbeans`、`newsoa.jpos`、`jingbean.dataBack.worker`，并可继续带出 `jingbean-binlake` 的缓存/同步影响。
- 条件命中：如果“积分”指积分商城 SaaS 积分，不是普通京豆或营销豆，还会命中 `point-shop-sep-score`；当前需求写的是 plus 资产侧，未拿到 `asset` 源码前不把它定为主链。
- 推不出：plus 侧“每执行一个任务操作一次余额”发生在哪个资产模块、任务如何聚合成一条流水、是否由资产后台配置或展示，现有资料不足。
- 病根判断：新库已解决“京豆侧判断不出涉及哪些模块”的问题；“plus 资产侧主责模块和入口”仍受源码缺口阻塞，不能编造。

## 2. 测试需求提纯

| 项 | 内容 | 来源 |
|---|---|---|
| 需求名 | plus 积分回滚流水改造 | 用户本轮指定 |
| 现状 | 每执行一个任务就操作一次余额 | 用户本轮指定 |
| 目标 | 一条流水下所有任务执行完后，再统一写流水 | 用户本轮指定 |
| 需求类型 | 消费写类 + 状态流转类 + 异步任务/流水聚合 | `product-prd-framework/03_domain_packs/finance/03_requirement_taxonomy.md`；`product-prd-framework/03_domain_packs/jobs/03_requirement_taxonomy.md` |
| 主域 | finance；涉及任务调度时联动 jobs | `product-prd-framework/03_domain_packs/finance/README.md`；`product-prd-framework/03_domain_packs/jobs/README.md` |
| 阻塞边界 | `asset`、`asset-shop` 源码未到，plus 回滚流水资产侧不落规则正文 | `docs/PROGRESS.md`；`applications/asset/system_facts/README.md`；`applications/asset-shop/system_facts/README.md` |

## 3. 命中能力

| 路由触发词 | 命中能力 | 角色 | 结论 | 来源 |
|---|---|---|---|---|
| plus / 资产侧 | plus 回滚流水资产侧能力 | 主责候选但阻塞 | `asset`、`asset-shop` 缺源码，只能标 `BLOCKED`；不能确认任务入口、聚合键、流水写入点。 | `capability-map/capability-index.yaml`；`docs/PROGRESS.md` |
| 回滚 / 冲正 | 京豆基础账户与通用发扣退查服务 | 京豆侧主能力 | 可承接普通京豆回滚能力；逆向必须带原交易、用户和回滚原因。 | `applications/jifen-soa/system_facts/responsibilities.md`；`applications/jifen-soa/system_facts/business-rules.md` |
| 回滚 / 过期 / 异步 | 营销豆消费回滚与过期处理 | 京豆侧辅助能力 | 若 plus 积分使用营销豆，需纳入营销豆异步回滚、过期处理、余额更新和缓存清理。 | `applications/marketingbeans/system_facts/responsibilities.md`；`applications/marketingbeans/system_facts/business-rules.md` |
| 余额 / 流水 | 京豆核心账本余额与抵扣计算 | 账本底座 | 余额查询和账本响应是京豆侧底座；统一写流水会影响余额/账本口径。 | `applications/jingbean-core/system_facts/responsibilities.md`；`applications/jingbean-core/system_facts/capabilities.md` |
| 任务 / 发扣退 | JPOS SOA 发扣退与过期查询任务 | 老任务入口候选 | 若现状任务走老 JPOS 任务链路，需纳入发扣退、回滚、过期查询与消息任务表。 | `applications/newsoa.jpos/system_facts/responsibilities.md`；`applications/newsoa.jpos/system_facts/capabilities.md` |
| 任务 / 补偿 / 重跑 | 京豆数据回刷与失败任务补偿 | 任务补偿辅助 | 改成“所有任务执行完再统一写流水”后，必须检查任务锁定、失败、重跑、成功状态和补偿范围。 | `applications/jingbean.dataBack.worker/system_facts/responsibilities.md`；`applications/jingbean.dataBack.worker/system_facts/business-rules.md` |
| 流水同步 / 缓存 | 京豆变更消费与缓存/回滚同步 | 同步辅助 | 写流水或回滚后可能影响缓存、变更消费和展示同步，不应承诺强实时。 | `applications/jingbean-binlake/system_facts/capabilities.md`；`applications/jingbean-binlake/system_facts/common-risks.md` |
| 积分商城积分 | 积分发放/消费/回滚与风控 SaaS | 条件命中 | 仅当 plus 积分实际落积分商城 SaaS 积分时纳入；当前资料不能替代 asset 源码判断。 | `applications/point-shop-sep-score/system_facts/responsibilities.md`；`applications/point-shop-sep-score/system_facts/business-rules.md` |

## 4. 模块集合与主辅关系

| 分层 | 模块 | 判断 |
|---|---|---|
| 主责但阻塞 | `asset`、`asset-shop` | plus 回滚流水资产侧源头；源码未到，不能确认需求真正落点。 |
| 京豆侧主能力 | `jifen-soa` | 普通京豆发扣退查门面，回滚必须基于原交易。 |
| 账本底座 | `jingbean-core` | 京豆余额、账本响应和最终余额口径。 |
| 营销豆辅助 | `marketingbeans` | 仅当 plus 积分消费使用营销豆链路时纳入，处理异步回滚、过期和缓存。 |
| 任务辅助 | `newsoa.jpos`、`jingbean.dataBack.worker` | 承接老任务发扣退、失败任务查询、解锁、重置和重跑。 |
| 同步辅助 | `jingbean-binlake` | 京豆变更后的缓存和同步影响。 |
| 条件辅助 | `point-shop-sep-score` | 仅当需求事实指向积分商城 SaaS 积分操作时纳入。 |

## 5. 可证调用链

| 链路 | 可证路径 | 可信度 | 用于本需求的判断 |
|---|---|---|---|
| 普通京豆回滚余额链 | `newsoa.jpos` → `jifen-soa` → `jingbean-core` | 已有源码事实 | 若 plus 任务走老 JPOS 或通用京豆门面，统一写流水需覆盖回滚入口、余额底座和账本结果。 |
| 营销豆回滚余额链 | `newsoa.jpos` → `jifen-soa` → `marketingbeans` → `jingbean-core` | 已有源码事实 | 若 plus 积分消费属于营销豆，统一写流水必须覆盖异步回滚、过期处理、余额更新和缓存清理。 |
| 任务补偿链 | `jingbean.dataBack.worker` → 任务表/MQ/交易明细库 | 已有源码事实 | “所有任务执行完”要求任务批次、锁定、失败、重试、成功终态可追踪。 |
| 变更同步链 | `jingbean-binlake` → 缓存/账户数据 | 已有源码事实 | 统一写流水后，展示或缓存不能承诺实时一致，需写同步延迟和补偿。 |
| 积分商城积分链 | `jd-sep` → `point-shop-sep-score` | 条件成立才用 | 只有当 plus 积分实际由积分商城积分 SaaS 承接时才纳入；当前需求未给出该证据。 |
| plus 资产源头链 | `asset-shop` → `asset` → 京豆侧能力 | BLOCKED | 源码未到，只能记录可能接缝；不能确认调用方向、任务模型或流水聚合方式。 |

## 6. 本需求进入 PRD 前必须保留的规则

- 回滚不能只写用户和金额，必须写原交易、原任务批次、可回滚范围、回滚原因和幂等语义。
- “所有任务执行完再统一写流水”必须定义任务终态：全部成功、部分失败、重复任务、重跑成功、重跑失败。
- 余额和流水写入不能承诺同步可见；涉及缓存或统计展示时要写刷新时效、失败补偿和对账口径。
- 如果资产侧源码未补齐，PRD 只能写“京豆侧需配合的能力影响”，不能定资产侧字段、页面、任务表或入口。
- 如果后续确认走积分商城 SaaS 积分，而非普通京豆/营销豆，需要补充 `point-shop-sep-score` 的积分消费回滚、收入回滚、计划名回滚和风控规则。

## 7. 缺口清单

| 缺口 | 状态 | 影响 | 需要补什么 |
|---|---|---|---|
| `asset` 源码 | BLOCKED | 不能确认 plus 资产侧任务执行、余额操作和流水聚合逻辑。 | `applications/asset/system_facts/` 下补职责、能力、规则、数据和事件事实。 |
| `asset-shop` 源码 | BLOCKED | 不能确认后台入口、配置、查询、权限和操作记录。 | `applications/asset-shop/system_facts/` 下补职责、能力、规则、数据和事件事实。 |
| plus 积分类型 | 未由源码确认 | 决定走普通京豆、营销豆还是积分商城 SaaS 积分。 | 从资产侧源码或需求方材料确认积分类型和原交易来源。 |
| 统一流水聚合键 | 未由源码确认 | 决定是一条业务流水、一条用户流水、一条任务批次流水还是一条原单流水。 | 从资产侧源码或需求方材料确认“一条流水”的业务口径。 |

## 8. 验收判断

这次验证能产出“涉及哪些模块 + 主辅 + 调用链”：

- 京豆侧模块集合：`jifen-soa`、`jingbean-core`、`marketingbeans`、`newsoa.jpos`、`jingbean.dataBack.worker`、`jingbean-binlake`。
- 条件模块集合：`point-shop-sep-score`，仅当确认是积分商城 SaaS 积分时进入。
- 阻塞模块集合：`asset`、`asset-shop`。
- 可进入后续 PRD 的范围：京豆侧影响分析、任务状态与补偿规则、余额/流水一致性约束。
- 不可直接进入后续 PRD 的范围：资产侧任务入口、资产侧流水聚合字段、资产后台页面或配置。

因此，本轮病根“判断不出需求涉及哪些模块”在已有源码范围内已缓解；但完整闭环仍需要 `asset`、`asset-shop` 源码补齐。
