# shop 端 · 渠道分析（channelAnalysis）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepIntegralSystemManage/channelAnalysis/index.vue`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：①真实渲染截图 `docs/prototypes/real-shop/19-渠道分析.png` ②Vue 组件源码 ③BFF 接口 `src/api/index.js`

---

## 页面定位

商家/运营在**商家后台**查看积分发放**按渠道（积分计划）维度**的统计报表：选渠道、选时间段，看每个渠道每天发了多少积分、覆盖多少人、人均多少，并可导出。是"积分发放"运营侧的**分析看板**（只读 + 导出，不产生任何积分变动）。

> 与"积分计划（channelManage）"配置页互补：那边配"发多少/怎么发"，这边看"实际发了多少"。渠道 = 积分计划（scorePlan），一个租户的积分产品（scoreProduct）下挂多个渠道。

---

## 区块化信息架构

### 区块 1 — 页面头部（汇总信息）

| 元素 | 值来源 | 说明 |
|------|--------|------|
| 标题（积分产品名）| 汇总接口返回 scoreProductName | 页面顶部标签，展示当前租户积分产品名称 |
| 累计渠道 | 汇总接口返回 totalScorePlan | 该积分产品下累计渠道（积分计划）总数 |

> 进入页面前置校验：若当前租户无积分产品（scorePrivateProductId 为空），跳转空态页 `/scoreEmpty`，本页不展示。[from:前端代码 watch businessInfo]

### 区块 2 — 查询条件（2 字段）

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 选择渠道名称 | 下拉（可清空）| 汇总接口返回渠道可选列表（scorePlanOptionalList，label=渠道名/value=渠道code）| 不选=全部渠道 |
| 选择时间 | 日期区间选择器 | 用户选择 | 起止各按 `00:00:00`/`23:59:59` 取整天；不选=全部时间 |

操作：切换渠道或时间即时触发查询（无独立"搜索"按钮）。

### 区块 3 — 工具栏

| 操作 | 形态 | 条件 |
|------|------|------|
| 导出 | 按钮 | 表格无数据时点击提示"暂无导出"，不发起请求 |

> 导出走浏览器直链下载（`scoreChangeSta/downloadChangePlanSta`），固定拉 `pageNum=1&pageSize=5000`，带当前渠道/时间筛选条件，落地文件名"渠道分析.xlsx"。[from:前端代码 exportFunc]

### 区块 4 — 统计表格（6 列，只读）

| 列 | 字段 | 说明 |
|----|------|------|
| 日期 | dateStr | 统计日 |
| 渠道名称 | scorePlanName | 积分计划名称 |
| 渠道code | scorePlanId | 积分计划 ID（对外称 code）|
| 积分发放数 | totalChangeScore | 该渠道该日发放积分总量 |
| 积分发放人数 | personNum | 该渠道该日覆盖去重人数 |
| 人均发放数 | perPersonScore | 发放数 / 人数 |

> 全表只读，无行内操作列。空态显示"暂无数据"。

### 区块 5 — 分页

页容 `[10,20,30,50,100]`，布局：总数 / 每页数 / 上一页 / 页码 / 下一页 / 跳页。

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。BFF 路由取自 `src/api/index.js`，页面通过 `$_apiService` 调用同名方法。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 加载头部汇总 + 渠道下拉 | 积分记录计划维度汇总 | `POST scoreChangeSta/changePlanStaSammary` | shop BFF → web-soa 积分统计 provider |
| 查询渠道分析列表 | 积分记录计划维度统计 | `POST scoreChangeSta/changePlanSta` | shop BFF → web-soa 积分统计 provider |
| 导出 | 计划维度统计导出 | `GET scoreChangeSta/downloadChangePlanSta`（浏览器直链）| shop BFF → web-soa，返回 xlsx 流 |

> [from:前端代码 src/api/index.js] `changePlanStaSammary`/`changePlanSta` BFF 路由已核实（第 763/769 行）。导出接口 `downloadChangePlanSta` 未在 index.js 单独封装，为 `exportFunc` 内拼接直链，路由前缀 `scoreChangeSta/` 与列表接口同域，标 [from:前端代码 exportFunc]。
> 数据源：积分发放统计属 **sep-score 积分中台**能力域（发放/渠道/风控 SaaS），经 web-soa 聚合后由 login4shop BFF 透出。⚠️[待补] web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实。
> 本页纯只读报表，无积分写操作，不涉及京豆账本 jingbean-core / jifen-soa 落账链路。
