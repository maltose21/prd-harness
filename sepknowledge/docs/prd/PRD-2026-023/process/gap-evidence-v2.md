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
