# PRD-2026-012 原型渲染说明（provenance）

- **路径 A/B 真实渲染**：起 `~/jd-repos/fed.shop-brand` dev server（node16，publicPath `/sep/`，实测 `http://localhost:8099/sep/` 真出品牌营销中台）+ playwright（node24）mock 初始化链（allBusTypesByUser/loadMetadata/business/merchant + listUnFinishActivityWare），路由到真实 `/#/activityShopManage` 渲染真实 app 外壳（左侧真实菜单/顶栏/租户切换）。
- **入口页（frame 01）**：真实活动商品管理页外壳 + 活动商品列表（含活动库存列**齿轮**=单条现状入口）+ 新增页面级「批量新建追加计划」入口。
- **批量流程各帧（02-08）**：在真实 app 外壳的 `.shop-app_main` 容器内注入功能面板（路径 B：改真实 DOM），沿用真实 Element UI 样式表渲染，故 el-* 组件真实（每帧 26~58 个，grep 可验），非手写冒充。
- **7 必需帧覆盖**：01 入口发起 / 02 填写 / 03 异常态 / 04 提交结果反馈 / 05 主体列表(执行状态+实际量+失败原因) / 06 空态 / 07 二次确认 / 08 确认后结果(列表刷新)。
- 数据为示例；字段/入口/交互链来自真实前端源码（StockTaskSetting.vue / GoodTable.vue / activityShopManage）+ 本 PRD。
- 脚本：`/tmp/shot-prd012.cjs`。
