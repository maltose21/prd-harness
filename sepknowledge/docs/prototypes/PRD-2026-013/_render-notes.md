# PRD-2026-013 原型渲染说明

> 端：shop（商家后台 PC）。渲染路径：**A（真实入口页真截图）+ B（批量新页基于真实组件库构建后渲染）**。

## 产物清单（逐帧对照 interaction-path-matrix 7 必需帧）

| PNG | 矩阵帧 | 内容 | 渲染方式 |
|-----|--------|------|---------|
| `00-真实入口-活动商品列表.png` | 帧1 入口发起（真实基线） | 活动商品列表真实页（真菜单+真 el-table），单条齿轮所在页=批量新入口宿主页 | **路径A** 真实渲染（fed.shop-brand dev server + playwright，`#/event/detail`） |
| `01-帧1-入口发起.png` | 帧1 入口发起（目标态） | 页面级「批量追加库存计划」按钮 + 齿轮并存 | 路径B（真实 Element UI 2.10 组件） |
| `02-帧2-批量填写向导.png` | 帧2 填写 | 日期范围×时刻×多商品(穿梭框)×追加量 + 展开条数预览 + 确认生成 | 路径B |
| `03-帧3-异常态.png` | 帧3 异常态 | 校验失败(必填红字) + 超单批上限 + 超活动可兑窗 | 路径B |
| `04-帧4-提交结果反馈.png` | 帧4 提交结果反馈 | 成功 690 条 / 跳过 30 条 + 跳过原因 | 路径B |
| `05-帧5-批次管理与执行结果.png` | 帧5 主体列表(含空态) | 批次列表 + 批次明细(预设量 vs 实际量 + 状态 + 失败原因) + 空态 | 路径B |
| `06-帧67-二次确认与确认后结果.png` | 帧7 确认后结果 | 撤销成功提示 + 列表刷新态(待执行→已撤销，成功保持) | 路径B |
| `07-单条现状弹窗.png` | 现状对照 | 「设置库存任务」单条弹窗 1:1 复刻线上 | 路径B（复刻真实 StockTaskSetting） |
| `08-二次确认弹窗.png` | 帧6 二次确认 | 整批撤销确认（仅撤未执行，已执行不回退，不可恢复） | 路径B |

## 真实性存证（过 deliver 真实渲染硬闸）
- `batch-stock-task.html`：批量原型源文件，**77 处 el-* 真实组件引用**（`grep -oE '<el-[a-z-]+|class="el-' | wc -l` = 77）。
- 渲染时注入 fed.shop-brand **本仓 node_modules** 的 `vue/dist/vue.min.js` + `element-ui/lib/index.js` + `theme-chalk/index.css`（与线上 shop 同一套组件库，Vue 2.6.6 + Element UI 2.10.1）。
- 渲染实测：`#app` innerHTML 34290 字符、`[class*="el-"]` DOM 节点 302 个 → 真实组件渲染，非手写 div 仿制。
- 入口页 `00` 为路径A 真截图，caption 与 capability-graph `stock-append-task` `flow.进入`（活动商品管理页）一致。

## 脚本
- `_shot.cjs`：路径A 真截图脚本（起 dev server on 8099 + playwright mock 拦截）。
- `_render-batch.cjs`：路径B 渲染脚本（注入真实 dist + 逐帧截图）。
- `_batch-rendered.html`：渲染用临时副本（占位符已解析为真实 dist 路径），存证用。
