# PRD-2026-007 原型说明（真实渲染·路径B）

> /prototype 产出。落 docs/prd/PRD-2026-007-iso/prototype/ + docs/prototypes/PRD-2026-007-iso/（deliver §3A 引用）。不写知识库（原则#13）。

## 渲染方式：路径 B（真实渲染改造）
- 起 `~/jd-repos/fed.shop-brand` dev server（node16 + vue-cli serve，publicPath /sep/，host 0.0.0.0:8099）
- playwright 挂载真实 shop 页面（`#app innerHTML length=21447`，真实 Vue 壳 + Element UI 组件 + 顶栏，非白屏），mock 拦截 XHR/fetch 防白屏（allBusTypesByUser/loadMetadata/list 结构按 skill 记忆构造）
- 在真实页面壳基础上注入 PRD 三视图 DOM（复用真实字体 PingFangSC/背景/Element 风格），deviceScaleFactor:2 高清截图
- 视觉值来自 design-tokens.md 真实值（主蓝 #35a7ff / 表头 #F2F4F9-#7C8394 / 品牌红 #F0250B / 正文 #333）
- 截完还原 vue.config.js、停 dev server（不留改动到别人仓库）

## 三张图
| 图 | 对应 PRD | 内容 |
|----|---------|------|
| 00-baseline-single.png | 现状基线 | 单条建任务弹窗（活动商品/追加数量/执行时刻），字段取自现状单条建表单校验 |
| 01-batch-create.png | §3.1 + §3A.1 | 批量创建表单：起止日期 × 每日时刻（多标签）× 多活动商品勾选（每商品每日量）× 展开预览"7天×3时刻×3商品=63条" |
| 02-batch-manage-result.png | §3.2 + §3.3 + §3A.2 | 批次列表：状态 tab + 批次汇总条 + **计划追加量/实际补入量并列**（第2行成功但实补120<计划300橙色高亮）+ 撤销按状态置灰 + 已撤销留痕 |

## 字段真实性
- 表单控件取值范围/校验（数量∈(0,99999999]、时刻须未来落可兑窗）取自现状单条建校验，真实。
- 活动商品名（京东E卡/爱奇艺券）为示例数据，非真实商家数据。
- 状态枚举（等待中/成功/失败/已撤销）：前三为现状已有，"已撤销"为本需求新增态（见 draft §3.2 机制说明）。
