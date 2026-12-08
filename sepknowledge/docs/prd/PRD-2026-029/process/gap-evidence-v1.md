# PRD-2026-029｜现状证据与验证边界

取证日期：2026-10-27。此文件用于审计，不属于产品 PRD 正文。

## 取证口径

- 唯一源码目录：`/Users/cuizhaoming1/jd-repos/jd-sep`、`/Users/cuizhaoming1/jd-repos/fin-point-mall`。
- 使用 `git show origin/release:<path>` 核验，不使用冻结的 `.repos` 副本。
- jd-sep 本地远端跟踪提交：`bb38ad7f2b44eb9f8aaee0aafcda1bb61a6c768b`，提交日期 2026-10-12。
- fin-point-mall 本地远端跟踪提交：`d0e737787f8c1833053946e21ae08db188eb62f2`，提交日期 2026-10-14。
- 本轮未执行 fetch；以上不证明与 10 月 27 日远端同步，更不证明线上已部署。
- `_meta/kb-status.md` 标注模块、架构、代码摘要和前端知识 TTL 到期；仅作为搜索线索，以本轮 release 取证支撑现状主张。
- codegraph 已实际查询两仓 `checkActivityWareExchangeRestriction` / `checkExchangeRestriction`，用于定位。fin-point-mall 索引返回 112—151 行，而 release 方法位于 136—175 行，说明索引行号存在漂移；证据以 release 为准。

## GE-1-01｜活动商品人群配置：复用

jd-sep：
- `jd-sep-domain/src/main/java/com/jd/sep/domain/dto/activityWare/ExchangeRestrictionDTO.java`，已读取完整字段：exchangeRestrictionType、crowdPackageIds、crowdPolicyType、nonExchangeTitle、nonExchangeDesc。没有独立身份角标字段。
- `jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeRestrictionTypeEnum.java:7-9`，完整枚举：CROWD_PACKAGE、BLACK_WHITE_LIST。注释明确本期仅人群包限制生效；不因此开放黑白名单功能。
- `jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeCrowdPolicyTypeEnum.java:6-8`，完整枚举：ENABLE（仅人群包可兑换）、DISABLE（人群包用户不可兑换）。
- `jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/dto/ActivityWareDto.java:285-294`：exchangeRestriction 独立启用状态，extInfo 承载限制配置。

业务结论：限制按活动商品配置；限制开关与包是否为空不是同一概念。已存在正反两个方向，不允许统一按“命中展示”处理。

## GE-1-02｜保存约束：复用

`jd-sep-domain/src/main/java/com/jd/sep/domain/util/ActivityWareExtInfoCheckUtil.java:14-54`：
- 启用时，类型、包 ID、方向、不可兑标题和描述均非空。
- 类型、方向须属于现有枚举。
- 包 ID 英文逗号分隔，超过 10 个拒绝；源码注释上限仍含 TODO，但实现确实按 10 校验。
- 不可兑标题最多 20 字符；描述最多 40 字符。

`jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/utilService/ShopHandlerUtilService.java:2546-2551`：自营营销活动不允许开启该限制配置。`jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ActivityTypeEnum.java:16-55、103-105` 已查完整枚举：单店、父子店、门店、POP积分加价购、自营积分加价购、自营营销、0元单、指定价格订单。isMarketActivity 仅匹配 SELF_MARKET_ACTIVITY(6)，不能扩大为所有“促销活动”或把自营积分加价购(5)也判为禁止。汪贝实际活动类型尚未取得，评审须核对；不借本需求放开现有限制。

业务结论：附件的“前台最多 5 个人群包”不能改写为中台保存上限，更不能改变交易权限集合。

## GE-1-03｜老、新兑换资格校验：复用，不新造交易能力

老仓：
`jd-sep-paas-core/jd-sep-core-service/src/main/java/com/jd/sep/paas/core/exchange/service/impl/ExchangeWareStandardServiceImpl.java:521-555`。

新仓：
`fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/checkhandler/submit/impl/UserCheckHandler.java:136-175`。

两条链都核验：
- 活动商品限制标记关闭，或全局检查开关关闭，会跳过该检查。
- 限制启用但配置缺失，返回处理异常，而非正常不限人群。
- 群查询返回 null，拒绝兑换。
- ENABLE 且未命中：拒绝；DISABLE 且命中：拒绝。
- 拒绝提示取 nonExchangeTitle / nonExchangeDesc。

业务结论：前台展示开关不可连带关闭交易检查开关。列表通过、直接链接、资格变化仍由实际兑换检查兜底。源码仅证明已有校验逻辑，开关线上取值待联调核对。

## GE-1-04｜多包关系：任一命中

老仓：`jd-sep-service/src/main/java/com/jd/sep/service/third/impl/PinGroupCheckServiceImpl.java:31-64`。

新仓：`fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/third/impl/PinGroupCheckGateWayImpl.java:42-75`。

两者调用 checkPinInGroups，遍历每包 Boolean，任意 true 即返回 true；无 true 返回 false。整体请求失败、结果空或异常时返回 null。

注意：当前循环跳过 null / 非 Boolean 项，因此“部分包结果缺失”不能直接推断为完整的未命中。前台方案要求：任一明确 true 足以定为命中；没有 true 时，必须所有包明确 false 才能定为未命中；否则无法判断。此为保守产品补充，不冒称现有网关已完善支持该三态。

## GE-1-05｜公开批量查询：名称相近，但不是人群限制查询

- `jd-sep-api/src/main/java/com/jd/sep/api/SepService.java:120-136`：queryExchangeLimit / batchQueryExchangeLimit。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/SepServiceImpl.java:247-251`：公开批量入口转到 NewBatchQueryExchangeLimitHandler。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/NewBatchQueryExchangeLimitHandler.java` 已完整读取 254 行。
  - 42 行：MAX_QUERY_SIZE=50，为商品查询条数，非人群包条数。
  - 81—100 行：按活动商品 ID 构建映射并批量读取。
  - 144—216 行：返回商品/活动已兑换次数、最大次数等。
  - 220—234 行：入参任何一项无效，整次抛异常；不能冒称已有逐项容错。
- `jd-sep-api/src/main/java/com/jd/sep/api/result/QueryExchangeLimitResult.java` 已完整读取 140 行。全部业务字段：活动 ID、活动商品 ID、当前/最大兑换次数、数量、可兑换布尔值、活动当前/最大次数、活动可兑换布尔值、商品业务 ID。可兑布尔值由次数计算，不代表人群资格。无包 ID、方向、不可兑标题描述或身份角标。

业务结论：存在批量限购查询，不能认定本需求已经有完整“人群限制下发”能力。下发需要补契约，优先承接商超现有商品查询；不无证据新建整套批量兑换服务。

## GE-1-06｜商品列表：区分消费侧与商家侧

- `jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java:15-325`：读取全部业务字段声明；包含活动/商品标识、价格积分、库存、商品备注、会员等级等；未声明人群限制开关、包、方向、失败标题描述或独立身份角标。wareExtMap 是商品个性化扩展，不能凭名字假定其中已经映射人群限制。
- `jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/result/activityWare/ActivityWareQueryListResult.java:15-22`：总条数 + ActivityWareDto 列表。
- 商家侧 ActivityWareDto 在 GE-1-01 中已有人群限制开关及通用扩展。因此不能全局宣称“所有列表都不含人群配置”。
- `jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/param/activityWare/ActivityWareQueryListParam.java:23-43`：按活动查询，默认每页 10；这不是附件商超 CMS 的每页默认 15，不能混用。
- `jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareServiceImpl.java:291-338`：getByActivityIdWithCache 是单活动商品缓存查询/回源；317 行告警虽含“批量查询兑换限制”字样，不等于此方法本身是公开批量人群查询。

业务结论：确认存在下发 gap，但商超实际上使用哪个入口、商户到活动/店铺的筛选方式、响应更新时效仍须联调确认。会议“一次查缓存再分页”不能证明前台可全量拉取。

## GE-1-07｜入口与词义：来源图片

- 附件 `images/商户编码.png` 明确 116901 是商户编码，商户名“汪贝线上店铺”，经营结构单店；不是已核实的 shopId。
- `images/CMS配置.png` 明确来源“积分中台店铺”、素材 ID 116901；每页条数不配置默认 15。素材 ID 在此配置承担商户编码，不是人群包 ID。
- `images/积分中台配置.png` 显示人群限制开关、两种方向、包 ID 和失败提示；没有身份角标配置。

业务结论：商品匹配以商户/活动/活动商品身份为准，不仅按 SKU；店铺能力白名单清单及与 116901 的对应关系由业务与研发核对。

## GE-1-08｜能力图与范围

capability-graph.yaml:892-912 的 user-permission 合并后台权限、用户中心、用户记录、人群圈选等多个子域；不能据此直接认定本需求的活动商品人群包限制就是该节点的已接通能力。该节点没有本需求实际下发契约与身份角标字段。

本期只涉及活动商品配置与信息下发、原交易资格检查复用；不改价格、积分扣减、支付、库存扣减/归还或履约。主动检查伊藤分支：`jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareUpdateHandler.java:101-105` 按入参业务类型读取伊藤活动；527-531 行对 GIFT 的父库存模式有专门拒绝；544-546 行继续走统一人群配置校验。因此新增字段虽不修改库存规则，但须验证共享更新链不覆盖原配置或改变伊藤路径。完整外部库存与动态配置影响面未完成，不宣称“已确认不影响伊藤”。

## 独立审核状态

此前商品查询与 Writer 子任务未取得完整完成报告，不能记作审核通过。本文现状由主流程取证；独立 Reviewer 后续结果单独存档。不以源码核验替代产研评审。
