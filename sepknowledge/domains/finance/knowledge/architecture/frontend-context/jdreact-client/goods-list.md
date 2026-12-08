# C 端 · 商品列表（GoodsList / AllGoodsList）页面信息架构

> 2026-07-15 建立 · 来源三角：真实渲染截图 `docs/prototypes/real-client/02-商品列表.png`（⚠️ 该图 mock 数据未对齐，渲染为空态；自 2026-12-08 起仅作历史版本证据，页面切量变更待重截）[from:真实渲染·历史版本] ｜ 组件源码 `~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/AllGoodsList/index.js`（+ `components/GoodListItem.js`、`components/GoodListTop.js`）[from:前端代码] ｜ 接口清单 `service/api.js`
> 用业务语言描述"用户看到什么、能点什么、跳哪"，不写 RN 组件名。functionId 是事实可写。
> 归属：C 端（用户侧）= jd-sep **web-client**（BFF，移动端 375 宽）[arch:jd-sep]。**成功契约 = `res.success===true && res.errorCode===1000`**。

---

## 页面定位

用户进入某店铺/业务方的**积分兑换商品列表页**（品牌好物货架）：顶部展示可用积分与兑换记录入口，中部一排筛选/排序，下面是商品卡片瀑布流（上拉加载更多）。点某商品的"兑换"进商详。是列表→详情→结算转化漏斗的第一环。

进入必带参数：`businessGroup`（业务组）、`shopId`（即 outerBusinessType，外部业务标识）。可选：`activityId`、`preview`/`previewActivityId`（预览态）、`cardNo`（华冠卡号）、`sourceCode`。

---

## 区块化信息架构（移动端，从上到下）

### 区块 1 — 筛选/排序栏（顶部横排 5 项）

| 项 | 控件 | 行为 | 数据 |
|----|------|------|------|
| 综合 | 文字 | 默认排序（sortType=8），重复点无效 | — |
| 积分（名称动态）| 文字+上下箭头 | 点击切升/降序（enumData `[3,2]`）| 文案随 `userScoreName` 变（如"京豆"）|
| 价格 | 文字+上下箭头 | 切升/降序（`[5,4]`）| — |
| 销量 | 文字+上下箭头 | 切升/降序（`[7,6]`）| — |
| 可兑商品 | 图标+文字 | 开关：只看当前积分兑得起的（传 `maxScore=用户积分`）| `isCanExchange` |

> 切换任一排序/筛选立即重拉列表（回到第 1 页）。

### 区块 2 — 顶部信息卡（GoodListTop，会员/非会员两态）

| 态 | 展示 | 可点 |
|----|------|------|
| 会员态（isMember）| 左：品牌好物标题 + "可用{积分名称}：{余额}"；右："兑换记录"按钮 | 点余额区 → 积分明细页；点兑换记录 → 订单列表页 |
| 非会员态 | 左："加入店铺会员，享{积分}兑好礼"；右："立即入会"按钮 | 点立即入会 → 跳会员申请 URL（外部）|

伊藤店铺(businessGroup=2025)额外在列表上方显示店铺名称。

### 区块 3 — 商品卡片列表（GoodListItem，上拉加载更多）

单卡片（常规商品）字段：

| 字段 | 展示 | 来源 |
|------|------|------|
| 活动时间 | "活动时间:{起}-{止}"，1 行 | `startTimeStr`/`endTimeStr` |
| 生日限兑角标 | 有 `useBirthdayExchange` 时显示 | `useBirthdayExchange` |
| 商品图 | 左侧方图 | `wareMainImg` |
| 商品名称 | 1 行截断 | `wareShowName` |
| 剩余数量 | "剩余：{数量}件" | `exchangeQty` |
| 价格 | "{积分} {积分名称}"；混合支付(payType=2)追加 "+¥{金额}"；营销活动(activityType=6)不显示积分 | `exchangeScore`/`payAmountStr` |
| 兑换按钮 | 积分够→红色"兑换"；不够→灰色"{积分名称}不足"（两者都可点，均进商详）| 对比 `userScore` vs `exchangeScore` |

优惠券商品（exchangeWareType=2）卡片改为券样式：券面额/门槛（停车券 couponCategory=16 显示 `discountTxt`）。

**空态**：无商品时显示缺省图（未登录 errorCode=9995 显示"无用户"图，否则"无商品"图）。

### 区块 4 — 加载更多提示（列表底部）

"加载中～" / 全部加载完显示"没有啦～"。

---

## 跳转关系

| 用户操作 | 目标页 | 携带参数 |
|---------|-------|---------|
| 点商品"兑换" | 商品详情 ProductDetail | businessType/activityId/skuId + businessGroup/shopId（+cardNo/sourceCode）；切量开关决定跳新版 H5 或老路由 |
| 点"可用积分/余额" | 积分明细 ScoreList | 透传 props + businessType |
| 点"兑换记录" | 订单列表 OrderList | 透传 props + businessType |
| 点"立即入会" | 会员申请页（外部 URL）| memberApplyUrl |

> **F-C-01 页面切量订正（2026-12-08 源码）**：商品列表不再误读 OrderDetail 作为订单列表切量，改读 OrderList；「兑换记录」跳新版订单列表由正确字段控制。这是源码事实，未做新版渲染或运行时接口验证。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `bd52d26` `jsbundles/JDReactSEP/pages/AllGoodsList/index.js:215-227,380-390`]

---

## 后端能力关联（页面 → BFF → web-soa）

| 用户操作 / 区块 | 后端能力 | functionId | 落点 |
|---------|---------|-----------|------|
| 进页/筛选/排序/加载更多 → 商品列表 | 活动商品列表查询 | `SEP_ACTIVITY_WARE_LIST` | web-client BFF → web-soa（带签名 h5st，返回 `{businessInfo,data,totalCount,isMember,memberApplyUrl,wetherLogin}`）|
| 进页 → 可用积分余额 | 积分余额查询 | `SEP_USER_SCORE_QUERY` | BFF → web-soa →（积分底座）|
| 进页 → 积分名称 | 积分名称查询 | `SEP_USER_SCORE_NAME_QUERY` | BFF → web-soa |
| 列表接口失败兜底 → 店铺信息 | 店铺信息查询 | `SEP_GET_BUSINESS_INFO` | BFF → web-soa |
| 进页 → 页面切量开关（商详/积分明细/订单跳新版）| 页面配置 | `SEP_PAGE_RATIO` | BFF |

> [接口机制] `SEP_ACTIVITY_WARE_LIST` 带前端签名（needReinForce）。列表分页由前端维护 `page/pageSize=10`，`maxScore` 仅"可兑商品"开关开启时传用户积分。
> ⚠️[待补] BFF → web-soa 侧 JSF provider 方法名可用 codegraph 核实。

---

## 三角验证状态

- **源码 + functionId 确认（三方两一致）**：全部区块字段/控件/跳转/接口 —— 组件源码 + `service/api.js` 印证。
- ⚠️ **截图证据缺失**：`02-商品列表.png` 因 mock 数据未对齐列表接口，渲染为空态（12KB 空白图），未能证页面实际长相。页面路由与结构由源码确认存在，但视觉呈现待用对齐 mock 的截图补验。
- ⚠️[待补]：运行时真实商品数据；web-soa provider 方法名。
