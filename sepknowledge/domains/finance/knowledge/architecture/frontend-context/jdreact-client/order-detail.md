# C 端 · 订单详情（OrderDetail）页面信息架构

> 2026-07-15 建立 · 来源：`~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/OrderDetail/`
> 用业务语言描述"用户看到什么、能操作什么、跳哪"，不写 RN 组件名（延续核心原则 #2）。functionId 可写（是接口事实）。
> 归属：C 端（用户侧）= jd-sep web-client（BFF），移动端 375 宽，京东 APP 内 React Native / JDReact 渲染 [arch:jd-sep web-client]
> 三角验证：①真实渲染截图 `docs/prototypes/real-client/04-订单详情.png`（**mock 稀疏数据渲染**：商品名/积分名均 mock 为"积分"，证顶部红条+兑换信息楼层结构真实存在）②组件源码 `OrderDetail/index.js` ③functionId `SEP_EXCHANGE_DETAIL` 等。页面骨架[已确认]，各楼层因由 `exchangeWareType`/`status` 条件驱动，运行时组合标注见下。

---

## 页面定位

用户点击某笔兑换记录后的详情页，是订单信息的**总集页**：状态、物流/收货地址、商品、自提门店、卡密、积分与金额、二维码核销、活动规则，全部按"兑换商品类型 + 订单状态"条件拼装。向下承接物流详情、地址更换、支付、取消。

进入参数：`businessType` + `exchangeId`（两者必需，缺失则上报参数异常）。[from:前端代码 componentDidMount]

**登录态分支**：外部用户（`userType===2`，第三方账号体系如伊藤）直接视为已登录；其余走 APP 登录态。仅登录后才渲染详情内容。[from:前端代码 initData / isLogin]

---

## 移动端信息架构（楼层自上而下，条件拼装）

> 每个"楼层"由后端返回的 `exchangeWareType`（兑换商品类型）和 `status`（订单状态）决定是否出现。以下按渲染顺序列出。

### 楼层 1 — 订单状态（顶部红色渐变条）

红色背景 + 状态图标 + **订单状态大字**（兑换中/兑换成功/待支付…），非"权益虚拟品卡(8)/虚拟商品(15)"类型时追加核销后缀。[from:前端代码 orderStateContainer][from:真实渲染 04 顶部红条 ✅]

**订单状态枚举**（`status` → `getOrderStatus`）：1 兑换中 / 2 兑换成功 / 3·4 兑换失败 / 5 取消中 / 6 已取消 / 7 待支付 / 8 兑换完成-核销过期 / 9 已发货。[from:前端代码 utils]

### 楼层 2 — 物流 / 收货地址（三选一）

| 情形 | 展示 | 触发字段 |
|------|------|---------|
| 有物流 | 物流状态摘要 + 物流时间，整块可点 → 跳物流详情页；下方收货人 / 电话 / 地址 | `logisticsInfo` 存在 |
| 无物流有地址 | 收货人 / 电话 / 地址；`enableModifyAddress`=true 时右侧显"更换地址"图标 → 跳地址列表页 | `userName` 存在且无 `logisticsInfo` |
| 都无 | 不展示本楼层 | — |

[from:前端代码 logisticsInfo 分支 / goViewLogistic / changeAddress] ⚠️ 是否可改地址由后端 `enableModifyAddress` 决定，非前端判断。

### 楼层 3 — 商品信息（按兑换商品类型分流）

| 兑换类型 `exchangeWareType` | 展示内容 |
|------|---------|
| 2 优惠券 | 券面（有图用图，无图渲染金额/折扣/门槛券面，停车券 couponCategory=16 显"小时/分钟/次/元"）+ 名称 + 有效期 |
| 23 超市卡红包 | 商品图 + 名称 + 有效期（含起止）+ 红包金额 |
| 其余（非 2/23）| 商品图 + 名称 + `积分数+积分名`（`payType=2` 混付时追加"+￥金额元"）+ 数量 `X{quantity}` |
| 8 权益虚拟品卡（NFT 藏品）| 独立信息块：兑换记录编号[复制] / 兑换时间 / 取消时间(状态5·6且有取消时间) / 手机号码(解密) / 卡密[复制] / 卡密有效期 / 品牌名称 |

[from:前端代码 goodInfoOuter 三分支 + sepInfoBox(type8)][有效期/券面 from couponFormat/hongbaoFormat/showExpireTime]

### 楼层 4 — 自提门店（条件）

有 `writeOffCounterCode` 时展示：自提门店名 / 门店地址 / 门店电话。[from:前端代码 counterInfoBox]

### 楼层 5 — 使用提醒（条件）

有 `useReminderDesc` 时展示一行"使用提醒：xxx"。[from:前端代码 userTipsBox]

### 楼层 6 — 兑换信息（exchangeWareType≠8 非 NFT 藏品时展示）

**截图当前呈现的就是这一楼层。** 白卡片，逐行：[from:真实渲染 04 ✅]

| 行 | 内容 | 条件 |
|----|------|------|
| 兑换记录编号 | 编号值 + [复制] 按钮 | 恒显（截图显 E202607150001）|
| 兑换时间 | 年-月-日 时:分:秒 | 恒显（截图显 2026-07-15 16:02:08）|
| 商城订单号 | 号值 + [复制] | 有 `businessOrderId` 时 |
| 取消时间 | 时间 | 状态=5/6 且有 `modified` |
| 核销状态 / 核销时间 / 核销地点 | 待核销(含截止提醒)/已核销/已过期/无法核销 | `exchangeOrderType===2`（核销类订单）|
| 使用{积分名} | 积分数额 | 优惠券(2)/超市卡红包(23)且 `needOptScore` |
| 商家名称 | 品牌名 `brandName` | 恒显（截图显"商家名称："）|

[from:前端代码 exchangeInfoOuter，line 983-1173]

### 楼层 7 — 卡密信息（虚拟商品 VSC，条件）

`exchangeWareType===15 && status===2` 时展示：卡号[复制] / 密码（默认 `******`，点眼睛图标切换明文，明文时可复制）/ 卡密有效期（起-止）。[from:前端代码 exchangeWareType===15 块 / viewVscPwd]

### 楼层 8 — 使用积分 · 应付金额（非 2/23 类型）

使用{积分名}行 + 应付金额行（`payType=2` 混付时）+ 汇总"已支付：￥金额+积分数 积分名"（状态 1/2/7/8/9）或"待支付：￥金额"（状态 7）。[from:前端代码 exchangeScoreInfoBox]

### 楼层 9 — 自提核销二维码（伊藤自提，条件）

`deliveryMode===2`（自提）+ 状态 1/2 + 非卡密类(8/15/16) + 待核销 时，展示条形码 + 二维码（值 = `exchangeId`），供线下向工作人员出示核销。[from:前端代码 QRCode 条件 / QRCode.js]

### 楼层 10 — 活动规则（条件）

有 `activityRuleDesc` 时展示活动规则说明块。[from:前端代码 ActivityRule]

### 底部固定操作区（条件）

| 按钮 | 出现条件 | 行为 |
|------|---------|------|
| 取消订单 | `enableCancel`=true（后端下发）| 弹"是否取消当前兑换订单？"确认弹窗 → 取消接口 |
| 继续支付 | 状态=7（待支付）| 取支付链接 → 京东收银台 |

[from:前端代码 orderFooter / enableCancel / status===7]

---

## 关键机制：新老版本切量（跳转路径分流）

页面初始化调 `SEP_PAGE_RATIO` 取开关 `data.Logistics` 与 `data.AddressList`：开关开 → "看物流"/"更换地址"整页跳新版域名 `m-sep-new.jd.com/Logistics|/AddressList`（携参 + `sepCkInfo`）；开关关 → APP 内路由跳老版页。[from:前端代码 getPageRatio / goViewLogistic / changeAddress] ⚠️[待补] 开关服务端配置来源未验证。

---

## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点）

> C 端接口统一走网关，靠 body `functionId` 区分。成功契约 = `res.success===true && res.errorCode===1000`（详情加载源码判 `res.success && res.data`；取消判 `errorCode===1000 && success`）。落点经 web-client BFF → web-soa 兑换域。

| 用户操作 | 后端能力 | functionId | 落点 | 三角 |
|---------|---------|-----------|------|------|
| 进入页面加载订单详情 | 查单笔兑换详情 | `SEP_EXCHANGE_DETAIL` | web-client BFF → web-soa 兑换查询 | 源码+ID+截图 [已确认] |
| 底部"继续支付"/待支付 | 获取支付链接 | `SEP_EXCHANGE_GET_PAY_URL` | web-client BFF → web-soa → 京东收银台 | 源码+ID ✅ |
| 确认"取消订单" | 取消兑换单 | `SEP_EXCHANGE_CANCEL` | web-client BFF → web-soa；⚠️ 按兑换单 ID 长度分流老链路(jd-sep)/新链路(fin-point-mall)（见 `cross-calls.md`）| 源码+ID ✅ |
| 页面初始化取积分名 | 查积分名称/余额 | `SEP_USER_SCORE_NAME_QUERY` | web-client BFF → web-soa → 积分中台 | 源码+ID ✅ |
| 页面初始化取切量开关 | 页面灰度配置 | `SEP_PAGE_RATIO` | web-client BFF | 源码+ID ✅ |
| 点物流块"看物流" | 页面跳转（本页无接口，物流详情页再调 `SEP_LOGISTICS_DETAIL`）| — | 前端路由 → 物流详情页 | 源码 ✅ |
| 点"更换地址" | 页面跳转到地址列表页 | — | 前端路由 → AddressList | 源码 ✅ |
| 复制编号/卡密/物流号 | 无接口（本地剪贴板）| — | 端能力 | 源码 ✅ |

> ⚠️[待补] 各楼层运行时字段（券面、卡密、核销、二维码等）因截图为稀疏 mock 未逐一对齐，仅源码字段可证。手机号/卡密为**加密下发、前端解密**展示（3DES/ECB，见 `utils decrypt`）。web-soa 侧 JSF provider 方法名可按需 codegraph 核实。
