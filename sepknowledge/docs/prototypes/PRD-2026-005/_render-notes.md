# 原型渲染路径记录 — PRD-2026-005

## 路径A（真实渲染深层页面）尝试与不通原因
- ✅ dev server 起成功（fed.shop-brand, node16, 0.0.0.0:8099, LOCAL_PROTO publicPath=/）
- ✅ 真实外壳渲染成功：顶栏"积分商城管理后台" + 左侧真实菜单（商品/数据中心/活动/订单/商家管理）+ 真实配色（见 /tmp/shop-detail.png）
- ❌ 目标弹窗 StockTaskSetting 在 `#/event/detail` 页深层（页面→GoodTable→行操作→弹窗）。activityDetail 组件初始化报 `Cannot read properties of undefined`、路由内容区 innerText 为空——初始化依赖链（权限/businessInfo/metaData 多重前置 + 报错中断）无法用 XHR mock + sessionStorage 注入轻易喂通。
- 结论：穷尽合理尝试后 A 的"截目标弹窗"不通（外壳可截、深层弹窗不可截）。按 skill 铁律记录不通原因，降级。

## 采用路径：真实组件结构还原（B/C 之间）
- **不是从零手写臆造**：用 `StockTaskSetting.vue` 完整真实源码（el-dialog 结构 + 真实字段"补充时间/补充数量/追加时间/设置时间/限购数量" + 真实交互 showStockTaskDia/addTaskEve/taskDelete）+ 真实 design-tokens（已被外壳真图印证）。
- 在真实组件结构上叠加本需求 3 功能点改造（批量创建/批次管理撤销/执行结果列）。
- 产物标注："基于真实前端组件源码 + design-tokens 还原，非深层页面实时截图（深层弹窗 mock 未打通，原因见上）"。

## 现状真实 UI 事实（从源码提取，原型须保真）
- 入口：活动商品列表行操作 → "设置库存任务"（弹窗 el-dialog width 650px）
- 弹窗标题栏：左"设置库存任务" 右"当前可追加库存：{isStock}"
- 弹窗主体：[新增任务]蓝按钮 + 表格（列：补充时间 / 补充数量 / 操作[删除]）+ 分页
- 新增子弹窗"新增追加库存任务"（width 500px）：追加时间(单选"指定时间") / 设置时间(datetime picker, 格式 yyyy-MM-dd HH:mm:00 秒归零) / 限购数量(1~99999999, 整数, 单位"件")
- 主操作蓝 #35a7ff、表头浅底、行内操作蓝字
