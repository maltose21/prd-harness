# jingbean_erp 职责边界（京豆ERP预算管控）

> 单应用真实系统事实层。来源：docs/training/arch-analysis/07-jingbean_erp.md（§1/§3/§7/§10）+ 源码核实。
> 本应用为"代码真相"，保留代码级标识符（类名/服务名/JSF alias）供内部验证，PRD 输出中不出现。

## 一句话定位

京豆预算池（豆池）的全生命周期管控中枢：负责活动豆池的创建、额度追加、池间调拨、预算审批、调用方注册与接口级授权、余额缓存管控、阈值报警，是京豆预算额度从申请、审批到对外授权消费的"账本+闸门"。同时承载商业化场景的京豆使用规则（UseRule）与积分类型（PointInfo）配置管理。[arch-analysis §1]

## Source of Truth

| 维度 | SoT 归属 | 来源 |
|------|---------|------|
| 京豆预算池额度账本（豆池余额/累计额度/有效期/分类/报警配置） | jingbean_erp | arch-analysis §8 `BusinessAccounts` |
| 调用方注册（callerErp→callerId） | jingbean_erp | arch-analysis §3 `CallerManage` |
| 调用方接口级授权（authorizeKey + 权限位） | jingbean_erp | arch-analysis §8 `CallerBusiness` |
| 京豆使用规则（UseRule，商业化配置） | jingbean_erp | arch-analysis §8 `UseRuleDetail` |
| 积分类型（PointInfo，商业化配置） | jingbean_erp | arch-analysis §8 `PointInfo` |

> 边界澄清：jingbean_erp 持有的是**豆池（预算额度池）**账本，是"额度池"概念，**不是用户个人京豆余额**。京豆 SOA 真正的用户账本/交易在 **jifen-soa（逻辑 SoT）/ marketingbeans（物理台账）**。豆池余额管控的是"这个活动还能发多少豆"的预算闸门。[arch-analysis §8 注]

## 做什么（职责清单）

- **豆池创建**：为活动创建预算池，含初始额度/业务分类(一二级部门)/有效期/过期规则/营销属性/报警配置，落库后写余额缓存并发余额比对 MQ。[BR-BGT-001/002/003/014]
- **豆池额度追加**：对已有豆池增加额度，DB 累加余额与累计额度、同步重置报警状态，缓存同步累加。[BR-BGT-008/009]
- **豆池间调拨**：从源池扣减、目标池追加，UUID 防重表保证幂等，事务内完成并写双向明细，缓存同步。[BR-BGT-004/005/006/007]
- **预算审批流转**：申请/通过/驳回/修改通过四态；通过/修改通过后事务化同步豆池（追加或新建）。[BR-BGT-010/011/012]
- **调用方注册**：callerErp 注册获取 callerId，ERP 唯一性检查（已注册返回原 id）。[BR-AUTH-001]
- **调用方业务授权**：绑定 callerId+businessId 颁发加密 authorizeKey，组合唯一性校验。[BR-AUTH-002/003]
- **接口级权限管控与校验**：22 种接口权限位（发豆/扣豆/强扣/回滚/冻结/退单/逆向/过期查询/明细等）精确到方法级；按调用方+业务+站点查授权、方法名映射权限位校验放行。[BR-AUTH-004/005/006]
- **余额缓存管控**：豆池余额缓存的增加/扣减/查询；扣减为负自动回补；缓存 miss 降级查 DB 回填。[BR-CACHE-001/002/003/004]
- **豆池阈值报警**：定时轮询余额低于阈值的活动池，按类型发邮件/短信，置报警状态防重复；另有按豆池主动反查进行中活动向相关人发提醒。[BR-ALARM-001/002/003/004]
- **使用规则管理（商业化）**：按品类/品牌/店铺/公司维度配置京豆使用规则，CRUD 全程记变更日志。[BR-CML-001/002/003]
- **积分类型管理（商业化）**：积分类型创建/修改/查询，名称唯一，含状态与标志位。[BR-CML-004/005/006]
- **费用分摊**：豆池费用按一级/二级部门或组织维度设置分摊比例。[arch-analysis §3]

## 不做什么（边界）

- 不持有用户个人京豆余额/交易流水（在 jifen-soa / marketingbeans，本仓只管豆池预算额度）。
- 不做实际发豆/扣豆/过期落账（豆池只做"额度闸门"与缓存增减；实际用户账务由消费链路在 jifen-soa/marketingbeans 完成）。
- 不做京豆定价、营销活动规则定义、前端展示、支付结算、用户等级计算（全局边界）。
- HRM 部门信息查询（SOAP）当前已整体注释停用，非现行业务能力。[arch-analysis §7 中间件]

## 在组织中的位置

- **上游（谁调我）**：营销活动平台 / 京豆运营平台（豆池创建/追加/调拨/授权/查询全套，经 JingbeanService `general:0.0.1`）；京豆消费链路（余额缓存 incr/decr/get，经 PoolBalanceCacheService `bean_pool`）；商业化 bmall（使用规则与积分类型管理，经 UseRuleService/PointInfoRpcFacade `commercialization-bmall-local`）；京豆 core（豆池阈值主动报警，经 ActivityAlarmService）；消费方/SDK（豆池授权查询与方法级权限校验，经 BeanPoolQueryJsfService）。[arch-analysis §7 上游]
- **下游（我调谁）**：京豆 SOA 核心（交易资源操作，TransactionResourceJsf）；jpos-rpc（历史数据查询，HistoryDataSearchFacade）；咚咚（推送消息给活动关注人，GrantService）。[arch-analysis §7 下游]
- **中间件**：JimDB（豆池余额缓存 + 授权信息缓存）；MQ Producer（poolCompareTopic 余额比对）；CW-Worker/Quartz（阈值报警/明细清理定时任务）。[arch-analysis §7 中间件]

## 关联知识

- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与状态机 → data-model.md
- 历史风险 → common-risks.md
- 业务规则（权威）→ business-rules.md
- 产品认知 → product-cognition.md
- 跨应用关系 → ../_overview.md
