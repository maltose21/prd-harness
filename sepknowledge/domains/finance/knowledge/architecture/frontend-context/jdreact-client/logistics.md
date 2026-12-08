# C 端 · 物流详情（Logistics）页面信息架构

> 2026-07-15 建立 · 来源：`~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Logistics/`
> 用业务语言描述"用户看到什么、能操作什么、跳哪"，不写 RN 组件名（延续核心原则 #2）。functionId 可写（是接口事实）。
> 归属：C 端（用户侧）= jd-sep web-client（BFF），移动端 375 宽，京东 APP 内 React Native / JDReact 渲染 [arch:jd-sep web-client]
> 三角验证：①真实渲染截图 `docs/prototypes/real-client/08-物流详情.png`（**当前为空白**：mock 未返回物流轨迹节点 `traceInfoDtoList`，故轨迹区无内容）②组件源码 `Logistics/index.js` ③functionId `SEP_LOGISTICS_DETAIL`。页面结构由源码+ID 两方证实；轨迹节点渲染因截图空白仅源码可证，标注见下。

---

## 页面定位

用户在订单详情页点"看物流"后进入的物流轨迹页，展示某笔实物兑换单的承运公司、运单号、逐条物流跟踪节点。纯查看页，无提交类操作（仅复制运单号、点电话拨号两个端能力）。

进入参数（由订单详情页携带）：`logisticsCompanyName`（物流公司名）、`logisticsOrderNum`（运单号）、`logisticsCompanyCode`（物流公司编码）、`exchangeId`、`businessType`。[from:前端代码 getLogisticInfo params]

---

## 移动端信息架构（自上而下）

### 顶部 — 物流概要卡片

白色圆角卡，两行：[from:前端代码 logiticsInfoBox]

| 行 | 内容 | 数据来源 | 备注 |
|----|------|---------|------|
| 物流公司 | 承运公司名称 | 接口 `logisticsCompanyName` | 若为 URL 编码串则前端解码展示 [from:前端代码 decodeURI] |
| 物流单号 | 运单号 + [复制] 按钮 | 接口 `logisticsOrderNum` | 点复制→写入剪贴板 + "复制成功"提示 |

### 主体 — 物流轨迹时间线（竖向节点列表）

竖向时间线，每个节点：左侧圆点（**首节点黑色实心 = 最新，其余灰色**）+ 竖线连接，右侧节点描述文案 + 时间（年-月-日 时:分:秒）。数据来自 `traceInfoDtoList` 数组，按接口返回顺序渲染（首条为最新）。[from:前端代码 traceInfoDtoList.map / renderInfo]

**电话可点识别**：若某条轨迹文案里含 11 位连续数字（手机号），该段渲染为蓝色下划线可点文本，点击直接拨号。[from:前端代码 renderInfo 正则 `\d{11}` / linkTel]

> ⚠️[待补] 轨迹节点为空白态——mock 未返回 `traceInfoDtoList`，截图未呈现节点样式，节点渲染仅源码可证；运行时真实轨迹字段（`processInfo`/`processDate`）取值未对齐。[from:前端代码，截图空白]

### 底部

无固定操作区、无分页。轨迹列表滚动到底即止。[from:前端代码，无 footer]

---

## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点）

> C 端接口统一走网关（`api-sep.duiou.com.cn/api` 或 `api.m.jd.com/api`），靠 body `functionId` 区分。成功契约 = `res.success===true && res.errorCode===1000 && res.data`（源码三者齐判才渲染）。落点经 web-client BFF → web-soa。

| 用户操作 | 后端能力 | functionId | 落点 | 三角 |
|---------|---------|-----------|------|------|
| 进入页面加载物流轨迹 | 查物流详情（公司/单号/轨迹节点）| `SEP_LOGISTICS_DETAIL` | web-client BFF → web-soa 物流查询（web-soa 侧对接 ERP/承运商物流数据）| 源码+ID ✅，截图空白态 |
| 复制运单号 | 无接口（本地剪贴板）| — | 端能力 | 源码 ✅ |
| 点轨迹中手机号拨号 | 无接口（系统拨号）| — | 端能力 | 源码 ✅ |

> ⚠️ 物流数据本身不在积分商城域产生——积分商城仅透传承运商/ERP 的物流轨迹（退款走京东支付平台、物流走 ERP，见 `cross-module-rules.md` XM-9 / CN5 逆向辨别）。本页只是 web-soa 侧物流查询能力的用户侧展示入口。
> ⚠️[待补] web-soa 侧 JSF provider 方法名及其上游物流数据源（ERP/承运商）的精确映射可按需用 codegraph 在 jd-sep 仓核实。
