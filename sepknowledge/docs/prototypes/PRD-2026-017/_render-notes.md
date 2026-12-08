# PRD-2026-017 原型真实渲染记录

> 活动商品「定时追加库存任务」批量化 — shop 端（fed.shop-brand，Vue2+ElementUI，qiankun 子应用）真实渲染截图记录。
> 生成时间：2026-08-13。渲染工程师：Claude（前端真实渲染）。

## 一、渲染环境与起服务

- 仓库：`~/jd-repos/fed.shop-brand`（master 分支，node_modules 已装）。
- **白屏首因**：`vue.config.js` 的 `publicPath:'/sep/'`，正确 URL 必须带 `/sep/`：`http://localhost:8099/sep/#/<路由>`；根路径访问必白屏。
- 临时改 `vue.config.js`：`devServer.host:'0.0.0.0'`、`https:false`、`port:8099`、`open:false`、加 `lintOnSave:false`。**截完已 git checkout 还原**。
- 起服务：`node node_modules/@vue/cli-service/bin/vue-cli-service.js serve --host 0.0.0.0`（node v25，后台跑），`Compiled successfully`（仅 1 条无关 scss 警告），8099 确认 LISTEN 后截图。
- 渲染工具：playwright（`~/.npm-global`）。脚本 `/tmp/shot-017.cjs`（01/03-08）+ `/tmp/shot-017-f2.cjs`（02 齿轮精确定位重拍）。
- Mock 策略：拦所有 XHR/fetch 返 `{errCode:0,success:true,data:<mock>}`，静态资源放行。关键 mock：`allBusTypesByUser`→`{businessTypesMap:{99:'京东健康'}}`、`loadMetadata`→枚举、`activity/list`→活动列表、`listUnFinishActivityWare`→活动商品、`inventory/job/list`→按帧切 single/batch/empty 三态。

## 二、入口链（真实代码路径）

现状单条入口链：`/activity`（活动列表页 activityManage/index.vue）→ 点「查看活动商品」按钮 → `BabelDialog.vue`（查看活动商品弹窗）→ `GoodTable.vue`（活动商品列表，每行「活动库存」列有齿轮 el-icon-setting）→ 齿轮触发 `StockTaskSetting.vue`「设置库存任务」弹窗。

本期新增页面级入口：在 `GoodTable.vue` 工具栏（搜索行）加「批量追加库存任务」按钮 → 路由跳转 `/batchStockTask`（新增路由）→ 新增组件 `BatchStockTask.vue`。现状行内齿轮原样保留（对齐 PRD 3A.1 / D1）。

## 三、逐帧记录

| 图 | 状态 | 真实渲染程度 | 字段真实/mock |
|----|------|------------|--------------|
| 01-入口页 | 活动商品管理页（真实 BabelDialog），含现状行内齿轮 + **本期新增页面级「批量追加库存任务」按钮** | **完全真实渲染打通**（真实 activityManage→BabelDialog→GoodTable 组件链，真实 el-table/el-tabs/el-button） | 商品列表数据 mock；组件、按钮、齿轮、布局全真实 |
| 02-现状单条 | 点行内齿轮打开的「设置库存任务」弹窗（作现状对比基线） | **完全真实渲染打通**（真实 StockTaskSetting.vue 组件，未改动） | 顶部「当前可追加库存:500」、补充时间/补充数量列、任务数据 mock；组件真实 |
| 03-批量创建 | 多商品选择+日期范围+每日时刻标签组(09:00/15:00)+每商品每日追加量表格+「本次将生成42条」预览条+提交/取消 | **完全真实渲染打通**（真实新增 BatchStockTask.vue，真实 el-select multiple/el-date-picker daterange/el-tag/el-input-number/el-table） | 商品选项 mock；控件、预览计算(3×7×2=42)全真实（组件 computed 真实算） |
| 04-批量创建异常 | 4商品×30天×5时刻=600>500，红色拦截提示条「超过单次上限500，请缩小范围」+提交按钮置灰不可点 | **完全真实渲染打通**（真实组件 previewCount computed=600 真触发超限分支 preview-bar--over + 提交按钮 is-disabled 真置灰，html 已核 class） | 预览数 600 为组件真实计算，真正走超限拦截分支（**2026-08-13 修正**：原 360<500 未越线是造数错误，已改真超限）|
| 05-批次管理执行结果 | 批次筛选下拉+状态筛选+批量撤销按钮+任务列表（活动商品/执行时刻/计划补充量/实际补充量/执行状态/失败原因/操作），状态列含等待执行/执行成功/执行失败/已过期未执行/已撤销 5 态 | **完全真实渲染打通**（真实 el-table + el-select 筛选 + selection 列 selectable 守卫：仅等待执行可勾） | 6 条任务 mock（覆盖全部 5 状态 + 削减实际量案例）；表格、状态色、撤销按钮禁用态全真实 |
| 06-撤销确认 | 勾选3条(2等待+1已执行)点批量撤销弹出的二次确认框「已选择3条…仅等待执行会被撤销，已执行的将被跳过」 | **完全真实渲染打通**（真实 $confirm MessageBox） | 确认文案由组件真实拼接 |
| 07-撤销后结果 | 确认后成功提示「成功撤销2条，其中1条已执行不可撤销」+列表刷新(等待执行行已隐去) | **完全真实渲染打通**（真实 $message + 列表过滤刷新） | 撤销条数为演示态构造 |
| 08-空态 | 列表无任务时的空态「暂无追加库存任务」 | **完全真实渲染打通**（真实 el-table empty slot） | JOB_LIST_MODE=empty |
| 09-批量创建部分跳过 | 提交后落库结果汇总 el-alert（warning）：「成功建出15条；跳过3条非法条目」+逐条跳过原因（执行时刻超出活动范围/已早于当前时间） | **完全真实渲染打通**（真实新增 createResult 状态 + 真实 el-alert 组件，html 已核 .create-result 存在） | **2026-08-13 补帧**，对齐撤销侧 06/07「部分跳过回报」风格，覆盖 AC-3/BR-1.6 |

## 四、真实渲染诚实结论

- **9 张图全部为真实渲染打通**，无一张整页手写冒充。01/02 走真实现状组件链；03-09 走本期真实新增的 `BatchStockTask.vue`（在真实 DOM + ElementUI 组件上实现新控件，HMR 热更新后截图）。
- 字段口径对齐 PRD draft/v1.md §3/§3A：批量四维（商品×日期范围×每日时刻×每商品每日追加量）、**500 上限拦截真触发（BR-1.3/AC-2，04帧600条走红色拦截+提交置灰）**、提交前预览（BR-1.4）、**部分非法跳过汇总回报（BR-1.6/AC-3，09帧成功15/跳过3+原因）**、批次按「活动+时刻」分组不新增字段（BR-2.1）、撤销仅等待执行+已执行跳过回报（BR-2.2~2.4/AC-7）、计划量vs实际量+失败原因（BR-3.1/AC-11）、已过期未执行派生显示（BR-3.4/AC-10）、空态（3.3.5）。
- **已知取舍（交付版会标注）**：批次管理区为「下拉筛选（选项=活动·时刻）」而非视觉分组折叠，属合理实现取舍，与 PRD 3.2.1「按活动+时刻分组查看」字面略有距离，评审知悉即可。
- 无未搞定的帧。
- **仓库改动已全部 git checkout 还原**（router/index.js / vue.config.js 复原；新增未跟踪文件 BatchStockTask.vue 删除）。改造凭据留存在 `_vue-sources/`（BatchStockTask.vue 全文含 createResult + CHANGES.diff）。
