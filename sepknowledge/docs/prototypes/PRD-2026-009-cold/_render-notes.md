# 原型渲染说明 — PRD-2026-009-cold

> 落 docs/prototypes/PRD-2026-009-cold/，不写知识库（原则 #13）。数据为示例。

## 图清单（deliver §3A 引用）

| 文件 | 状态 | 渲染方式 | 说明 |
|------|------|---------|------|
| 00-entry-activity-wares.png | 入口上下文页 | **路径A 真实渲染**（fed.shop-brand dev server + playwright，route `#/event/detail`）| 真实菜单(商品/数据中心/活动/订单/商家管理)+真实"活动展示时间/活动兑换时间"+真实"活动商品列表"列结构(含活动商品库存/操作)。功能挂在此页活动商品库存列齿轮。⚠️ 表格 rows 因 mock 数据 shape 未完全匹配显示"暂无数据"，页面 chrome/列头是真实渲染 |
| 01-baseline-single-task-dialog.png | 单条基线 | 路径A（同上，dialog 未触发成功——GoodTable 齿轮在 `/activity`→查看活动商品链，与 detail 页不同组件）| 与 00 同帧，作现状基线记录 |
| 02-dialog-with-batch-entry.png | 设置库存任务弹窗(加批量入口) | **路径B/C 手绘**（真实 design-tokens + 真实字段名，Element UI 观感）| 新增"批量新增"按钮 + 列表增补 状态/实际追加量/失败原因/批次 列 + 批次筛选。保留原"新增任务"(单条) |
| 03-batch-create-form.png | 批量新增表单(填写态) | 手绘 | 日期范围×每日时刻(chips多个)×活动商品(勾选+每商品每日量)×实时预览"将生成N条" |
| 04-submit-result-feedback.png | 提交结果反馈 | 手绘 | 成功N条 + 跳过M条+原因清单(时刻越界/量非法) |
| 05-error-oversize-and-validation.png | 异常态 | 手绘 | 超上限500拦截(红) + 追加量校验失败 |
| 06-batch-cancel-confirm.png | 批量撤销二次确认 | 手绘 | 只撤待执行、已执行保留、不可恢复 |
| 07-task-list-execution-result.png | 执行结果可见(R3核心) | 手绘 | 计划量/实际追加量/状态(成功·失败·待执行)/失败原因；100→30部分补足、0失败真实呈现 |
| 08-empty-state.png | 空态 | 手绘 | 无任务空态 |

## 真实性声明

- **00/01 是路径A 真实渲染**：fed.shop-brand（node16 dev server:8099）+ playwright mock 拦截 + 截图，拿到真实页面 chrome、真实菜单、真实活动商品列结构。
- **02-08 是手绘**（路径B/C）：批量创建/批次/撤销/执行结果/实际量列**均为本需求新增能力，代码中尚不存在**，无法真实渲染，按 design-tokens.md 真实色值(#35a7ff 主蓝/#F2F4F9 表头/#5FAF02 成功绿/#F0250B 警示红) + 真实字段名(补充时间/补充数量/追加时间/设置时间/限购数量/"追加库存任务成功") 手绘。字段/文案取自 grounding 到的真实前端组件(StockTaskSetting.vue)与后端校验口径。
- **⚠️ 非真实渲染的 02-08 已在此显式声明**——评审时以真实入口页(00)为落地锚，02-08 是"批量增强后应长这样"的高保真示意。
- 手绘状态覆盖全状态清单：入口页/填写/结果反馈/异常/二次确认/执行结果/空态，非只 happy path。
