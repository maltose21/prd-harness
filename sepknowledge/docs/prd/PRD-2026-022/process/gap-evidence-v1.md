# PRD-2026-022 gap 证据（v1）— raw 代码锚点

> 供 extract-reviewer 阶段2 查证。extract/v{N}.md 只写业务语言，本文件承载 file:line。
> 取证方式：后端仓（jd-sep / fin-point-mall）走 `git show/grep origin/release`（release 分支）；前端仓 fed.shop-brand **无 release 分支，走 master**。
> 取证 subagent：a0bef967d1baab496（2026-09-13）；extract-reviewer 独立复核：af064955b10b4d7c6（关键断言全部实证通过）。

---

## GE-1-1 商品模式字段 + 权威枚举（含 code=6 已存在）

- **需求点**：R1（异业商品模式新增「京东pin-openId」）
- **原始证据**：
  - 前端字段：`fed.shop-brand:src/views/sepGoodManage/createGoods/components/create-goods-self.vue:36-50` — 表单项 label="商品模式"、`prop="plusCooperatorSkuType"`、`v-if=[29].includes(exchangeWareType)`（仅类型 29 PLUS异业展示）。
  - 前端下拉当前值：同文件 `:371-374` `plusCooperatorSkuTypeOptions` 数组，**当前 release 仅 2 项**：`{label:'京东pin-京东pin',value:2}`、`{label:'京东pin-手机号',value:7}`。（⚠️ 与截图"3 个值"有出入——截图含"手机号-手机号"，release 源码无，属线上配置/历史版本差异，见 §未决）
  - 前端枚举注释（全量）：同文件 `:369` — `// 1手机号-手机号、2京东pin-京东pin、3openId-openId、4QQ号-QQ号、5微信号-微信号、6京东pin-openId、7京东pin-手机号、8手机号-京东pin`
  - **★后端权威枚举（8 值全清单）**：`jd-sep:jd-sep-domain/src/main/java/com/jd/sep/domain/enums/PlusCooperatorAccountTypeEnum.java:12-49` — 构造器 `(code, inputAccountType, realAccountType)`：
    - `MOBILE_TO_MOBILE(1,"手机号","手机号")`
    - `PIN_TO_PIN(2,"京东pin","京东pin")`
    - `OPENID_TO_OPENID(3,"openId","openId")`
    - `QQ_TO_QQ(4,"QQ号","QQ号")`
    - `WECHAT_TO_WECHAT(5,"微信号","微信号")`
    - **`PIN_TO_OPENID(6,"京东pin","openId")`** ← 需求要新增的组合，枚举里已存在
    - `PIN_TO_MOBILE(7,"京东pin","手机号")`
    - `MOBILE_TO_PIN(8,"手机号","京东pin")`
- **业务翻译**：「商品模式」= 一个整数编码字段，语义是「入参账号类型–下发给 PLUS 系统的真实账号类型」组合。「京东pin-openId」= code=6，后端早已定义。积分商城把此账号类型传给 PLUS 系统（`com.jd.go.plus.cooperator.sdk`），由 PLUS 侧做 pin↔openId 转化并对接异业(英雄联盟)——**积分商城只跟 PLUS 交互，不直连异业**。
- **覆盖判断**：只需配置（前端加一个已定义的枚举选项）。深查铁律：查全 8 值，等价物 unionId 仅出现在微信支付无关字段，异业侧 openId 就是 3/6。

## GE-1-2 「接口不变」证据链（整数透传，无白名单校验）

- **需求点**：R1
- **原始证据**：
  1. 前端保存：`create-goods-self.vue:594-598` — 类型 29 时 `extParam: { plusCooperatorSkuType }`，POST `ware/add`（`src/api/index.js:72`）。
  2. 后端读取：`fin-point-mall:.../domain/rights/handler/impl/PlusCooperatorHandlerImpl.java:96-98` — `int plusCooperatorSkuType = (int)extParam.get("plusCooperatorSkuType")`。`extParam` 是 `Map<String,Object>`（`WareCustom.java:121`），无字段级校验。
  3. 透传 SDK：`fin-point-mall:.../right/gateway/impl/PlusCooperatorGatewayImpl.java:253` — `req.setAccountType(param.getPlusCooperatorSkuType())`；`accountType` 是 `Integer`（`ExchangePlusCooperatorParam.java:40`），SDK `GoForeignOpenUserReq.accountType` 也是整数。
  4. **无白名单拦截**：grep 确认代码从未调 `PlusCooperatorAccountTypeEnum.getByCode()` 校验（该枚举仅自身引用，纯参考枚举）。传 6 也原样透传。
  5. 取消链路同理：`PlusCooperatorHandlerImpl.java:115-116` `cancelParam.setAccountType(plusCooperatorSkuType)`。
- **业务翻译**：账号类型编码在整条兑换/取消链路是整数透传给 PLUS 系统 SDK（`com.jd.go.plus.cooperator.sdk`），无枚举白名单校验；新增选项后端零改动即可跑通。
- **覆盖判断**：完全支持（接口不变属实）。

## GE-1-3 扣分全链路用 pin，无 openid→pin 转换（"积分中台改动"无落点）

- **需求点**：R1 的边界确认（PM 已答：openId 只在下发侧用）
- **原始证据**：
  - 异业发放构造入参：`fin-point-mall:.../right/gateway/impl/PlusCooperatorGatewayImpl.java:243-257`（`buildForeignOpenUserReq`）— `req.setUserAccount(param.getUserPin())`（用户账号写死取 pin）、`req.setAccountType(...)`（类型透传）、`req.setPin(param.getUserPin())`。
  - 老架构同逻辑：`jd-sep:jd-sep-service/.../third/impl/PlusCooperatorServiceImpl.java:113-125` — 同样 `setUserAccount(userPin)`。
  - 扣分身份：`fin-point-mall:.../score/dataobject/PointBO.java:33` `userPin`、`PointGateway.java:29` `getUserPointBalance(shopId, pin, bizType)`、`DeductUserPointActionImpl.java:47`。全链路按 pin。
  - 提交入口：`fin-pointmall-app/.../ExchangeOrderCommandApiImpl.java:164` `param.setUserPin(requestParam.getUserPin())`。
  - 积分中台标识：`fin-pointmall-main/src/main/resources/spring-config-jsf-consumer.xml:23-25` 注释 `<!-- 积分中台jsf-京豆版 -->`，consumer `jingDouJingBeanJsfFacade`。
  - openid→pin 转换：全仓 grep `openid/openId/open_id`、`联合登录/授权登录/snsapi/convertOpenId/getPinByOpen` **在异业链路内零命中**（命中的都是微信支付 BodyParam.openId、优惠券 SendCouponInformationParam.openId 等无关字段）。
- **业务翻译**：积分商城全链路（提交/扣分/下发用户账号）都用京东pin。「京东pin-openId」的语义是"入参用 pin、下发给 PLUS 系统时传 openId 类型"，积分商城把账号类型传给 **PLUS 系统**（`com.jd.go.plus.cooperator.sdk`），**pin↔openId 的转化 + 对接异业(英雄联盟)由 PLUS 侧完成**，不在积分商城。积分商城只跟 PLUS 交互、不直连异业。因此"涉及积分中台改动"在代码里无落点——PM 确认后成立（openId 只在下发侧）。
- **覆盖判断**：完全支持（现状即满足，积分中台/扣分链路零改动）。

## GE-1-4 配置页归属 shop 商家后台，选项前端硬编码

- **需求点**：R1 落点
- **原始证据**：
  - publicPath：`fed.shop-brand:vue.config.js:14,19` `/sep/`，与截图 URL `sep.shop.jd.com/sep` 一致。
  - 页面链：`createCustomGood.vue:5,18,36` 内嵌 `<create-goods-self>`；下拉唯一定义在 `create-goods-self.vue:42-49`（`v-for` 遍历 `plusCooperatorSkuTypeOptions`）。
  - 硬编码：`plusCooperatorSkuTypeOptions` 是 `data()` 静态数组（`:371-374`），非接口拉取。
  - jd-sep man 端无此页：`git grep plusCooperatorSkuType/商品模式` 在 jd-sep 的 `*.vue/*.js` 零命中。
- **业务翻译**：「新增PLUS异业」配置页在 shop 商家后台，商品模式下拉是前端硬编码，新增选项前端改、后端不改。
- **覆盖判断**：只需配置（前端一处）。

## GE-1-5 伊藤不受影响

- **需求点**：R1 伊藤自查（铁律）
- **原始证据**：
  - 类型隔离：`fin-point-mall:.../enums/ExchangeWareTypeEnum.java:46` `GIFT(17,"伊藤商品")` vs `:59` `PLUS_COOPERATOR(29)`。
  - 处理器隔离：`RightsServiceImpl.java:47` `rightsHandlerFactory.getInstance(wareType)` 按类型分发；PLUS 走 `PlusCooperatorHandlerImpl`，GIFT 走独立分支。
  - 库存隔离：伊藤独立库存在 jd-sep 专用服务 `CIYServiceImpl`、`GiftCardServiceImpl`、`PreYtWareStockHandler`，与 PLUS异业无交集。
- **业务翻译**：改 PLUS异业(29)的商品模式下拉不触碰伊藤(17)的处理器与独立库存链路。
- **覆盖判断**：无影响（已自查）。

---

## 未决/存疑（供 reviewer 与 PM）

- **截图 3 值 vs release 2 值**：截图显示"京东pin-京东pin / 京东pin-手机号 / 手机号-手机号"3 项，release 前端源码 `plusCooperatorSkuTypeOptions` 当前仅 2 项（缺"手机号-手机号"）。可能线上有更新版本或环境差异。属研发核实项，不阻塞需求（新增的是"京东pin-openId"=6，与现有几项无冲突）。[研发]
