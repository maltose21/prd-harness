# PRD-2026-016 原型渲染记录

> 渲染路径：**A/B 真实渲染**（非手写兜底）。产物落 docs/prototypes/PRD-2026-016/，不写知识库。

## 真实渲染证据
- 前端仓：`~/jd-repos/fed.shop-brand`（商家后台），已证实可真实渲染（本项目此前 35 个真图基线）。
- dev server：node16 + `vue-cli-service serve --host 0.0.0.0`，端口 8099，**publicPath=/sep/**（关键：访问 `http://localhost:8099/sep/#/...`，非根路径，否则白屏）。
- 渲染器：playwright（node24，装于 ~/.npm-global），XHR/fetch 全 mock、外部 CDN 脚本置空、stub `getJsToken/sepConfig` 等全局。
- 目标页：活动商品管理表单 `/activityShopManage`（促销成本分摊配置区在此，非独立弹窗）+ 活动列表 `/activity`（入口帧）。

## 白屏/报错排查（供复用）
1. **publicPath /sep/**：bundle 挂在 `/sep/`，根路径 index.html 不含本地 bundle → 必须走 `/sep/#/`。
2. **getJsToken is not defined**：外部风控脚本被 block → initScript 里 stub 掉。
3. **参数格式不正确**：`filterObj(metaData.limitType,...)` 要求 obj → mock `loadMetadata` 必须返回含 `limitType` 对象的 metaData。
4. **成本分摊块不显示**：`shouldShowCostDetail()` = businessGroup==5901 && activityType!=6 && orderTypeForFront∈{10,11}。businessInfoAndConfig 非持久化 → 需 boot 后 `store.commit('setBusinessInfoAndConfig',...)` 重复几次直到生效。

## 路径 B 改造（真实 DOM 上改，非从零手写）
真实渲染京豆通现有表单（platform/department 两方 + 积分收入分摊）后，用 playwright evaluate 改造为 bplus：
- 促销成本分摊：两方 → 三方（自营=企业PLUS平台/合作事业部/供应商；POP=…/商家），方名中文化。
- 隐藏"积分收入分摊"form-item（bplus 不做京豆，Q1）。
- 注入"京东价（可修正）"行（默认 100.00 + 约束说明）。
- 目标总额算式文案（=京东价−兑换价）+ 校验失败红字 + 空态提示。

> 三方行/京东价行/目标总额文案是**本需求新增**（真实前端尚无，待研发落地），已在 index.html 标黄区分；表单骨架、element-ui 控件、菜单、活动列表页均真实渲染。

## 产物
- `index.html` — 帧画廊 + 真实/推断区分说明
- `01~08-*.png` + 同名 `.html`（真实渲染存证，含 el-* 组件，供 completeness-checker/PM 复核真伪）
- `07-京东价手改联动`：京东价改 90 → 目标总额联动变 30、与三方合计 40 标红不一致（补 §3A.2 手改交互，PM 反馈"没看到京东价手改交互"后追加）
- `08-京东价超系统价拦截`：京东价填 120 > 系统查出价 100 → 京东价栏红字"不得高于系统查出价"、目标总额显示"--（超限，待修正）"
- 脚本：`/tmp/shot-bplus.cjs`（渲染+改造，含 07/08 的 polishJdPrice）、`/tmp/shot-cost.cjs`（基线探针）
- ⚠️ 端口注：linter 会把 vue.config.js 还原为 https/local.jd.com，起服务用 `--host 0.0.0.0` 覆盖，端口跟随 config（曾 8099，还原后 8100），渲染脚本按实际端口调整

## 全状态覆盖（对照 7 必需帧矩阵）
| 帧 | 覆盖 |
|----|------|
| 入口发起 | ✅ 01 活动列表（真实页+入口按钮） |
| 填写 | ✅ 02 自营 / 03 POP |
| 提交 | ✅ 06（确定按钮真实） |
| 成功结果反馈 | ✅ 06 保存成功提示 |
| 异常态 | ✅ 04 金额不一致拦截 |
| 空态 | ✅ 05 无成本不分摊 |
| 二次确认/确认后结果 | 本功能是"配置录入+提交校验"，无删除类高危二次确认；编辑回填走同表单（02/03 即编辑态复用）。已记：无独立二次确认环节。 |
