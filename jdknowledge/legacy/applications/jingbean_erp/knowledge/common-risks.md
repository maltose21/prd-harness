# jingbean_erp 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：docs/training/arch-analysis/07-jingbean_erp.md（§5 注/§6 降级/§10 归属）+ 源码核实。
> 仅记录代码可证伪的风险/边界；需 PM 补充背景处标注。

## 已知风险点（代码层可证）

- **接口权限码映射存在历史遗留偏差**：`ConstantUtil` 内同名权限常量与 `InterfaceAuthorityEn` 口径不一致——FREEZE/CANCEL_FREEZE 同为 "25"、FREEZE_USE="19"、CANCEL_FREEZE_USE="20"，而 `InterfaceAuthorityEn` 中 freeze=17/cancelFreeze=18。冻结类接口的权限位校验可能因取值来源不同而错配。`ConstantUtil.java:80-88` vs `InterfaceAuthorityEn.java:14-122`。⚠️ [需研发确认现行校验实际取哪一处常量]

- **双发布版逻辑等价但需同步维护**：对外发布逻辑存在 `JingbeanServiceJsfImpl`（931 行，bean `jingbeanServiceJsf`，即 `general:0.0.1` JSF Provider 实际发布版）与 `JingbeanServiceImpl`（923 行，类上 `@Controller`，走 web/action 路径）两份逻辑等价的版本，任一业务规则变更需两处同步修改，存在漏改风险。[arch-analysis §9]

- **缓存写降级不阻断创建**：豆池创建时写余额缓存失败仅 businessAlarm 告警、不阻断（DB 已成功，set 失败重试一次）。极端场景下会出现"DB 有豆池、缓存暂缺"的短暂不一致，依赖后续 miss 降级回填（BR-CACHE-003）兜底。`JingbeanServiceImpl.java:204-208,231-237`。

- **余额一致性依赖比对 MQ 异步核对**：创建/追加/调拨后的余额一致性靠异步 poolCompareTopic 比对（最多重试 5 次，BR-BGT-014），非强一致；若 MQ 5 次重试仍失败，比对环节缺失需依赖其他监控。`JingbeanServiceImpl.java:826-851`。

## 边界 / 易混淆点

- **豆池余额 ≠ 用户京豆余额**：本仓 BusinessAccounts.Balance 是活动"预算额度池"（还能发多少豆的闸门），不是用户个人账户余额。用户账本在 jifen-soa（逻辑 SoT）/ marketingbeans（物理台账）。涉及"余额/发放/过期"需求时勿混淆两个层级。[arch-analysis §8 注]

- **普通豆池 vs 营销豆池**：豆池层有 is_marketing 区分（营销豆池含 marketing_effective_days、relation_bean_pool_id 关联普通池），与用户侧普通豆/营销豆双体系对应但不同层。涉及营销属性需确认豆池类型。[arch-analysis §5]

- **商业化配置归属面（UseRule/PointInfo）**：业务语义属商业化/mall，代码上同库共用基础设施。当前归 budget 域内商业化配置子模块，是商业化域独立建仓时的优先迁出候选。涉及这两块需求时注意归属分流。[arch-analysis §10]

- **HRM 部门信息查询已停用**：`spring-config-rpc.xml` 已整体注释，HRM SOAP 部门查询能力当前降级/停用，不可作为现行依赖。[arch-analysis §7]

## 历史决策背景（待 PM/研发补充）

- 默认值回填（site=301/pointType=0/tenant=1024）背景为"全渠道融合"，但 defaultSwitch 开关的开启策略与各接口必填口径的演进背景待补充。⚠️ [需PM/研发补充]
- 调拨金额上限 2000000000 的设定依据待补充。⚠️ [需PM确认]

## 影响面（修改提示）

- 修改豆池创建/追加/调拨逻辑：需同步 `JingbeanServiceImpl` 与 `JingbeanServiceJsfImpl` 双发布版 + 余额缓存同步动作（BR-CACHE-004）+ 比对 MQ（BR-BGT-014）。
- 修改接口权限位定义：需同步核对 `InterfaceAuthorityEn` 与 `ConstantUtil` 两处常量，并评估对所有授权方（CallerBusiness.AuthorityInterface 存量数据）的兼容性。

## 历史坑与已排除方案

- [待PM补充]
