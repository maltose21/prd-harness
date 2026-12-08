# C 端 · 结算页 / 提交兑换申请（Settlement）页面信息架构

> 2026-07-15 建立 · 来源三角：真实渲染截图 `docs/prototypes/real-client/05-结算页.png`（⚠️ 该图 mock 未对齐，渲染为空态；自 2026-12-08 起仅作历史版本证据，提交签名、身份参数与成功分流变更待重截）[from:真实渲染·历史版本] ｜ 组件源码 `~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Settlement/`（`index.js` 分发 + `SepSettlement.js` 纯积分 + `ErpSettlement.js` 混合支付/自营 + `components/submitExchange.js`）[from:前端代码] ｜ 接口清单 `service/api.js`
> 用业务语言描述"用户看到什么、能点什么、跳哪"，不写 RN 组件名。functionId 是事实可写。
> 归属：C 端（用户侧）= jd-sep **web-client**（BFF，移动端 375 宽）[arch:jd-sep]。**成功契约 = `res.success===true && res.errorCode===1000`**。

---

## 页面定位

用户从商详点"立即兑换"（实物类）后进入的**下单确认页**：确认收货地址、核对商品与所需积分/金额、提交兑换。是扣积分建单的关键写操作入口。

进入必带参数：`businessType`、`activityId`、`skuId`。可选：`businessGroup`、`addressId`（指定地址）、`cardNo`、`exchangeTicket`（抽签号）、`sourceCode`。

### 关键分流：一页两模板（按支付方式）

进页先调商详接口拿 `payType`，`Settlement/index.js` 据此渲染两套模板之一：

| payType | 模板 | 适用 |
|---------|------|------|
| 1 = 纯积分支付 | **SepSettlement**（前端本地组装楼层）| 品牌/店铺会员积分兑换等 |
| 2 = 混合支付 | **ErpSettlement**（后端返回楼层数据）| 京东自营实物、加价购、PLUS 权益包、京豆通、0 元单等 |

下面分两套描述。

---

## 模板 A：纯积分（SepSettlement）信息架构

### 区块 1 — 顶部提示条（有地址且非自提才显示）

- 有地址+配送："收货地址为商家配送订单所需"
- 自提(deliveryMode=2)："该商品为自提商品，请前往指定门店/地址领取"（万家显示"门店"）

### 区块 2 — 收货地址楼层（虚拟品卡 exchangeWareType=8、门店活动 activityType=3 时不显示）

| 态 | 展示 | 点击 |
|----|------|------|
| 有地址 | 收件人姓名、手机号、完整地址（均解密显示）+ 右箭头 | → 地址列表页换地址 |
| 无地址 | "新增收货地址" | → 新增地址页 |

### 区块 3 — 商品信息楼层

商品图、名称（2 行）、价格（混合支付显示 `¥金额+积分`）、数量 `X1`。
虚拟品卡/虚拟商品(exchangeWareType ∈ {8,15})额外展示：品牌名称（万家为"门店名称"）、可用积分、所需积分、**手机号输入**（点"添加"展开输入框，收虚拟品卡发放号码）。

### 区块 4 — 其他信息楼层

| 项 | 显示条件 | 内容 |
|----|---------|------|
| 品牌名称/门店名称 | 非虚拟品卡且非门店活动 | `brandName` |
| 自提地点 | 门店活动+自提 | "请选择门店 >"，点击弹门店列表 |
| 可用{积分名称} | 非虚拟品卡 | 用户积分余额 |
| 支付{积分名称} | 虚拟品卡/虚拟商品 | 所需积分（红色）|
| 支付金额 | 混合支付 payType=2 | `¥payAmountStr`（红色）|
| {积分名称} | 非虚拟品卡 | 所需积分 |
| 运费 | 恒显示 | 自提"自提免运费"，否则"免运费" |

### 区块 5 — 活动规则

有 `ruleDesc` 时展示活动规则块。

### 区块 6 — 底部提交区（页面固定；虚拟品卡=8 走独立右对齐按钮）

- 左：合计。混合支付显示 `¥金额` +"扣减 {积分}"两行；纯积分显示 `积分 积分名称`。
- 右：提交按钮，4 态文案：`商品已下架`(status=2) / `活动已结束`(activityStatus=2) / `已兑完`(exchangeQty≤0) / **提交订单**（默认）。无地址且非自提时按钮置灰。
- 提交前校验：门店活动未选门店 → toast"请选择门店"；虚拟品卡校验手机号格式。
- 校验通过 → 弹二次确认框（submitExchange）→ 调 `SEP_EXCHANGE_SUBMIT`（`orderType=2`）。

### 模板 A 提交结果：兑换更多（2026-12-08 源码增量）

- **F-C-05**：读取并 decode returnUrl，提单成功点「兑换更多」优先回跳该地址；本项不扩展为所有商详入口。旧结算截图不包含该新分支，标历史并待重截。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `965912e` `jsbundles/JDReactSEP/pages/Settlement/SepSettlement.js:84-97,1075-1080`；`jsbundles/JDReactSEP/components/submitExchange.js:324-331`]

---

## 模板 B：混合支付/自营（ErpSettlement）信息架构

> 与 A 最大区别：楼层数据由后端下单信息接口 `SEP_BALANCE_CURRENT_ORDER` 返回（addressFloor/vendorProductFloor/feeListFloor/submitOrderFloor/other 五楼层），前端只渲染。

### 区块 1 — 顶部提示条

固定："收货地址为商家配送订单所需"。

### 区块 2 — 收货地址楼层

同 A：有地址显示姓名/手机/地址（解密）；无地址显示"新增收货地址"。点击进地址列表/新增。地址来自 `addressFloor`。

### 区块 3 — 商品信息楼层

来自 `vendorProductFloor`：商品图、名称、价格（`¥金额 + 积分`；0 元单 zeroOrder=2 不显示金额；营销 activityType=6 不显示积分）、数量。

### 区块 4 — 费用楼层

来自 `feeListFloor.messageList`：逐条"标签：值"（如运费、PLUS 减免运费——带 "i" 提示图标点开遮罩说明）。优惠券楼层代码存在但已注释（当前不展示）。

### 区块 5 — 底部提交区

- 左：合计 `¥realPayMoneyStr [+ realPayPoint 积分名称]`；0 元单只显示积分。
- 右：提交按钮，同 4 态文案 + 无地址/自提置灰逻辑。

### ErpSettlement 提交链路（多重前置校验 + 分支）

1. 无地址 → toast"请选择地址"；优惠后金额≤0（非 0 元单）→ toast"当前优惠金额超过兑换金额"。
2. **PLUS 店(7007/5901)** → 先弹二次确认框（显示"将使用 X 积分兑换 / 当前剩余 Y 积分"）。
3. 京东自营实物(exchangeWareType=3) 或 中国移动权益 → 先调 `SEP_EXCHANGE_VALIDATE_ADDRESS` 校验地址（无货/不可配送弹"请更换地址"）；中国移动还需 `SEP_QUERY_USER_PHONE` 拉手机号 + 短信验证码弹窗（`SEP_CHINA_MOBILE_OUT_SMS_AUTH` 发码，60s 倒计时）。
4. 校验通过 → 调 `SEP_EXCHANGE_SUBMIT`（`orderType=1`）。

### ErpSettlement 提交结果分流

| 结果 | 处理 |
|------|------|
| 成功(1000) + 返回 `payReturnUrl`（非 0 元单）| 订单上报后跳收银台 `gotoPay` |
| 成功 + 0 元单(zeroOrder=2)| **F-C-06（2026-12-08 源码）**：returnUrl 优先；补 exchangeScore/linePrice/categoryId/provinceId/cityId/orderId/skuId/exchangeId/exchangeTime，已有同名参数不覆盖；无 returnUrl 时 PLUS 成功页也补齐这些参数 [from:前端代码 jdreact-jsbundle-JDReactSEP @ `0639686` `jsbundles/JDReactSEP/pages/Settlement/ErpSettlement.js:990-1001,1205-1271`] |
| 未实名(3053)| 弹实名认证弹窗 |
| 家政/库存/车权益(8202/8203/8023/7015)| 弹拦截说明弹窗（DomesticDia）|
| 人群包限制(1062)| 结果弹窗显示 errorTitle |
| 排队(3056)| "活动火爆，正在排队" |
| 其他失败 | 结果弹窗；已扣积分(`hasConsumeScore`)提示"已扣减的{积分}预计在 30 分钟内退回" |

结果弹窗按钮（0 元单/失败）：我知道了 / 查看订单 / 兑换更多。

---

## 后端能力关联（页面 → BFF → web-soa）

| 用户操作 / 区块 | 后端能力 | functionId | 落点 |
|---------|---------|-----------|------|
| 进页 → 商详（拿 payType 分流 A/B）| 商详查询 | `SEP_ACTIVITY_WARE_DETAIL` | web-client BFF → web-soa |
| 进页 → 积分名称+余额 | 积分名称/余额 | `SEP_USER_SCORE_NAME_QUERY` | BFF → web-soa →（积分底座）|
| 进页 → 页面切量开关 | 页面配置 | `SEP_PAGE_RATIO` | BFF |
| 地址楼层（模板 A）→ 默认地址 | 地址列表查询 | `SEP_USER_ADDRESS_QUERY` | BFF → web-soa |
| 下单信息五楼层（模板 B）| 下单信息 | `SEP_BALANCE_CURRENT_ORDER` | BFF → web-soa（带签名；URL 拼 `scval=businessType`）|
| 地址校验（自营实物）| 地址可达校验 | `SEP_EXCHANGE_VALIDATE_ADDRESS` | BFF → web-soa |
| 家政区域校验 | 区域校验 | `SEP_VALIDATE_AREA_HOUSEKEEPING` | BFF → web-soa |
| 中国移动取手机号 | 手机号查询 | `SEP_QUERY_USER_PHONE` | BFF → web-soa |
| 中国移动发验证码 | 短信验证 | `SEP_CHINA_MOBILE_OUT_SMS_AUTH` | BFF → web-soa |
| 门店活动选门店 | 门店列表 | `SEP_COUNTER_AVAILABLE_COUNTER` | BFF → web-soa |
| 优惠券列表（模板 B，当前注释）| 优惠券列表 | `SEP_BALANCE_GET_COUPON_LIST` | BFF → web-soa |
| 选/取消优惠券（当前注释）| 优惠券选择 | `SEP_BALANCE_USE_OR_CANCEL_COUPON` | BFF → web-soa |
| **提交订单（核心写操作）** | 提交兑换单 | `SEP_EXCHANGE_SUBMIT` | BFF → web-soa 兑换提交（扣积分/占库存/建单）|
| 成功后取订单号上报/跳收银台 | 订单详情 | `SEP_EXCHANGE_DETAIL` | BFF → web-soa |
| "兑换更多"跳转链接 | 运营配置链接 | `SEP_EXCHANGE_MORE_URL` | BFF |

> [接口机制] `SEP_EXCHANGE_SUBMIT` 与 `SEP_BALANCE_CURRENT_ORDER` 带前端签名，且 URL 额外拼 `scval=businessType`（规则业务标识）。提单参数含幂等 `uuid`、`stockType`（库存类型）、`activityWareId` 等，模板 A/B 各自组装。
> **F-C-03（2026-12-08 源码）**：`SEP_EXCHANGE_SUBMIT` 的 needReinForce=true，提单生成 h5st，保留 scval=businessType；运行时网关未验证。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `878bc54` `jsbundles/JDReactSEP/service/api.js:26-30`；`jsbundles/JDReactSEP/service/index.js:52-65`]
> **F-C-04（2026-12-08 源码）**：sepCJSToken 同步写 localStorage；读取优先 localStorage，缺失回退 `3AB9D23F7A4B3CSS` 再回退原 cookie；表单 URL 参数补 `x-api-eid-token`。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `664bee5`,`f2d6644`,`4c59e8f` `jsbundles/JDReactSEP/utils/index.js:489-503`；`jsbundles/JDReactSEP/service/index.js:82-100`；`web/index.tpl.vm:338-345`]
> ⚠️[待补] BFF → web-soa 侧 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实。

---

## 三角验证状态

- **源码 + functionId 确认（三方两一致）**：全部区块/两模板分流/提交链路/结果弹窗/接口 —— 组件源码（index.js + SepSettlement.js + ErpSettlement.js + submitExchange.js）+ `service/api.js` 印证。
- ⚠️ **截图证据缺失**：`05-结算页.png` 因 mock 数据未对齐（进页商详/下单信息接口未返有效数据），渲染为空态（12KB 空白图），未能证页面实际长相。路由与结构由源码确认存在，视觉呈现待对齐 mock 补验。
- ⚠️[待补]：运行时真实楼层数据；web-soa provider 方法名。
