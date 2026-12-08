---
schema_version: 1
id: SEP-RULE-040
type: business-rule
title: jd-sep · business-rules · 代码同步202…
domain: sep
tags:
- business-rules
- 代码同步2026-11-jd-sep
- sep
- jd-sep:business-rules#代码同步2026-11-jd-sep
summary: '[代码同步2026-11-jd-sep] - [jd-sep-R024] ShopHandlerUtilService.checkActivityLimitResetCycle ：活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd
  HH:mm:ss且周期类…'
confidence: tentative
source_refs:
- applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: jd-sep:business-rules#代码同步2026-11-jd-sep
  legacy_type: section
  legacy_path: applications/jd-sep/system_facts/business-rules.md
  legacy_line: 41
  legacy_end_line: 59
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: jd-sep
  rule_type: section
  trigger: 代码同步2026-11-jd-sep
  conclusion: '[代码同步2026-11-jd-sep] - [jd-sep-R024] ShopHandlerUtilService.checkActivityLimitResetCycle ：活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd
    HH:mm:ss且周期类…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# jd-sep · business-rules · 代码同步202…

## 定义
[代码同步2026-11-jd-sep] - [jd-sep-R024] ShopHandlerUtilService.checkActivityLimitResetCycle ：活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类…

## 结构
#### [代码同步2026-11-jd-sep]

- [jd-sep-R024] `ShopHandlerUtilService.checkActivityLimitResetCycle`：活动/活动商品支持每人每月、每人每年限购，仅plus生活服务包业务组可配置，重置周期串格式固定为00-mm-dd HH:mm:ss且周期类型必须与限购类型一致（月限配按月周期、年限配按年周期），非月/年限购不允许配重置周期(last_verified:2026-11-02)。
- [jd-sep-R025] `ActivityServiceImpl.getActivityLimitKey`：月/年限购的兑换次数按重置周期起始时刻生成周期缓存key，小月/2月末自动按当月最后一天对齐；绑定主活动限购的子活动共享父活动的限购配置（含限购类型与重置周期，从ext透传），PRD写子活动限购必须以父活动口径为准(last_verified:2026-11-02)。
- [jd-sep-R026] `LimitCacheRollBackHandler.activityLimitRollback`：取消兑换回滚限购缓存时，每人每天限购仅在兑换当日回滚，而每月/每年限购不受当日判断限制，跨月/跨年仍会回滚到对应周期key，取消回滚类PRD需按限购类型分别写回滚口径(last_verified:2026-11-02)。
- [jd-sep-R027] `ActivityWareInventoryJobBatchAddHandler.doProcess`：活动商品定时追加库存任务支持批量创建，一套规则（多商品x日期范围x每日时刻x每商品每日追加量）展开成多条任务；上限为单批100个商品、日期范围最长30个自然日、每日最多2个时刻且不可重复、起始日期不早于当天；创建前整批校验活动存在且状态正常、活动商品存在且归属正确、补充时间窗完整落在活动可兑时间内，任一不满足整批拒绝；已过点任务剔除并单条记失败，落库按分片执行、失败粒度为片，存在按uuid的重复提交拦截；本次增量：补充：重复提交检查移到活动、商品、补充时间窗等业务校验之后，避免非法参数消耗防重标识，修正后重提不再被误判为重复。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobBatchAddHandler.java:87#ActivityWareInventoryJobBatchAddHandler.doProcess,last_verified:2026-12-08)。
- [jd-sep-R028] `ActivityWareInventoryJobBatchCancelHandler.doProcess`：定时追加库存任务支持按任务id批量撤销，仅未执行（Processing）的任务可撤、已执行（Success/Fail）保留不可撤，撤销为软删；批量撤销撤0条时不再报错而是返回撤销/跳过计数，PRD需写明返回计数口径而非报错(last_verified:2026-11-02)。
- [jd-sep-R029] `ActivityWareInventoryJobResultPageHandler.doProcess`：追加库存任务有独立执行结果分页查询接口（区别于只查未来待执行任务的任务列表接口），按商品、活动、活动商品、补充时间范围过滤，已撤销任务（yn=0）不在结果页显示，补充时间格式精确到秒；本次增量：补充执行结果页可按 Processing/Success/Fail 状态过滤，空值查全部，其他值显式报参数错误；SQL 总数与列表使用同一状态条件。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:0fc07665df029cd8dbaffa8e94ed09423e79f54d;代码证据:jd-sep:jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareInventoryJobResultPageHandler.java:99#ActivityWareInventoryJobResultPageHandler.checkStatus；jd-sep:jd-sep-dao/src/main/resources/mappers/ActivitySupplementRecordMapper.xml:323#ActivitySupplementRecordMapper.resultPage,last_verified:2026-12-08)。
- [jd-sep-R030] `ActivityWareQueryWareForBatchHandler.doProcess`：批量选品查询活动商品单次最多100个活动商品id、一次返回全部命中结果（无分页），只返回活动状态正常的商品，活动不存在/非正常/入参未命中的id记入skipped列表返回，同时返回每项当前可追加数量（可用库存减预占库存，不足记0）(last_verified:2026-11-02)。
- [jd-sep-R031] `ActivityWareInventoryServiceImpl.doBusiness`：定时追加库存执行支持回扫窗口（配置回看分钟数0-60，0只扫当前分钟，大于0连同最近N分钟未处理任务一起捞取），执行前校验活动商品可兑换：活动id/活动商品id为空、活动不存在或已终止结束、活动商品不存在或不可兑换时任务直接置失败并跳过，不再空加库存；父子店共享父库存的活动商品（库存实时读父店）不允许定时追加(last_verified:2026-11-02)。
- [jd-sep-R032] `ExchangeController.submitExchangeOrder`：兑换提交时设备信息在原有eid基础上新增IP字段一并透传给soa，设备风控/埋点类需求涉及设备信息需同时覆盖eid与IP两个字段(last_verified:2026-11-02)。
- [jd-sep-R033] `OutSepServiceImpl.submitExchangeOrder`：兑换资格校验新增企业购用户类型，非企业购用户兑换时返回"只有企业购用户才可参与兑换"专用错误文案（与PLUS会员校验并列的独立校验项），人群资格类PRD需列全PLUS会员/人群包/企业购三类校验(last_verified:2026-11-02)。
- [jd-sep-R034] `SepConfig.isEnableUserCenter`：用户中心功能（兑换下单/取消订单时向用户中心发MQ记录用户行为）由DUCC开关统一控制，默认开启，下单、取消、回滚多处统一读同一开关，用户行为记录类需求需写明开关关闭时行为数据不记录的降级口径(last_verified:2026-11-02)。
- [jd-sep-R035] `ScoreChangeStaController.manualOperationScore`：手动发分支持指定积分有效期（有效天数1-365），过期时间为当天加有效天数；仅配置白名单内的业务类型（店铺）展示并支持该功能，白名单内未填天数时默认按180天兜底，批量发分同样按白名单默认有效期计算过期时间(last_verified:2026-11-02)。
- [jd-sep-R036] `UIComponentConfigHandler.doProcess`：shop端页面UI组件可见性由后端接口统一下发，按月/年限购组件仅plus业务组可见、手动发分指定有效期组件仅白名单业务类型可见，前端改造类PRD需先确认组件可见性开关口径而非写死展示(last_verified:2026-11-02)。
- [jd-sep-R037] `JinBeanCostDetailParser.parseJingBeanCostDetailAndSumJingBeanAmount`：京豆成本分摊明细按业务组差异化校验：京豆通业务组分摊数组为平台+事业部两方，B+业务组为平台+事业部+供应商三方且校验基准金额不得低于兑换价、分摊总额须与优惠金额一致，成本分摊PRD必须先写清业务组再定分摊方结构(last_verified:2026-11-02)。
- [jd-sep-R038] `ShopHandlerUtilService.copyBusinessProperties`：业务信息查询结果透出"促销是否允许被价格风控删除"标记，白名单业务组（默认含京豆通）的促销不允许风控删除仅积分商城可删，非白名单允许风控删除，促销管控类PRD需引用该白名单口径(last_verified:2026-11-02)。
- [jd-sep-R039] `BaseController.checkAuth`：shop端敏感操作（如删除活动商品）需通过用户业务权限校验，区分内部用户（Permission表）、商羚saas外部用户、小理erp用户三种鉴权路径，且支持DUCC降级开关临时关闭校验，权限类需求PRD需写明三类用户与降级口径(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/jd-sep/system_facts/business-rules.md#代码同步2026-11-jd-sep` |
