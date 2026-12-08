# C 端 · 商品详情（ProductDetail）页面信息架构

> 2026-07-15 建立 · 来源三角：真实渲染截图 `docs/prototypes/real-client/01-商品详情.png`（自 2026-12-08 起仅作历史版本证据；切量、提单签名与身份参数变更待重截）[from:真实渲染·历史版本] ｜ 组件源码 `~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/ProductDetail/index.js`（+ `components/SubmitButton.js`、`components/submitExchange.js`）[from:前端代码] ｜ 接口清单 `service/api.js` + `/tmp/client-api/functionids.txt`
> 用业务语言描述"用户看到什么、能点什么、跳哪"，不写 RN 组件名（核心原则 #2）。functionId 是事实可写。
> 归属：C 端（用户侧）= jd-sep **web-client**（BFF，移动端 375 宽）[arch:jd-sep]。接口经统一网关按 body `functionId` 区分。**成功契约 = `res.success===true && res.errorCode===1000`**（不是 0）。

---

## 页面定位

用户在京东 APP 内点开某个积分兑换商品后看到的**兑换转化核心页**：展示商品图、价格（纯积分 或 积分+现金）、活动倒计时、规则说明、图文详情，底部一个"立即兑换"按钮。点击后按商品类型分流——虚拟类当页弹二次确认直接提单，实物类跳结算页。

进入页面必带参数：`businessType`（业务类型）、`skuId`（商品）、`activityId`（活动）。可选：`businessGroup`（业务组，决定万家/华冠/伊藤/PLUS/京豆通等个性化）、`preview`（预览态）、`cardNo`（华冠卡号）、`sourceCode`（下单来源渠道）。

---

## 区块化信息架构（移动端，从上到下）

### 区块 1 — 顶部商品图区（按商品类型三选一）

| 商品类型（exchangeWareType） | 展示形态 | 字段 |
|------|------|------|
| 实物/常规（默认） | 轮播图（多图、自动播放、循环，底部圆点指示）| `wareImgList`（截图可见 3 个圆点）|
| 优惠券（=2）| 券样式卡片，无轮播 | 券面额/门槛描述（`discountValue`/`conditionTips`）、券名称、有效期（`periodValidity`）；停车券(couponCategory=16)显示 `discountTxt`；折扣券(couponUseCondition=2)显示券类型描述 |
| 超市卡红包（=23）| 红包卡片，无轮播 | 红包图、名称、有效期、红包金额 |

### 区块 2 — 商品信息区

| 字段 | 控件/规则 | 数据来源 |
|------|------|------|
| 商品名称 | 文本，最多 2 行 | `wareShowName` |
| 价格 | `[¥现金 +] 积分数 积分名称`。混合支付(payType=2)先显示 `¥payAmountStr +`；营销活动(activityType=6)不显示积分 | `payAmountStr`/`exchangeScore`/`userScoreName` |
| 积分名称 | 动态（"积分"/"京豆"等），全页文案里"积分"二字都按它替换 | `SEP_USER_SCORE_NAME_QUERY` 返回 `scoreName` |
| 生日限兑标签 | 有 `useBirthdayExchange` 时显示"生日限兑"角标 | `useBirthdayExchange` |
| 划线价 | linePriceType=1 显示积分划线价、=2 显示现金划线价（删除线）| `linePrice`/`linePriceType` |
| 会员等级价 | 伊藤(businessGroup=2025)：列各会员等级对应积分 | `enableMemberLevel`/`memberLevelScore`/`memberLevelInfoMap` |
| 倒计时 | 文案"距本场开始/距本场结束/活动已结束"+ 天数；剩 ≤1 天显示时分秒倒计时（归零自动刷新商详）。华冠(2076)不显示；京豆通(5901)靠右且不显示倒计时 | `startTime`/`endTime`/`currentDate`/`activityStatus` |

> 截图印证：可见"积分""距本场结束""商品详情""立即兑换"红按钮及轮播圆点，即区块 1 实物态 + 区块 2 + 区块 4 + 区块 5 的默认渲染态。

### 区块 3 — 规则/说明区（各项有数据才显示）

| 项 | 触发条件 | 内容 |
|----|---------|------|
| 积分描述 | 青绿计划(businessGroup=2024) | 积分类型说明 |
| 查看可核销地点 | 门店活动(activityType=3)+自提(deliveryMode=2) | 点击弹门店列表（`SEP_COUNTER_AVAILABLE_COUNTER`）|
| 核销时间 | 有 `writeOffStartTimeStr`/`writeOffEndTimeStr` | 起止时间 |
| 活动规则 | 有 `ruleDesc` | 规则正文（最多 10 行）|
| 使用提示 | 有 `showTips` 且 `useTips`≠"无" | 提示正文 |

### 区块 4 — 商品详情区

富文本图文详情（非优惠券且有 `wareDesc` 才显示）。截图可见"商品详情"标题。

### 区块 5 — 底部操作区（页面固定）

- **商家活动提示条**："该兑换活动为商家设置，与京东无关"（仅品牌卡包(2)/万家精心挑好货(3)/店铺会员(5)业务组，且非 erp/非加价购活动时显示）。
- **立即兑换按钮** — 15 种状态文案，按下表优先级从上往下命中第一条：

| # | 命中条件 | 按钮文案 | 可点 |
|---|---------|---------|------|
| 1 | `inExchangeTime===false` | 未到兑换时间 | 否 |
| 2 | 未登录 | 立即兑换 | 是（点击触发登录）|
| 3 | 有开通会员链接 `memberApplyUrl` | 立即开通会员 | 是 |
| 4 | 商品下架 `status===2` | 商品已下架 | 否 |
| 5 | PLUS 店(7007/5901)非 PLUS 用户 | 仅PLUS用户可以兑换 | 否 |
| 6 | 活动已结束 | 已结束 | 否 |
| 7 | 尚未开始 | 尚未开始 | 否 |
| 8 | `exchangeQty<=0` | 已兑完 | 否 |
| 9 | 无兑换资格 `scopeCanExchange=false` | 暂无兑换资格 | 否 |
| 10 | 积分不足（余额<所需 且 needCheckUserScore）| {积分名称}不足 | 否 |
| 11 | 等级不足 `memLevelCanExchange=false` | 等级不足 | 否 |
| 12 | 可兑次数超限 `exchangeAllowed=false` | 可兑换次数已超限 | 否 |
| 13 | `birthdayExchangeType===0` | 未查到生日信息 | 否 |
| 14 | `birthdayExchangeType===1` | 未到生日时间 | 否 |
| 15 | 活动未就绪 `promotionStatus≠1` | 活动尚未就绪，请稍后再试 | 否 |
| — | 默认 | 立即兑换 | 是 |

### 点击"立即兑换"后的分流（toSettlement）

1. 需实名认证（`scopeCanExchange` 且有 `realNameVerificationReturnUrl`）→ 弹实名认证弹窗。
2. 外部用户(userType=2)未登录 → 提示"用户未登录"；内部用户未登录 → 拉起京东登录。
3. 有开通会员链接 → 跳会员中心（外部 URL）。
4. **虚拟类**（exchangeWareType ∈ {2,15,16,17,23,24,25,26,27,28,29,30} 或 自提 deliveryMode=2，且 activityType≠3）→ **当页弹二次确认框直接提单**，不跳结算页。
5. **实物类** → 跳结算页（切量开关 `isNewVersionOfSettlement` 决定跳新版 H5 还是老 RN 路由）。

> **F-C-02 页面配置（2026-12-08 源码）**：商详从 SEP_PAGE_RATIO 读取 OrderDetail 并传给当页提单组件，与 Settlement 切量并列；提单后的订单详情切量不再缺少该注入。仅为源码事实，未验证运行时配置值。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `77b2ea6` `jsbundles/JDReactSEP/pages/ProductDetail/index.js:119-130,1164-1169`]

### 当页二次确认提单（虚拟类专用，SubmitExchange）

- 确认框文案："确定要消耗 {积分}兑换吗"（混合支付显示 `¥金额 + 积分`）。
- 确认 → 调 `SEP_EXCHANGE_SUBMIT`（`orderType=2`）。
- 成功(errorCode=1000)且返回 `payReturnUrl` → 跳收银台；否则弹结果弹窗（成功/失败）。失败且已扣减积分（`hasConsumeScore`）提示："已扣减的{积分}预计在 30 分钟内退回"。结果弹窗按钮：查看订单 / 兑换更多（店铺会员、微信小程序、华冠有差异）。
- **F-C-05 边界指针**：2026-12-08 的 returnUrl 优先回跳只确认在纯积分结算模板的提单成功「兑换更多」链路，不扩展为本商详所有「兑换更多」入口；具体见 `settlement.md`。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `965912e` `jsbundles/JDReactSEP/pages/Settlement/SepSettlement.js:84-97,1075-1080`；`jsbundles/JDReactSEP/components/submitExchange.js:324-331`]

---

## 后端能力关联（页面 → BFF → web-soa）

| 用户操作 / 区块 | 后端能力 | functionId | 落点 |
|---------|---------|-----------|------|
| 进详情页 → 商品+活动信息+是否登录 | 商详查询 | `SEP_ACTIVITY_WARE_DETAIL` | web-client BFF → web-soa（带签名 h5st）|
| 进详情页 → 积分名称+余额+是否 PLUS | 积分名称/余额 | `SEP_USER_SCORE_NAME_QUERY` | BFF → web-soa →（积分底座）|
| 进详情页 → 页面切量开关 | 页面配置 | `SEP_PAGE_RATIO` | BFF |
| 登录后 → 兑换次数限制校验 | 限购校验(LIM) | `SEP_EXCHANGE_LIMIT` | BFF → web-soa |
| 查看可核销地点 | 门店列表 | `SEP_COUNTER_AVAILABLE_COUNTER` | BFF → web-soa |
| 立即兑换（虚拟类当页提单）| 提交兑换单 | `SEP_EXCHANGE_SUBMIT` | BFF → web-soa 兑换提交（扣积分/占库存/建单）|
| 兑换成功后"兑换更多"跳转 | 运营配置链接 | `SEP_EXCHANGE_MORE_URL` | BFF |
| 立即兑换（实物类）| —（前端跳结算页）| — | 跳 `Settlement` 页，见 settlement.md |

> [接口机制] 所有请求 POST 到统一网关，`functionId` 放在 body 区分能力（`service/index.js` httpRequest）。商详/列表/下单信息接口带前端签名（needReinForce）。`SEP_EXCHANGE_SUBMIT` 额外在 URL 拼 `scval=businessType` 作规则业务标识。
> **F-C-03（2026-12-08 源码）**：`SEP_EXCHANGE_SUBMIT` 设置 needReinForce=true，提单与商详一样生成 h5st，仍保留 scval=businessType；运行时网关未验证。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `878bc54` `jsbundles/JDReactSEP/service/api.js:26-30`；`jsbundles/JDReactSEP/service/index.js:52-65`]
> **F-C-04（2026-12-08 源码）**：sepCJSToken 同步写 localStorage；读取优先 localStorage，缺失回退 `3AB9D23F7A4B3CSS` 再回退原 cookie；表单 URL 参数补 `x-api-eid-token`。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `664bee5`,`f2d6644`,`4c59e8f` `jsbundles/JDReactSEP/utils/index.js:489-503`；`jsbundles/JDReactSEP/service/index.js:82-100`；`web/index.tpl.vm:338-345`]
> ⚠️[待补] BFF → web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实。

---

## 三角验证状态

- **[已确认]（三方一致）**：区块 1 实物轮播态、区块 2 价格/积分/倒计时、区块 4 商品详情、区块 5 立即兑换按钮 —— 截图 `01-商品详情.png` 渲染成功可见，源码 + functionId 印证。
- **源码 + functionId 确认（截图为默认态未展示该分支）**：优惠券/超市卡红包变体、会员等级价、15 态按钮的非默认文案、虚拟类当页提单弹窗。均为条件渲染，默认截图态未触发，不影响事实可靠性。
- ⚠️[待补]：各字段的运行时真实取值（截图使用 mock 数据）；web-soa provider 方法名。
