# C 端 · 订单列表（OrderList）页面信息架构

> 2026-07-15 建立 · 来源：`~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/OrderList/`
> 用业务语言描述"用户看到什么、能操作什么、跳哪"，不写 RN 组件名（延续核心原则 #2）。functionId 可写（是接口事实）。
> 归属：C 端（用户侧）= jd-sep web-client（BFF），移动端 375 宽，京东 APP 内 React Native / JDReact 渲染 [arch:jd-sep web-client]
> 三角验证：①真实渲染截图 `docs/prototypes/real-client/03-订单列表.png`（**当前为空态**：mock 无订单数据）②组件源码 `OrderList/index.js` ③functionId `SEP_EXCHANGE_ORDER_LIST` 等。空态[已确认]三方一致；列表项布局因截图为空态，仅源码+functionId 两方，标注见下。

---

## 页面定位

用户在京东 APP 内查看自己在**当前商家（business）下**的积分兑换记录列表。按 `businessType`（商家/业务方标识）拉取，一个商家一个列表——不同商家的兑换记录互不可见（空态文案即"在当前商家没有兑换过商品哦"）。是「兑换能力」面向用户侧的订单入口，向下承接订单详情、支付、取消。

进入参数：`businessType`（必需，缺失或为 `'0'` 时不加载列表、直接显示空态）。[from:前端代码 getListData]

---

## 移动端信息架构（自上而下）

### 空态（无兑换记录时）

整屏居中显示一张"空购物袋 + 在当前商家没有兑换过商品哦"的插画。**这是截图当前呈现的状态**。[from:真实渲染 03][from:前端代码 IMG_URL.LIST_NO_ORDER][已确认]

### 主体 — 订单卡片列表（有数据时，上拉分页加载）

竖向滚动的卡片流，每页 10 条，滑到底自动加载下一页；加载到底部显示"没有啦～"，否则显示"加载中～"。[from:前端代码 pageSize=10 / loadMoreData / loadMoreComponent]

每张**订单卡片**（自上而下）：

| 区域 | 展示内容 | 数据来源 | 备注 |
|------|---------|---------|------|
| 卡片头 | 兑换时间（年-月-日 时:分:秒）+ 订单状态文案 | `exchangeTime` / `status` | 状态"兑换中/待支付"为红色，其余为浅灰 [from:前端代码 getTextColor] |
| 卡片头（状态旁）| 核销状态后缀，如"(待核销)/(已核销)/(已过期)/(无法核销)" | `writeOffStatus` | 仅非"权益虚拟品卡(8)/虚拟商品(15)"类型展示 [from:前端代码 getWriteText] |
| 左侧 | 商品主图（优惠券类型无图时展示券面：金额/折扣/门槛文案）| `wareMainImg` / 券信息 `wareExtMap` | 优惠券=类型2，停车券 couponCategory=16 展示"小时/分钟/次/元" [from:前端代码 couponFormat] |
| 右侧上 | 商品名称（单行截断）| `wareShowName` | |
| 右侧中 | 价格：可含"￥现金金额 + 积分数额+积分名"| `payType`/`payAmountStr`/`exchangeScore`/积分名 | payType=2 表示"积分+现金"混付；`needOptScore=false` 时不展示积分 [from:前端代码] |
| 右侧下 | 操作按钮区（见下）| — | |

**订单状态枚举**（`status`，源码 `getOrderStatus`）：1 兑换中 / 2 兑换成功 / 3 兑换失败 / 4 兑换失败 / 5 取消中 / 6 已取消 / 7 待支付 / 8 兑换完成-核销过期 / 9 已发货。[from:前端代码 utils getOrderStatus]

### 卡片操作按钮区（条件展示）

| 按钮 | 出现条件 | 点击行为 |
|------|---------|---------|
| 支付 | 订单状态 = 7（待支付）| 取支付链接后跳京东收银台 [from:前端代码 goPay → SEP_EXCHANGE_GET_PAY_URL] |
| 取消订单 | `enableCancel` = true（后端下发，非前端计算）| 弹"是否取消当前兑换订单？"确认弹窗，确认后调取消接口 [from:前端代码 enableCancel / CancelDialog] |
| 兑换详情 | 恒显 | 跳订单详情页（见下"切量"）|

> ⚠️ 是否可取消**由后端 `enableCancel` 决定**，前端不自行判断——不同兑换商品类型的可取消性在后端配置（见 `enum-exchangeWareType` 的 CanCancelEnum，如优惠券/自营实物默认不可取消）。[from:前端代码 OrderList line 367]

### 弹窗 — 取消确认

标题问句"是否取消当前兑换订单？"，确认/取消两个操作。确认→调取消接口，成功后刷新列表；失败提示"取消失败"。取消成功契约 = `errorCode===1000 && success===true`。[from:前端代码 _confirmChange / CancelDialog]

---

## 关键机制：新老版本切量（跳详情路径分流）

页面初始化调 `SEP_PAGE_RATIO` 取切量开关 `data.OrderDetail`（布尔）：
- 开关**开** → 点"兑换详情"用整页跳转到**新版域名** `m-sep-new.jd.com/OrderDetail?...`（携带 `businessType`/`exchangeId` + 会话内 `sepCkInfo`）。
- 开关**关** → 用 APP 内路由跳老版订单详情。

[from:前端代码 getPageRatio / toOrderDetail / newVersionUrl] —— 这是老架构（jd-sep）向新版页面灰度迁移的前端开关，与后端新老兑换链路（jd-sep / fin-point-mall）正交，属页面级灰度。⚠️[待补] 切量开关的服务端配置来源未验证。

---

## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点）

> C 端接口统一走网关（`api-sep.duiou.com.cn/api` 或 `api.m.jd.com/api`），靠 body `functionId` 区分。成功契约 = `res.success===true && res.errorCode===1000`（列表加载源码仅判 `errorCode===1000`，取消判 `errorCode===1000 && success`）。落点经 web-client BFF → web-soa 兑换域。

| 用户操作 | 后端能力 | functionId | 落点 | 三角 |
|---------|---------|-----------|------|------|
| 进入页面加载订单列表 | 按商家查兑换记录（分页）| `SEP_EXCHANGE_ORDER_LIST` | web-client BFF → web-soa 兑换查询 | 源码+ID [已确认]，截图为空态 |
| 点"支付"（待支付单）| 获取支付链接 | `SEP_EXCHANGE_GET_PAY_URL` | web-client BFF → web-soa → 京东收银台 | 源码+ID ✅ |
| 确认"取消订单" | 取消兑换单 | `SEP_EXCHANGE_CANCEL` | web-client BFF → web-soa；⚠️ 按兑换单 ID 长度分流：老链路 jd-sep 内完成 / 新链路转发 fin-point-mall（见 `cross-calls.md`）| 源码+ID ✅ |
| 页面初始化取积分名 | 查积分名称/余额 | `SEP_USER_SCORE_NAME_QUERY` | web-client BFF → web-soa → 积分中台 | 源码+ID ✅ |
| 页面初始化取切量开关 | 页面灰度配置 | `SEP_PAGE_RATIO` | web-client BFF | 源码+ID ✅ |
| 点"兑换详情" | 页面跳转（无接口，携参路由）| —（切量走新版域名 or APP 内路由）| 前端路由 | 源码 ✅ |

> ⚠️[待补] 列表项运行时字段（券面/混付/核销后缀的实际取值）因截图为空态未逐一对齐，仅源码字段可证。web-soa 侧 JSF provider 方法名可按需用 codegraph 在 jd-sep 仓核实。
