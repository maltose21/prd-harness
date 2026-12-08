# PRD-2026-023 决策记录（评估用合并版）

> 独立于 PMfacing PRD 正文的过程决策产物，合并自 extract/process/draft 各阶段真实落盘文件。

## 一、gap 判定证据（gap-evidence-v2.md，含12条代码取证GE-1-1~12 + reviewer复核）

# PRD-2026-023 gap 判定原始证据（v1）

> 本文件放 codegraph/源码 raw 证据（类名/枚举/file:line），供 extract-reviewer 阶段2 查证。
> extract/v{N}.md 正文只写业务语言 + 证据编号，不写类名/file:line。
> 取证仓：`~/jd-repos/*` @ origin/release。取证 subagent 两个：A7dd(现有风控接入现状)、A3a4(链路+pin/店铺id传参)。

---

## GE-1-1 现有 PLUS 异业前置风控的下游 ≠ RCS plusPointTransaction

- 需求点：R1（兑换前接天网 RCS plusPointTransaction 风控）
- 原始证据：
  - 现有 PLUS 异业前置风控链路：`PlusCooperatorHandlerImpl#preVerify`（fin-pointmall-domain/.../rights/handler/impl/PlusCooperatorHandlerImpl.java:274-283）→ `checkRisk`（:286-294）→ `RiskControlService#checkRiskForSubmitExchange`（fin-pointmall-domain/.../rights/service/impl/RiskControlService.java:88-106）→ `RiskServiceGatewayImpl#queryStrategy`（fin-pointmall-infra-impl/.../third/impl/RiskServiceGatewayImpl.java:32）→ **下游接口 `com.jd.risk.riskservice.v2.RiskQueryService#queryStrategy`**（JSF consumer，spring-config-jsf-consumer.xml:257，alias=`${riskservice.query.alias}`）
  - 固定入参：appName="jdos_fin-point-mall"、subSys="plus_score_coupon"、useType="simple_activity"（RiskServiceGatewayImpl.java:36-38）
  - Maven：`com.jd.risk.riskservice:riskservice-client`（fin-pointmall-infra-impl/pom.xml:437）
  - **`plusPointTransaction` 全 8 仓 grep 零命中**（fin-point-mall/jd-sep/point-shop-sep/point-shop-sep-score/jifen-soa/jingbean-core/marketingbeans/pop-bean）
  - 第二条 RCS 路径（仅优惠券用，PLUS 异业不走）：`RiskControlService#checkRcsRisk` → `CouponGatewayImpl#risk`（:512）→ `com.jd.risk.riskservice.RiskInterface#risk`（v1）
  - jd-sep 老链路 PLUS 异业处理器 `PlusCooperatorServiceImpl`（jd-sep-service/.../third/impl/）内部无任何 risk/风控调用（grep 空）→ 前置风控是仅 fin-point-mall 新链路已有的能力
- 业务翻译：现状已有一套 PLUS 异业前置风控（调 RCS 平台的通用营销策略接口），但**不是**需求方要接的 `plusPointTransaction` 接口。RCS 平台客户端 SDK、网关分层、调用骨架均已就位。
- 覆盖判断：**不覆盖（差新接口方法）**——`plusPointTransaction` 代码零存在，需新增 gateway 方法/JSF consumer + 入参映射。但非从零：`RiskServiceGateway` 分层 + RCS SDK 已在。

## GE-1-2 双 DUCC 开关骨架可复用（降级 + 业务组白名单）

- 需求点：R1（风控调用的降级/灰度控制）
- 原始证据：
  - 降级开关：DUCC key `degrade.plus.cooperator.check.risk`，默认 `true`（默认降级=不校验）（DuccConfiguration.java:799；实现 DuccGatewayImpl.java:481）
  - 业务组白名单：DUCC key `plus.cooperator.support.exchange.risk.businessGroup.list`，默认 `[5901]`（DuccConfiguration.java:819；实现 DuccGatewayImpl.java:506）
  - checkRisk 逻辑：①降级开关 true→放行 ②shopBo 空 或 bizType 不在白名单→放行 ③才调风控（PlusCooperatorHandlerImpl.java:286-294）
- 业务翻译：现状已有"降级开关 + 业务组白名单"双重控制骨架，命中白名单才走风控、可一键降级。此骨架可直接复用给新 RCS 接口做灰度/降级。
- 覆盖判断：**复用**——双开关控制骨架现成，接新接口时继续用。

## GE-1-3 pin 已传给现有风控

- 需求点：R2（风控入参传 pin）
- 原始证据：`RiskControlService#buildRiskParam:33` `param.setUserPin(...)` → `RiskServiceGatewayImpl.java:34` `queryRequest.setPin(param.getUserPin())`。入参结构 `QueryStrategyParam`（fin-pointmall-infra-api/.../third/dataobject/QueryStrategyParam.java）含 userPin 字段。
- 业务翻译：兑换链路已带用户 pin，现有风控调用已传 pin。
- 覆盖判断：**复用**——pin 数据流与传参现成。

## GE-1-4 店铺id 数据流已就绪，仅未透传给风控入参

- 需求点：R3（新增必传字段店铺id，区分 Cplus/Bplus）
- 原始证据：
  - `ShopBo.shopId`（ShopBo.java:21，String）、`ExchangeOrderBO.shopId`（ExchangeOrderBO.java:31，Integer）
  - 异业发放已用 shopId 路由 appKey：`PlusCooperatorHandlerImpl#sendRights:81-85` 取 shopId → `queryCooperatorAppKeyByShopId`（:299，读 DUCC `cooperator.app.keys` 映射，DuccConfiguration.java:838）；cancel/checkCancel 同样用
  - risk 路径已能取 shopId：`RightsPreCheckHandler#doCheck:33` 把 `context.getShop()` 装进 `PreVerifyBO.shopBo`；`buildRiskParam:72-74` 已 `param.setShopId(shop.getShopId())`
  - **但** `RiskServiceGatewayImpl#buildExtendMap:76-138`（构建发给 queryStrategy 的 extendMap）只放 platform/client/eid/ip/rsId(wareBusinessId)/rsType/rsName，**未放 shopId**；shopId 目前只在优惠券路径 `RiskCouponConverter.java:118`（childActivityId="sep_"+shopId）用到
- 业务翻译：积分中台内部店铺id 全链路已存在且已用于发放路由，`QueryStrategyParam` 也已 set shopId，缺的只是"把 shopId 塞进（新）风控接口入参并透传"。需求方视角"新增必传店铺id字段"指的是**风控接口入参侧**新增，非积分商城内部新增。
- 覆盖判断：**配置/传参**——内部数据流已满足，补一步入参透传即可。

## GE-1-5 Cplus/Bplus 靠现成 bizType/businessGroup + shopId 区分

- 需求点：R3（区分 Cplus 个人版 vs 企业 Bplus）
- 原始证据：
  - `ShopBo.bizType`（ShopBo.java:749，注释"业务分组=businessGroup"），白名单开关正是按 bizType 判定
  - `BizTypeBO.userType`（BizTypeBO.java:50，"1-京东系账户;2-非京东系账户"）、`BizTypeBO.scoreShopId`（:45，"积分管理平台的店铺ID"）、groupCode/groupName
  - 代码无 `Cplus`/`Bplus`/`企业版` 显式命名枚举（grep 仅一处无关注释）→ 实质通过不同 businessGroup(bizType)/不同 shopId 承载
- 业务翻译：Cplus 与企业 Bplus 用现成的业务组(bizType)/店铺id 即可区分，无需新增区分字段。呼应群聊朱长青"cplus 一个店铺id、企业另一个店铺id"、鞠镪辉"把店铺id传进来就行"。
- 覆盖判断：**复用**。

## GE-1-6 拦截文案现状与新诉求不一致

- 需求点：R4（命中拦截前端提示"请求次数过多，请稍后再试"）
- 原始证据：
  - 现命中返回 `ResultCodeEnum.ERROR_CODE_COUPON_CHECK_ERROR`（PlusCooperatorHandlerImpl#preVerify:278）= **P-7016**"很遗憾，本次兑换失败。去看看其他可兑换的服务吧…"（ResultCodeEnum.java:313），与优惠券链路**共用**
  - "请求次数过多，请稍后再试" 全仓 grep 零命中；最接近现有码：P-1067"请求太快，请稍后重试"、P-8102"短信发送过快，请稍后再试"、jd-sep 6206"操作过于频繁，请稍后再试"、P-9999"活动火爆，请稍后再试~"——**均不完全一致**
- 业务翻译：现命中文案是通用"兑换失败"（P-7016，与优惠券共用），语义与"请求次数过多"不符；直接改 P-7016 会污染优惠券链路。
- 覆盖判断：**要改底层（文案/错误码）**——建议命中时指向独立新错误码，不复用 P-7016。（注：若产品接受语义近似，P-1067"请求太快，请稍后重试"可作复用候选，但需与需求方文案对齐。）

---

## 综合研判（第一个 subagent A7dd）

现状撑不住核心两点（新接口 + 独立文案），但基础设施与数据流大部分可复用：
- 接口：现有走 RCS `queryStrategy`（通用营销策略），非 `plusPointTransaction`；新接口零存在 → **要改底层**（新增 gateway 方法/consumer + 入参映射）。需向 RCS BP 确认 `plusPointTransaction` 与 `RiskQueryService` 关系（同服务新方法 vs 独立服务），决定改动量。
- pin：已传，复用。
- 店铺id：数据流就绪，仅补透传 → 配置/传参级。
- Cplus/Bplus：现成 bizType/businessGroup + shopId，复用。
- 文案：需新增独立错误码，不复用 P-7016。
- 可复用骨架：双 DUCC 开关（降级 + 业务组白名单）继续用于新接口灰度/降级。

---

## 综合研判（第二个 subagent A3a4）

### GE-1-7 异业兑换完整链路 + 下游"plus权益分销系统"真名

- 需求点：R1 链路定位
- 原始证据：
  - 入口枢纽 jd-sep-web-soa `ForwardSwitchUtilService.checkSwitchRule()` 按 DUCC `rewardFinPointMallSwitch` + 业务白名单 `rewardBusinessTypeWhite` + pin 白名单 `rewardPinWhite` + `pinRatio` 灰度分流老/新链路
  - 新链路（主）：`ExchangeOrderCommandApiImpl.submitExchange`（fin-pointmall-app）→ `exchangeOrderDomainService.submitExchange` → 提交前校验链 `RightsPreCheckHandler.doCheck` → `RightsService.preVerify` → `PlusCooperatorHandlerImpl.preVerify → checkRisk`（**风控插入点**）；发放走 SAGA `SendRightsActionImpl.action` → `PlusCooperatorHandlerImpl.sendRights` → `PlusCooperatorGatewayImpl` → `goCooperatorExchangeTradeRpc.goForeignOpenUser`
  - 下游"plus权益分销系统"= JSF SDK `com.jd.go.plus:plus-go-cooperator-api`（包 `com.jd.go.plus.cooperator.sdk`），接口 `GoCooperatorExchangeTradeRpc.goForeignOpenUser`（异业开通）；SDK 内含 `GoDistributionRpc`/`GoDistTransactionsOrderRequest`（Dist=分销）
  - type30 生活服务包（PLUS_COUPON_PACKAGE）下发走**另一个** SDK `com.jd.go.plus.rights.member.api.provider.LifeServiceRpc`（CouponPackageGatewayImpl）→ 异业 type29 与生活服务包 type30 是**两个不同下游服务**
- 业务翻译：异业兑换新链路的风控插入点（提交前校验链）已存在，下游权益分销系统是 go/plus cooperator 生态。
- 覆盖判断：**复用**（风控插入点骨架现成）。

### GE-1-8 ★pin vs 手机号技术前提矛盾（最关键，影响需求成立性）

- 需求点：R2（风控传 pin）+ R5（"只适用生活服务包场景"的理由）
- 原始证据：
  - 新链路兑换全程有 pin：`ExchangeApiParam.userPin`→`SubmitExchangeParam.userPin`(:47)→`ExchangeOrderBO.userPin`(:76)；入口 `ExchangeOrderCommandApiImpl.buildSubmitExchangeParam:164` set
  - 发放到下游传 **pin 不是手机号**：`PlusCooperatorGatewayImpl.buildForeignOpenUserReq`：`req.setUserAccount(param.getUserPin())` + `req.setPin(param.getUserPin())` + `req.setAccountType(param.getPlusCooperatorSkuType())`；下游 `GoForeignOpenUserReq` 字段含 pin/subPin/userAccount/accountType，无手机号字段被填
  - 异业发放路径 grep `mobile/phone/手机号` 零命中；`SubmitExchangeParam.userPhone` 仅用于实物收货地址
  - "手机号"只出现在 `PlusCooperatorAccountTypeEnum`（jd-sep）枚举**标签描述**（MOBILE_TO_MOBILE(1)/PIN_TO_MOBILE(7)），表示 SDK **支持**多账号映射，非当前实际在传
- 业务翻译：需求方说"下游分销系统只认手机号、没 pin，故风控只适用生活服务包场景"——但积分中台→go/plus 分销这一段代码里 pin 充足、异业 type29 也有 pin。"没 pin"若成立，指的是 go/plus 再往外对接的第三方商户侧、或别的调用方（非积分商城），需与需求方对齐是哪一段。
- 覆盖判断：**技术前提需澄清**——不影响"积分中台侧接风控"可行（pin 现成），但影响"为何只做生活服务包/异业范围界定"的表述。

### GE-1-9 Cplus/Bplus 区分：shopId 现成，"拿它判C/B"是新增语义

- 需求点：R3
- 原始证据：
  - shopId 全链路已有并已用：`ExchangeApiParam.shopId`→`SubmitExchangeParam.shopId`(:18，注释"对应老项目protocol的businessType")→`ExchangeOrderBO.shopId`(:31)；已用于选 appKey（`queryCooperatorAppKeyByShopId`→DUCC `cooperator.app.keys` Map<shopId,appKey>）+ 限流（CurrentLimitingCheckHandler 按 shopId+activityWareId）+ 风控入参（QueryStrategyParam.shopId:42 已 set）
  - 当前区分账户类型靠 `plusCooperatorSkuType`（=下游 accountType，来源 `WareCustomBO.extParam`，落 `ExchangeOrderExtInfoBO.plusCooperatorSkuType:95`），**不是** shopId
  - 无 Cplus/Bplus/enterprise 专用枚举（异业链路 grep 零命中）；`UserTypeEnum` 仅 JD_PIN(1)/NOT_JD_PIN(2)
- 业务翻译：店铺id 已在传，但"用店铺id作为区分个人版(Cplus)/企业版(Bplus)的判定依据、并作风控必传"是新增语义/少量逻辑，可基于现成 shopId。
- 覆盖判断：**配置/传参 + 少量新增逻辑**（shopId 透传复用，C/B 判定为新）。

### GE-1-10 限流/熔断/降级现状（2000~5000 QPS 关切）

- 需求点：R1 集成 overlay（放大存量坑）
- 原始证据：
  - 入口有 Guardian 流控：`submitExchange` 上 `@GuardianResource(blockHandler="submitExchangeException")`
  - 提交链并发限流：`CurrentLimitingCheckHandler`（shopId+activityWareId，`ConcurrentLimitRepository.tryDecr`）
  - `DuccRateLimiter`（Guava RateLimiter）目前**仅覆盖 MQ 消费**（PAY_DUIZHANG_MQ_CONSUMER），未覆盖异业兑换/风控调用；总开关 `rate.limiter.switch` 默认 false
  - 异业降级开关已就绪：`degrade.plus.cooperator.check.risk`（默认 true）、`check.cancel.cooperator.switch`、发放重试 `plus.cooperator.order.max.retry.count`（默认3）+ SAGA 补偿
- 业务翻译：新增 RCS 风控调用抗 2000~5000 QPS，现有降级开关 + 业务组白名单可直接复用做熔断/灰度；但没有针对风控调用本身的 QPS 限速器，需新增配置（模式现成）。
- 覆盖判断：降级=**复用**；风控专用限速=**新增配置**（小）。

---

## 两个 subagent 一致结论汇总

| 能力/诉求 | 现状 | 档位 |
|---|---|---|
| 接新 RCS `plusPointTransaction` 接口 | 全仓零命中；现有走 RCS `queryStrategy`（≠新接口），SDK/网关/风控插入点/双开关骨架现成 | **要改底层**（新增 gateway 方法/consumer + 挂钩 checkRisk） |
| 风控插入点 | `PlusCooperatorHandlerImpl.preVerify→checkRisk` 现成 | 复用 |
| pin 传参 | 全链路有 pin，已传现有风控 | 复用 |
| shopId 透传 | 字段全链路已有并已用于 appKey/限流/风控入参 | 复用（透传） |
| Cplus/Bplus 用 shopId 区分 | shopId 现成，但"拿它判C/B"无现成枚举 | 配置 + 少量新增逻辑 |
| 拦截文案"请求次数过多" | 现命中返 P-7016（与优惠券共用），新文案零命中 | 要改底层（新增独立错误码，小） |
| 降级/灰度控制 | 双 DUCC 开关（降级+业务组白名单）现成 | 复用 |
| 风控调用 QPS 限速 | 无风控专用限速器 | 新增配置（小） |
| "只适用生活服务包/没pin"技术前提 | 异业侧同样有 pin，矛盾 | 需与需求方对齐（业务决策 vs 技术约束） |

---

## GE-1-11 ★gap 判定对抗结论：R1 从"要改底层"部分打回到"以配置为主"

- 对抗 subagent（aad1，上下文干净）反驳前述"要改底层"判定，**部分打回**。
- 原始证据：
  - 反编译 `riskservice-client-2.3.0.jar`（2022 构建）：`RiskQueryService` 方法只有 `queryScore/queryStrategy/callBack/queryScoreWithKey/queryStrategyWithKey`，**无 `plusPointTransaction` 方法** → 它不是 SDK 方法名
  - `queryStrategy(QueryRequest)` 入参 `BaseQueryRequest` 字段仅 appName/useType/subSys/pin/time，`QueryRequest` 加 `extendMap:Map` → **场景码=subSys/useType/extendMap 自由字段，换场景纯靠改传参、不改签名**（正对应汤恩泽"通过调整参数实现通用接入"）
  - 现网已写死 subSys="plus_score_coupon"、useType="simple_activity"（RiskServiceGatewayImpl.java:36-38），命中判断只看返回串含 "risk"（RiskControlService.java:92）
  - **前一轮判定的"需新增 gateway/consumer/入参映射"三项现网已全存在**：JSF consumer 已配（spring-config-jsf-consumer.xml:257-259，alias group_c2_pre，timeout 500）+ gateway 方法已在 + 入参映射 buildExtendMap 已在 + PLUS异业已映射 rsType="6"
  - 主诉求"兑换前过风控+命中拦截"：关降级开关 `degrade.plus.cooperator.check.risk`（默认true）+ 白名单 `plus.cooperator.support.exchange.risk.businessGroup.list` 从 [5901] 扩到目标异业业务组 = **纯 DUCC 配置**
  - **唯一分水岭（代码证不死，需问风控方）**：`plusPointTransaction` 是 (A) queryStrategy 的一个 subSys/场景值（换参即可，**配置/传参**）还是 (B) 天网新开的独立签名 JSF 方法（需升 SDK 2.3.0 + 新 consumer + 新 gateway 方法，**这一小块才是改底层**）。线索对立：camelCase 命名 + "这个接口"措辞偏 B；"调整参数实现通用"偏 A。
- 业务翻译：接入风控的调用骨架、传参、pin、shopId、PLUS异业场景映射、降级/白名单开关**全部现网现成**；主诉求大概率靠"改配置 + 换风控场景参数"达成。是否需要新增底层，取决于天网侧 `plusPointTransaction` 是不是一个需要新签名的独立接口——这是外部事实。
- 覆盖判断（R1 终档，二分支）：
  - **若风控方答 (A) 复用现有接口换参** → R1 = **配置/传参**，全流程不需走 /design。
  - **若风控方答 (B) 新签名接口** → R1 = 主体仍是配置，**仅"升 SDK + 新增 consumer/gateway 方法"一小块走 /design**。
- 无论 A/B 都要的琐碎新增（非改底层）：新增拦截话术错误码"请求次数过多，请稍后再试"（新增 ResultCodeEnum + 接线，不复用 P-7016/P-3168）。


---

## GE-1-12 extract-reviewer 独立复核结论（阶段2 分歧订正，v1→v2）

reviewer（context:fork，独立读码 origin/release）复核：清单通过、0 严重回修，独立确认 GE-1-1~11 核心判定。挑出偏差 6 条，其中影响 extract 正文的订正如下：

- **订正1（口径，F6①）**：现状风控是"**默认全局降级跳过**"——`degrade.plus.cooperator.check.risk` 默认 true，且在业务组白名单判断**之前**短路（PlusCooperatorHandlerImpl.java:287-293）。故现状对所有人（含 [5901]）都不校验。v1"仅[5901]生效"表述不准，v2 已订正。
- **订正2（档位措辞，F1）**：R1"以配置为主"偏乐观——`subSys="plus_score_coupon"`/`useType="simple_activity"` 是**硬编码 Java 字面量**（RiskServiceGatewayImpl.java:37-38），非 DUCC。"关降级+扩白名单"确是真配置（DUCC），但"接 plusPointTransaction"即便选项A（换场景）也要改硬编码字面量/extendMap ＝ **小代码改动，不是纯配置**。v2 R1 档位改为"配置(开关/白名单) + 小代码(接口场景接入)"。
- **新增待确认（F2，重要）**：代码 type30=PLUS_COUPON_PACKAGE（PLUS券包），下游 `LifeServiceRpc`（名字含 Life/生活），且其 preVerify 直接 return pass=true（**无风控插入点**，CouponPackageHandlerImpl.java:151-154）；全部风控插入点在 type29。原始需求主体叫"生活服务包"，**需回研发确认"生活服务包 SKU 走 type29 异业而非 type30 券包"**，否则 type30 那批 SKU 逃逸风控。PM 已 scoped 全异业 type29，不阻塞 draft，但列 [研发] 硬确认。
- **订正3（类型措辞，F3）**：R1 标"风控四态（正常/白名单/疑似→延迟/命中→拦截）"与现状代码不符——现状是**二值**（返回串含"risk"→拦截，否则放行，RiskControlService.java:92），**无"疑似→延迟"分支**；灰/疑似态代码注释明写"与营销风控BP确认如何处理"=未定义。v2 R1 改为二值现状 + 补 [研发/业务]"灰/疑似态处置"待定。
- **加强（F4）**：R6 降级默认放行的依据偏弱——"现网默认放行"是风控作为可选装饰时的旧默认；本需求把风控升级为大促资损控制，而大促正是风控最可能超时/降级之时，默认放行=最需要时失效。缓解事实（reviewer 确认）：风控是 preVerify 前置（扣积分/库存/发放之前），放行只是正常兑换继续、无 partial state、单笔风险有界→故非严重，已路由 🔧待产研。v2 R6 依据加强、明确大促口径需产研拍。
- **加验收点（F5）**：接风控最偷懒达标=上线时 degrade 仍默认 true（全局skip）。v2 acceptance 补"生产核实 degrade=false 且白名单覆盖全异业业务组"。
- **口径（F6②）**：shopId 已 set 在 QueryStrategyParam 但 `buildExtendMap`(:76-133) 未透传→风控当前看不到 shopId。v1 R1"已用于风控入参"过度，v2 订正（C3"补传参"结论本就正确）。

---

## 二、PM 追问回答（answers.md）

# PRD-2026-023 追问回答累积

## 轮次 v1（2026-09-13）

### Q1（全流程唯一 PM 问题）：风控要覆盖的兑换范围？
**PM 答：全部 PLUS 异业权益（类型码29）**，不只生活服务包。

- 影响：修正需求方"只适用生活服务包"的表述——代码事实支持（异业普遍有 pin、下游传 pin 非手机号，"没pin"理由在新链路代码站不住）。
- 落地：业务组白名单从 [5901] 扩到全部异业业务组；"店铺id区分Cplus/Bplus"泛化为"按业务组/店铺id 管控全异业"。
- 遗留待需求方补：Cplus vs 企业Bplus 各自的店铺id/业务组取值清单（[业务] 项，不阻塞）。

---

## 三、draft 推理轨迹（v2.reasoning.md，类型判定/架构归属/因子扫描）

# PRD-2026-023 推理轨迹（draft v1）

> 本文件是 Writer 的推理轨迹，功能点块编号对齐 `v1.md` §3.N。合法引用类名 / 方法名 / DUCC key（why 要回溯代码事实），hook 对 `.reasoning.md` 整文件豁免术语检查。
> Reviewer 阶段1（D1-D6 验事实 + D7 独立判定）不读本文件，只读 `v1.md`；阶段2 才读本文件对照。deliver 不读本文件 → 推理轨迹结构性 0 残留进交付版。

---

## 全局判断

- **需求整体形状**：给 PLUS 异业权益（type29）兑换加一道"提交前置校验环节的外部风控调用 + 命中拦截"。核心是**决策**（风控命中→拦截 / 未命中→放行）+ **集成 overlay**（调外部天网风控）。数据侧有两个附属功能点（店铺 id 透传、命中文案），都是展示聚合类。
- **拓扑（spines §零）**：1:1 单主体（C 端 pin 对自己的兑换做提交，风控只读判定），框架最成熟区。无 N:1 / 1:N 聚合分发盲区。
- **非拓扑新轴闸（spines §0.5）**：非概率型（不是抽奖）、非金融时间价值型、不触发新的监管披露维度（风险识别本体在天网，积分商城只调用）。→ 框架覆盖充分，无需额外标 ⚠️ 领域专项。
- **过拟合守卫（spines §1.5）**：§3.1 风控校验=**无页面纯后端逻辑**（C 端不可见），走 completeness I 维 + `backend-logic-checklists.md` 集成节，**不套 7 帧**。§3.3 命中文案=C 端一句提示，展示类，只涉及提示位、无填写—提交链。§3.2=纯入参数据流，无页面。→ 整体不套写操作 7 帧矩阵。
- **架构总归属**：主体 `[arch:fin-point-mall]`（GE-1-7 风控插入点 `PlusCooperatorHandlerImpl#preVerify→checkRisk` 在 fin-pointmall-domain rights 层）；入口分流 `[arch:jd-sep]`（`ForwardSwitchUtilService.checkSwitchRule`）；风控下游=天网 RCS（外部）；权益下发=go/plus（外部）。无跨新老职责重划。

---

## FP-3.1 兑换提交前风控校验与命中拦截

【通用层】
- **类型判定**：决策类（轴1）+ 集成 overlay（轴2）。
  - 理由：核心动作是系统对"这笔兑换要不要放行"产出决策（命中风险→拦截 / 否则放行），这是决策类定义。依赖外部风控系统（天网）→ 叠加集成 overlay。
  - 排除：
    - 排除**消费写类**——风控校验对积分商城侧是只读判定，无扣减 / 写库存副作用，幂等由兑换提交整体覆盖（ExchangeOrderDomainService.submitExchange 的 requestId 唯一性，C1），故不落消费写、不需独立幂等键。
    - 排除**状态流转类**——风控是提交前置校验链中的一个判定环节（RightsPreCheckHandler.doCheck → RightsService.preVerify → PlusCooperatorHandlerImpl.preVerify），不引入新的兑换单状态或逆向态。无"退 / 取消 / 回滚"→ **不触发 CN5 逆向闸**。
    - 排除**四态路由**——capability-graph risk-control 的 reuse 字段写"四态路由:正常/白名单→放行、疑似→延迟、命中→拦截"，但那描述的是 **sep-score 风控子系统**（code-context/point-shop-sep-score.md「风控子系统」）；本需求落 **fin-pm rights 层**那套（system-overview 明确四套风控分属不同层次）。fin-pm 现状是二值（RiskControlService.java:92 命中判断只看返回串含 "risk"），无"疑似→延迟"分支，灰态代码注释明写"待与营销风控 BP 确认如何处理"=未定义（GE-1-12 F3）。故按二值写，不套 capability-graph 那句四态。
  - 置信：高（gap-evidence GE-1-1/2/7/11/12 交叉佐证，reviewer 独立复核确认）。
- **架构归属**：`[arch:fin-point-mall]`。
  - 依据：GE-1-7 风控插入点 `PlusCooperatorHandlerImpl#preVerify→checkRisk`（fin-pointmall-domain/rights/handler/impl）+ `RiskControlService#checkRiskForSubmitExchange` + `RiskServiceGatewayImpl#queryStrategy`（fin-pointmall-infra-impl/third/impl）全在 fin-point-mall；入口 `ForwardSwitchUtilService.checkSwitchRule`（jd-sep-web-soa）分流 `[arch:jd-sep]`。jd-sep 老链路 PLUS 异业处理器 `PlusCooperatorServiceImpl` 内无 risk 调用（GE-1-1 grep 空）→ 前置风控是仅 fin-pm 新链路的能力，落 fin-pm 天经地义。

【专项层】
- **集成 overlay 闸（backend-logic-checklists 第三节 INT1-6，本功能点核心）**：
  - INT1 对外调用幂等键：**不适用**——风控 `queryStrategy` 是只读判定，无外部写副作用（非下单 / 扣款 / 发货），无重复扣款风险。已在 v1.md §3.1 幂等段说明。
  - INT2 超时 / 重试 / 熔断：**命中**——现状风控 consumer timeout 500ms（GE-1-11 spring-config-jsf-consumer.xml:257-259 alias group_c2_pre timeout 500），大促量级需复核。→ v1.md §5.2 + §7 [研发]4。
  - INT3 降级兜底：**命中**——现网降级开关 `degrade.plus.cooperator.check.risk`（默认 true）+ 调用异常兜底放行现成（GE-1-2/10/12）。→ v1.md §3.1 降级与异常 + §6.1（R6 大促口径上抛）。
  - INT4 回调验签 / 去重 / 乱序：**不适用**——同步调用（请求-响应），无外部异步回调。
  - INT5 跨系统对账：**命中（弱）**——风控无资金 / 库存写，无钱货对账；但需命中 / 拦截 / 降级埋点供事后核查误拦 / 漏拦。→ v1.md §3.1 可观测 + §7 [研发]7。
  - INT6 ★伊藤自查：**命中并已自查**——异业(type29) vs 伊藤(GIFT type17) 不同类型、不同下游，风控加异业链路不碰伊藤库存链路。→ v1.md §3.1 异常场景 + D7。
  - CN11（序列含外部实扣）：**不适用**——风控是校验非实扣，非"现金支付以外部回调为实扣分界"场景。
- **决策类骨架（spines §一 A 级锚点 M4/M6/M7/M16）**：
  - M4 反向穷举"不做条件"：**命中**——v1.md §3.1 放行条件 A/B/C/D 四条独立成行，条件间 OR 显式标注（对应 PlusCooperatorHandlerImpl.java:286-294 的降级开关 / shopBo 空 / bizType 白名单三层短路 + 异常降级）。
  - M4a 反直觉例外：**命中**——"现状默认全局降级 = 接了等于没接"是反直觉点，v1.md §3.1 加粗提示 + 验收点4（防偷懒达标）。
  - M7 条件分支树：**命中**——放行 / 拦截 / 降级放行三分区闭合，二值处置表显式列全，无"其他默认处理"模糊兜底。
  - M6 选取四要素：**不适用**——非"从多候选选最优"场景（风控是二值判定非选优）。
  - M16 无模糊复用：**命中**——A/B 分支表逐项标"完全一致 / 现成复用 / 新增"，未写"同现有"。
  - M5 计算三件套：**不适用**——无数值计算（风控返回布尔式命中判定，无金额 / 比例算式）。
- **放大存量坑（requirement-analysis-spines F-放大存量坑 ★★★★）**：命中——①存量坑=兑换主链路 RT / 线程占用 ②放大=每单加一次外部同步风控调用（2000~5000 QPS）③缓解=风控专用限速 + 超时 + 降级开关 + 削峰监控。→ v1.md §5.2 + §7 [研发]3/4。现有 DuccRateLimiter 仅覆盖 MQ 消费（GE-1-10），无风控专用限速器 → 新增配置。
- **G9 金额 / 资损自决闸（writer-step-checklist）**：命中——R6 降级涉资损。产品口径给**保守默认**（放行 + 留开关，附有界性依据）+ **把"大促是否 fail-closed"上抛产研**（🔧1），未把"是否允许漏拦 / 谁承担资损"甩给产研拍空白——符合 G9"产品先给保守默认，实现机制标研发，资损口径不甩锅"。
- **G8 现状 / 已确认声明闸**：核对——正文写"现状已有风控骨架"处均基于 GE 取证（同一动作 preVerify、同一时机提交前、同一对象异业 type29、同一方向命中拦截）；"接的新接口 ≠ 现状接口"处明确标 A/B 待确认，未把"现状调 queryStrategy"伪装成"现状已调 plusPointTransaction"。

---

## FP-3.2 风控入参补传店铺 id、区分 Cplus / Bplus

【通用层】
- **类型判定**：展示聚合类（数据源 / 字段透传，数据侧）+ 少量新增判定逻辑。
  - 理由：核心动作是"把已有的店铺 id 字段透传进风控入参 + 派生 C/B 标识"，是数据字段的来源 / 透传 / 加工——落展示聚合类的数据侧（字段来源表）。不新增用户页面。
  - 排除：排除**消费写类**（无写库存 / 积分）；排除独立**决策类**（C/B 判定只是给风控提供入参维度，真正的放行 / 拦截决策在 §3.1，本点只负责"喂数据"）。
  - 置信：高（GE-1-4/5/9 佐证店铺 id 数据流现成）。
- **架构归属**：`[arch:fin-point-mall]`——店铺 id 数据流（ShopBo.shopId → QueryStrategyParam.shopId）+ buildExtendMap 透传 + C/B 判定均在 fin-pm rights 层。

【专项层】
- **字段来源（M10 透传 vs 加工）**：命中——v1.md §3.2 字段来源表：
  - 店铺 id = **透传**——`ExchangeApiParam.shopId → SubmitExchangeParam.shopId → ExchangeOrderBO.shopId`，已用于 `queryCooperatorAppKeyByShopId`（DUCC cooperator.app.keys）+ CurrentLimitingCheckHandler 限流 + 已 set 进 QueryStrategyParam.shopId:42（GE-1-4/9）；**但** `RiskServiceGatewayImpl#buildExtendMap:76-138` 未把 shopId 放进发给风控的 extendMap（GE-1-4/12 F6②）→ 需补透传（小代码）。
  - C/B 标识 = **加工（新增判定）**——代码无 Cplus/Bplus/enterprise 枚举（GE-1-9 grep 零命中），现靠 `plusCooperatorSkuType`（=下游 accountType）区分账号映射非 C/B，`UserTypeEnum` 仅 JD_PIN(1)/NOT_JD_PIN(2)。"按店铺 id 判 C/B"是新增语义。
- **DISP3 空状态**：命中——店铺信息缺失→按 §3.1 放行条件 C 不校验，不因缺 shopId 阻断兑换。
- **过拟合守卫**：纯数据侧，无页面 → 不套帧。

---

## FP-3.3 风控命中拦截文案

【通用层】
- **类型判定**：展示聚合类（文案）。
  - 理由：核心动作是"命中时展示一句 C 端文案"，是展示位的文案分区，落展示聚合类。
  - 排除：排除决策类（文案不产出决策，只呈现 §3.1 的拦截结果）。
  - 置信：高（GE-1-6 佐证现状文案共用 + 目标文案不存在）。
- **架构归属**：`[arch:fin-point-mall]` 返回错误标识，C 端展示。

【专项层】
- **M7-lite 文案分区闭合**：命中——v1.md §3.3 文案分区表：命中拦截→"请求次数过多，请稍后再试"（新增独立标识）；其他兑换失败→保留各自现有文案（显式 else，不把"保留侧"误写成白名单）。
- **不复用判据（GE-1-6）**：现命中返 `ResultCodeEnum.ERROR_CODE_COUPON_CHECK_ERROR` = P-7016"很遗憾，本次兑换失败…"（PlusCooperatorHandlerImpl#preVerify:278），与优惠券链路共用；直接改 P-7016 污染优惠券链路。目标文案全仓 grep 零命中；最接近 P-1067"请求太快，请稍后重试" / jd-sep 6206"操作过于频繁" 均不完全一致 → 新增独立错误码（ResultCodeEnum + 接线），不复用。代拍：默认用需求方给定原文、独立新码；若产品接受近似可复用 P-1067，不对就改。
- **过拟合守卫**：C 端一句提示，展示类只涉提示位、无填写—提交链 → 不套 7 帧；deliver §3A 若需真图，仅现状兑换失败提示位一张。

---

## 自洽性自检（Rule 6）

- §3.1 → §3.2 数据流：§3.1 的入参【pin + 店铺 id + 业务组 + 场景参数】中，"店铺 id"的来源与透传由 §3.2 供给，"C/B 区分"由 §3.2 派生 → 覆盖 §3.1 入参前置。连贯。
- §3.1 → §3.3：§3.1 拦截处置指向 §3.3 文案，§3.3 文案只在 §3.1"命中拦截"分区触发 → 一致。
- 组合矩阵（§0.5）：放行 / 拦截 / 降级 × Cplus / Bplus 每格都由 §3.1（处置）+ §3.2（版本区分）+ §3.3（文案）覆盖，无空格。
- 对称性：Cplus 与 Bplus 处置逻辑对称（仅入参店铺 id 不同），无"只支持一个版本"的遗漏。
- A/B 分支对称：主体流程两分支一致，差异只在接入工作量，已在 §3.1 分支表 + §7 [研发]1 闭合，未押注单分支。
- 断裂检查：无。降级（R6）资损口径为已知开放项，已上抛 §6.1 🔧 待产研，非断裂。

---

## 四、Reviewer 独立审核报告（review-report-v1.md）

# Review Report — Round 1（PRD-2026-023 生活服务包积分中台接入风控）

> Reviewer：sep-prd-reviewer（context:fork 独立上下文）。三阶段隔离执行：阶段1 只读 `v1.md` + extract/GE/KB + 独立读码（`~/jd-repos/fin-point-mall` @ origin/release）落 D7-A；阶段2 才读 `v1.reasoning.md` 落 D7-B；阶段3 无 /design → D8 n/a。
> 死规矩遵守：只验证不改 PRD；独立判定优先级高于 trace；阶段1 未读 reasoning。

## Quality Judgment: **L1**（确认 Writer 自评，非降级——无严重项、无 L1 阻塞项；3 条非阻塞 finding 修完可上探 L2）

---

### L0 Checks
| # | Rule | Result | Detail |
|---|------|--------|--------|
| L0-1 | 模板章节完整 | ✅ | 0/0.5/0.6/1-11 齐全，含 BRD 评估/维度分解/功能点蓝图 |
| L0-2 | 功能点子字段 | ✅ | §3.1/3.2/3.3 均含 类型/场景/简述/规则/边界/异常/架构定位 |
| L0-3 | 零技术术语 | ✅ | 独立 grep v1.md 正文：无类名/方法名/DUCC key/错误码字面/HTTP 码/Java 类型泄漏（类名/P-7016/queryStrategy/degrade. 全部只在 reasoning） |
| L0-4 | 溯源标注 | ✅ | 每条规则/字段带 [from:GE-*]/[from:core*]/[from:answers]；§8 溯源记录完整 |
| L0-5 | 架构定位 | ✅ | 主体 `[arch:fin-point-mall]` + 入口分流 `[arch:jd-sep]` + 外部天网/go-plus 标清，每功能点有 🏗️ 架构定位块 |

### L1 Checks
| # | Rule | Result | Degradation | Detail |
|---|------|--------|------------|--------|
| L1-1 | 规则准确性 | ⚠️ | 保持 L1（一般项不降级） | 强断言逐条读码核验（见 D1）：核心断言全部 Match；2 条精度瑕疵（F1 风控插入点步位误标 / F2「灰态未定义」措辞），均一般/提醒，不改产品行为 |
| L1-2 | 追问必要性 | ✅ | — | 全流程仅 1 个 `[产品]`（风控范围）且已当场问已答收敛；8 项 [研发]/2 项 [业务]/1 项 🔧 均不占名额；代拍决策 D1-D8 留痕含依据+「不对就改」 |
| L1-3 | 方案可行性 | ✅ | — | 依赖（天网/go-plus/枢纽分流）对齐 system-overview 四套风控分层 + business-rules 前置校验链；无宪法 C1-C4 违规 |
| L1-4 | 无宪法违规 | ✅ | — | C1 幂等（复用兑换提交幂等，风控只读无副作用）；不涉 C2/C3/C4 |
| L1-7 | 字段级规格 | ✅ | — | §3.1/3.2 纯后端无页面→n/a（转集成节核对，见 D9）；§3.3 文案逐字给定+独立错误标识，一句提示规格充分 |
| L1-8 | 下游可开工度四问 | ✅ | — | ①无甩产研（R6 大促口径是正当产研联合决策，非甩锅，产品已给保守默认）②无自相矛盾 ③A/B 接入=外部事实合理非阻塞 ④现状衔接清楚（现状默认降级→本期关降级+扩白名单）|

### L2 Checks
| # | Rule | Result | Degradation | Detail |
|---|------|--------|------------|--------|
| L2-1 | 自洽性 | ✅ | — | §3.1↔§3.2（店铺 id 数据流）↔§3.3（文案触发）数据流连贯；组合矩阵无空格 |
| L2-2/3/4 | 遗漏检测 | ⚠️ | 保持 L1 | 1 条一般遗漏（F3 静默放行路径×全异业扩围覆盖洞），非严重、可补一行闭环 |

---

### Findings
| ID | Dimension | Severity | Location | Finding | KB/Code Source |
|----|-----------|----------|----------|---------|-----------|
| F1 | D1 | 一般 | v1.md §2（交互流程第 3 行）| 风控插入点标"前置校验链**第 13 步『兑换限制』前后位置**"，与代码不符。实际风控在 `preVerify`＝**权益预校验环节**（16 步链的末段，≈第 16 步），非第 13 步兑换限制。且标 [from:GE-1-7]，但 GE-1-7 只支持"提交前校验链 RightsPreCheckHandler.doCheck→preVerify→checkRisk"＝权益预校验环节，**未支持"第 13 步兑换限制"**。属过度具体+引用不背书。建议改为"权益预校验环节（提交前置校验链末段）"或删步号。 | business-rules.md R004 前置校验链 16 步（#13=兑换限制/#16=权益预校验）；code: PlusCooperatorHandlerImpl.preVerify（origin/release :270-284）；GE-1-7 |
| F2 | D1 | 提醒 | v1.md §3.1 处置表下注 + D8 代拍 | "灰/疑似态在现状代码中**未定义**"措辞不精确。天网 `queryStrategy` 的返回语义**枚举了 grey（灰用户）**（代码注释：黑 risk/灰 grey/白 white/无风险 none），即"灰态"作为**返回值是定义了的**，只是现状代码对它**无专门处置**（不含 "risk"→落入放行）。PRD 的实际结论（二值**处置**+中间态处置上抛 [研发]6）与代码一致且正确；仅"未定义"一词宜精确为"现状对灰态无专门处置，落入放行"。不影响判级。 | code: RiskControlService.java 注释枚举黑/灰/白/无风险 + `contains("risk")` 二值判定（origin/release :80-99）；GE-1-12 F3 |
| F3 | D5 | 一般 | v1.md §3.1 放行条件 C + §4 验收点 4 | **静默放行路径与"全异业扩围"目标的覆盖洞未显式点明**。独立读码发现**两条**静默放行路径：①`checkRisk` 层：shopBo 空 / bizType 不在白名单→放行（条件 C 已写）；②**网关层：`buildExtendMap` 参数不全（size≤2）→"默认通过"**（PRD 未提）。"把白名单扩到全异业"≠"全异业真的被校验"——被加进白名单但店铺信息/设备参数缺失的异业组会**静默放行**。验收点 4 只核"白名单覆盖 + 降级关闭"，未核"风控实际执行率/非静默放行率"。建议 §4 或 §3.1 补一行：监控/验收风控**实际生效率**（命中能真拦、静默放行占比可观测），防"名义覆盖、实际空跑"。 | code: RiskServiceGatewayImpl.queryStrategy `extendMap.size()<=2 →success` 默认通过（origin/release :44-49）；checkRisk 三层短路（PlusCooperatorHandlerImpl :286-294）；GE-1-2/4 |

> 计数口径：3 条 ❌/⚠️ finding 全部在本表占行。D8=n/a（无 design）不产生 finding；D9 集成专项无缺项（见下）。

---

### D8 上游风险闭环（协议阶段3 · 仅走过 /design 时）
**n/a** — 本需求未走 /design（gap 判定=配置+小代码，主体不走 /design；`docs/prd/PRD-2026-023/design/` 不存在）。不影响判级。

> 替代核验（任务点名）：extract 证伪扫描（extract/v2.md §五）命中的失效模式，逐条核 PRD 落点——
> | 失效模式（extract §五）| PRD 落点 | 闭环? |
> |---|---|---|
> | F-越界依赖 ★★★★★（风控本体天网/权益下发 go-plus 非本域）| §0.5 排除声明 + §3.1 边界 + §2 上下游表 | ✅ |
> | F-集成/对接 INT1-5 ★★★★ | §3.1 状态/幂等/降级 + §5.2 + §6 + §7[研发]3/4/7 | ✅ |
> | F-数据源空想 ★★★★（pin/店铺 id 存在性）| §3.2 字段来源表 + GE 取证背书 | ✅ |
> | F-放大存量坑 ★★★★（2000~5000 QPS）| §3.1 放大存量坑段（现状/放大/缓解三段全）+ §5.2 + §7[研发]3 | ✅ |
> | F-伊藤自查 | §3.1 伊藤自查（type29≠type17 不同下游）| ✅ |
> | F-逃逸（类型码错配漏 SKU）| §7[研发]8 + §0.5 排除 type30 + R7 | ✅ |
> 6 条证伪模式全部有落点，无静默丢弃。

### D9 字段级规格 + 下游可开工度（阶段1产出）
| 功能点 | 交互/纯后端形态 | L1-7字段级规格 | 纯后端替代检查（backend-logic-checklists 集成节 INT1-6）| L1-8四问结果 | 严重度 | 处置 |
|--------|----------------|----------------|----------------|--------------|--------|------|
| §3.1 风控校验拦截 | 纯后端（集成 overlay，C 端不可见）| n/a（无页面）| **INT1 幂等**=不适用（只读判定无外部写）✅｜**INT2 超时熔断**=命中→§5.2+§7[4]✅｜**INT3 降级兜底**=命中→§3.1+§6[1]✅｜**INT4 回调验签**=不适用（同步请求-响应）✅｜**INT5 对账**=命中(弱,埋点核误拦漏拦)→§3.1可观测+§7[7]✅｜**INT6 伊藤**=命中已自查✅｜CN11=不适用（校验非实扣）✅ | 四问全过 | — | 集成节 6 条弱项全落点，无缺 |
| §3.2 店铺 id 透传+C/B | 纯后端（数据透传）| n/a（无页面）| 数据侧：M10 字段来源表（透传/加工/透传）+ DISP3 空态（缺店铺 id→放行 C）✅ | 无甩产研/无矛盾 | — | 充分 |
| §3.3 命中文案 | C 端一句提示（展示）| ✅ 文案逐字给定+独立错误标识+不复用判据 | n/a（非纯后端）| ④现状衔接(不污染优惠券链路)清楚 | — | 充分 |

### D9-集合化专项
**n/a** — 本需求无 单条→批量 / 定时 job / 放开查询 / 提频扩量的集合化形态（风控是每单一次同步调用，QPS 放大已在 F-放大存量坑/§5.2 处理，非批处理）。

---

### D7-A 独立判定（阶段1 产出，看 trace 前落盘，不得回改）
| 功能点 | 我判类型 | 应命中A级锚点(查spines§四) | PRD实际命中 | 我判CN5 | 我判颗粒度 |
|--------|---------|--------------------------|-----------|---------|-----------|
| §3.1 风控校验拦截 | **决策类 + 集成 overlay** | 决策类A级：M4反向穷举✓ / M1-M2拆分✓ / M6四要素=**不适用**(二值判定非选优) / M16无模糊复用✓；M7分区✓ / M5=不适用(无计算)。集成overlay：INT2/3/5/6应命中、INT1/4/CN11应不适用 | M4=§3.1放行条件A/B/C/D✓；M4a=反直觉"接了等于没接"✓；M7=放行/拦截/降级三分区闭合✓；M16=A/B分支表逐项标✓；INT2/3/5/6均有落点✓ | **不适用**（风控是提交前置只读校验，无退/取消/回滚，不触发 CN5 逆向闸）| **A级** |
| §3.2 店铺 id 透传+C/B | **展示聚合类(数据源侧)** + 少量新增判定 | M10字段来源(透传vs加工)✓ / DISP3空态✓；DISP1排序/DISP2分页/DISP4多源降级=不适用(非列表展示) | M10=§3.2字段来源表(店铺id透传/C-B加工/pin透传)✓；DISP3=缺店铺id→放行C✓ | 不适用 | **A级** |
| §3.3 命中文案 | **展示聚合类(文案)** | M7-lite文案分区闭合(显式else)✓ / M10文案来源✓ | M7-lite=§3.3文案分区表(命中→新文案/其他→保留现有,显式else)✓；不复用判据(P-7016共用污染)✓ | 不适用 | **A级** |

> 独立读码支撑（origin/release，非采信 PRD）：checkRisk 降级短路先于白名单 ✅；命中→共用 P-7016 ✅；`contains("risk")` 二值+异常放行 ✅；buildRiskParam 已 setShopId 但 buildExtendMap 未透传 ✅；plusPointTransaction/请求次数过多 全仓零命中 ✅。

### D7-B trace对照（阶段2 产出，读 reasoning 后）
> 先做「覆盖点名」：照 D7-A 应命中锚点集逐条查 trace 有没有写这一行——**三功能点 trace 均逐条写全应命中锚点行，无缺行/无跳步**；CN5 在 §3.1 trace 显式标"不触发逆向闸"（含"退/取消"辨别），非缺失。

| 功能点 | trace类型 / 我判 | 应写锚点行 vs trace实际写了 | 缺行(跳步)? | 分歧? | 处置 |
|--------|----------------|--------------------------|-----------|-------|------|
| §3.1 | 决策类+集成overlay / **一致** | trace 写全 M4/M4a/M7/M6(不适用)/M16/M5(不适用) + INT1-6 逐条 + CN11 + CN5(不触发,含排除消费写/状态流转的理由) + G8/G9 | 否 | 无 | ✅ 类型确认；trace 未虚标（PRD 确有对应内容，已独立验）|
| §3.2 | 展示聚合(数据源)+少量新增 / **一致** | trace 写 M10(透传vs加工)/DISP3/过拟合守卫不套帧 | 否 | 无 | ✅ |
| §3.3 | 展示聚合(文案) / **一致** | trace 写 M7-lite/不复用判据(GE-1-6)/过拟合守卫 | 否 | 无 | ✅ |

> **关于"D7-A 与 trace 完全一致"的自警**：本次一致是**真实收敛非偷看**——D7-A 在阶段1 先落盘（依据 extract/GE + spines + 我在 origin/release 的独立读码），阶段2 才读 reasoning。三功能点类型判定本身歧义低（风控=决策+集成 overlay 是清晰归类），且双方都锚同一套 GE-1 代码证据，故收敛属正常。关键防线：我未采信 PRD/reasoning 的代码自述，而是逐条回 origin/release 复验强断言（降级短路顺序/二值/shopId 透传/零命中），验证结果支持双方判定。**trace 无一处虚标、无跳步、无类型分歧**。

---

### Summary
- L0: 5/5 pass
- L1: 6/6 pass（L1-1 带 2 条一般/提醒精度 finding，不降级；无 L1 阻塞项）
- L2: 3/4 pass（L2-2 遗漏检测 1 条一般 finding；自洽/其余通过）
- D7 思维完整性：§3.1=A级 / §3.2=A级 / §3.3=A级
- D7-B 分歧数：trace虚标 0 / 类型分歧 0 / 跳步(缺锚点) 0 —— **trace 忠实，思维无跳步**
- D8 上游风险闭环：n/a（无 design）；替代核验 extract 6 条证伪模式**全部闭环**
- D9 字段级/可开工度：字段级不足 0 / 纯后端替代缺失 0（集成 INT1-6 全落点）/ 自相矛盾 0 / 甩产研 0 / 推断未收敛 0 / 衔接缺失 0
- **资损专项独立判定（R6 fail-open）**：**处置正确**。风控是提交前置（扣积分/库存/发放**之前**），fail-open 漏拦=单笔风险、无中间状态残留，不同于资金 ordering 资损；大促硬阻断=大面积可用性资损。fail-open 作**常态默认** + **大促口径上抛产研（🔧1）**是恰当分层——大促资损/可用性权衡是产研联合决策，非产品单方拍。⚠️ 一点独立补强（非 finding）：PRD "单笔风险有界"措辞略低估**大促聚合暴露**（风控本就为拦"手机号聚集批量兑换"，天网宕机窗口内 fail-open 放过的正是批量欺诈，暴露≈N 账户×单笔）——但 PRD 已自陈"默认放行=风控最需要时失效"并上抛产研，实质已覆盖，故不单列 finding，建议产研评审时以"聚合暴露"而非"单笔有界"为据权衡。
- Verdict: **L1**
- Action items for Writer: **3 项**（均非阻塞，修完可上探 L2）
  1. **F1（一般）**：§2 风控插入点"第 13 步兑换限制"改为"权益预校验环节（前置校验链末段）"或删步号——GE-1-7 只背书 preVerify 环节。
  2. **F3（一般）**：§4 验收 或 §3.1 补一行——监控/验收风控**实际生效率**（防两条静默放行路径导致"白名单名义覆盖、实际空跑"）。
  3. **F2（提醒）**：§3.1 "灰态未定义"精确为"现状对灰态无专门处置，落入放行"（可选，措辞打磨）。

---
[读取清单]
- `domains/finance/skills/sep-prd-reviewer/SKILL.md` — D1-D9 维度 + 三阶段隔离协议
- `docs/prd/PRD-2026-023/draft/v1.md` — 待审 PRD（阶段1）
- `docs/prd/PRD-2026-023/draft/v1.reasoning.md` — Writer 推理轨迹（阶段2 才读）
- `docs/prd/PRD-2026-023/extract/v2.md` + `process/gap-evidence-v2.md`（GE-1-1~12）— 交叉核验依据
- `applications/exchange/knowledge/business-rules.md` — 前置校验链 16 步/权益已发放强制成功/PLUS 异业关键机制
- `domains/finance/knowledge/system-overview.md` — 四套风控分层/商品类型体系（异业29/伊藤17/券包30）
- `domains/finance/knowledge/requirement-type-spines.md` — §零判类/§一决策+展示聚合骨架/§四 A 级锚点
- `common/knowledge/backend-logic-checklists.md` — 集成节 INT1-6
- `domains/finance/knowledge/architecture/capability-graph.yaml` — risk-control 节点（四态归属 sep-score 消歧）
- **独立读码（`~/jd-repos/fin-point-mall` @ origin/release，commit 216945b6b）**：
  - `PlusCooperatorHandlerImpl.java`（preVerify:270-284 / checkRisk:286-294 降级短路先于白名单）
  - `RiskControlService.java`（:80-99 黑/灰/白/无风险注释 + `contains("risk")` 二值 + 异常放行）
  - `RiskServiceGatewayImpl.java`（queryStrategy:32-73 extendMap.size≤2 默认通过 / buildExtendMap:76-138 无 shopId）
  - `DuccConfiguration.java`（:798 degrade 默认 true / :818 白名单默认 [5901]）
  - `ResultCodeEnum.java`（:313 P-7016 共用文案 / :73 P-1067）
  - grep 全仓：`plusPointTransaction`=0、`请求次数过多`=0

---

## 五、过程指标（metrics.md，含追问/代拍/gap判定/各阶段结论）

# PRD-2026-023 过程指标

## Phase 1 (extract)

| 轮次 | 需求点数 | 改动点数 | [产品]问题 | [研发] | [业务] | 🔧 | 知识库自动回答 | 剩余阻塞 |
|------|---------|---------|-----------|--------|--------|-----|--------------|---------|
| v1 | 6 | 7 | 1（已答收敛） | 6 | 2 | 1 | 架构定位/四套风控消歧/pin·店铺id现状/文案现状/降级现状 | 0 |
| v2 | 7 | 7 | 1（已答收敛） | 8 | 2 | 1 | 同上 + reviewer独立复核 | 0 |

- v2 变更：吸收 extract-reviewer 6 条 findings（订正现状风控口径/R1档位措辞/四态改二值/shopId透传口径 + 新增 R7 类型码确认 + R6 依据加强 + 补 R1 验收点）
- extract-reviewer 结论：清单通过、0 严重回修、6 条一般/提醒（已全吸收）

- 唯一 PM 问题：风控覆盖范围 → 答"全部PLUS异业权益"（真弹 AskUserQuestion 当场问、已答）
- 代拍决策：7 项（D1~D7），全部留痕供否决
- 代码取证：3 个 codegraph subagent（现状/链路/对抗），raw 证据落 gap-evidence-v1.md（GE-1-1~11）
- gap 判定：R1 经对抗从"要改底层"降为"配置为主+一小块待风控确认"；R2/R3店铺id/R5/R6=复用；R3判C-B/R4文案=少量新增/小改

## Phase 2 (draft)

| 轮次 | 功能点数 | 质量层级 | Reviewer findings | 结论 |
|------|---------|---------|-------------------|------|
| v1 | 3（R2/R5/R6/R7并入）| L1（自评）| — | Writer 产出 |
| v2 | 3 | **L1（Reviewer独立判定，非降级）**| 3条(F1步号/F3静默放行/F2灰态措辞) 全吸收 | 通过 |

- Reviewer 三阶段隔离：D1 四强断言读码核验全属实；D7 三功能点 A 级、零 trace 分歧
- v1→v2 吸收：F1删错误步号 / F3补两条静默放行路径+风控实际生效率监控 / F2灰态措辞精确化 / +原型发现(展示形态结果弹窗vs toast)

## Phase 2.5 (prototype)

- 路径 A/B 真实渲染成功（C 端真实 build-web 应用真渲染，非手写）
- 产出 4 图 + 4 同名 html 存证：01兑换入口/02二次确认/03风控命中拦截(核心)/04轻提示变体
- 关键发现：现状异业虚拟类兑换失败真实展示位=结果弹窗（非浮层轻提示）→ 反馈进 PRD [研发]项

## Phase 3 (deliver)

| 项 | 结果 |
|----|------|
| final.md 行数 | 232 |
| §3A | 3 功能点对应 + 引 4 张真图 png（各配同名 html）|
| Word 双版 | final.docx，4 图全嵌 word/media |
| completeness-checker | **通过**（F/G/H/I 四维无阻塞；G维风险闭环7条全存活；1条I维幂等只读WARNING已补）|
| language-compliance | 首轮不通过→清洗 A/B/C 档技术术语（plusPointTransaction/demandId/build-web/熔断/双写/fail-closed/QPS/限速器等）后达标；D档域术语(链路/透传)按 skill 不阻断保留 |

- 交付版：`deliver/final.md` + `deliver/final.docx`（Word 含嵌入原型图）
- 全流程仅问 PM 1 次（风控范围）；其余 D1~D8 代拍留痕 + 三方非阻塞项带入待确认
