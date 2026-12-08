# PRD-2026-018 原型（活动/活动商品配置页 · 周期限购月/年 + C端达限）

> **真实渲染**（路径 A/B）：起 fed.shop-brand dev server（localhost:8099，node16 直起、无需 openssl flag）+ playwright 拦截 mock + 截图。frame-00/01 是**未改造的真实页面**（活动列表 + 活动限购 radio 组现状）；frame-02~07 在真实 DOM 基础上路径B注入"每人每月/每人每年"两项 + 重置点控件 + 校验提示。每张 png 有同名 html 存证（含真实 el-* 组件）。C端（frame-08）为 RN bundle 无法离线真实渲染，走**兜底档C**（文案取自真实源码，见 `_render-notes.md`）。
>
> **控件形态（从 .vue 源码实锤，勿再误写为"下拉"）**：
> - **活动级限购（F1/F2）= el-radio-group 单选**（不是下拉！），在 `activityModify/index.vue`。现有4项：不限购 / 每人每天x个 / 活动期间每人x个 / 与其他活动共用限购数量。
> - **活动商品级限购（F3/F4）= el-select 下拉**，bind `limitType`，在 `activityShopManage/index.vue`（+ `editDialog.vue` 同款）。选项来自 `metaData.limitType`。
>
> 入口链路：活动管理列表 `/activity`（menu 活动管理）→ "新建/编辑" → `/activity/modify` 活动基本信息表单"活动限购"区；活动商品限购在 `/activityShopManage`。

## 帧清单（对照 interaction-path-matrix 7必需帧）

| 帧 | 文件 | 矩阵帧 | 说明 |
|----|------|--------|------|
| 入口页 | frame-00-activity-list | **第1帧 入口发起（真实入口）** | 活动管理列表 `/activity`，menu选中+3条活动列表+"新建"入口。证明限购挂在"新建/编辑活动"里 |
| 现状基线 | frame-01-activity-config-baseline | 基线 | 活动配置表单真实现状（活动限购 radio：不限购/每人每天/活动期间每人/与其他活动共用）|
| 选项态 | frame-02-activity-limit-new-options | 第2帧 填写 | 活动限购 radio 新增"每人每月 x 个""每人每年 x 个"两项（未选，绿标"PRD新增"）|
| 月联动 | frame-03-activity-limit-month | 第2帧 填写 | 选"每人每月"→ 每人每月 **[5]** 个 · 每月 **[1]** 号 **[00:00:00]** 更新 |
| 年联动 | frame-04-activity-limit-year | 第2帧 填写 | 选"每人每年"→ 每人每年 **[50]** 个 · 每年 **[1]** 月 **[1]** 号 **[00:00:00]** 更新 |
| 活动商品级 | frame-05-goods-limit-dropdown | 第2帧 填写（F3/F4）| 活动商品"用户兑换限制"**el-select 下拉**新增"每人每月""每人每年"两 option（绿标"PRD新增"）|
| 异常态·校验 | frame-06-activity-save-validation | **第3帧 异常态** | 重置日填 31 号（红框）+ 就地红字"所选31号在小月/2月不存在，按当月最后一天重置（不跳过整月）"（F6）|
| 异常态·门店拦截 | frame-07-goods-store-block | **第3帧 异常态** | 门店活动商品配月/年 → 保存拦截 toast"本期暂不支持门店活动商品配置每人每月/每人每年周期限购…"（F3/F4边界）|
| 结果反馈 | frame-06b-activity-save-success | **第4帧 提交结果** | 保存成功 toast"修改成功" |
| C端受限 | frame-08-cend-limit-reached | C端受限态（兜底C）| 兑换详情"本月已兑 5/5 达上限" + 禁用CTA"可兑换次数已超限" + toast"兑换次数已超限"（375px，⚠️非真实渲染）|

> 本需求是**配置类写操作**（保存即生效，无删除/撤销等不可逆动作）→ 矩阵第6/7帧（二次确认/确认后结果）不适用；第5帧主体列表 = frame-00 活动列表。

## ⚠️ 坐实的 Reviewer 提醒 / 字段订正
- **RV-1 / P-3（重置点默认值/必填）**：默认 = 每月/每年 **1号 00:00:00**（frame-03/04）；选月/年周期后重置点控件必填（X值+重置日+时刻联动出现即需填）。
- **F6 非法日兜底**：frame-06 就地提示"31号遇小月/2月按当月最后一天重置"，不跳周期。
- **★C端文案订正（真实源码 vs draft 假设）**：draft v2 §4/§10 假设达限提示 = "已达兑换上限"，但 C端**真实**源码文案是 CTA 禁用"可兑换次数已超限" + toast"兑换次数已超限"。deliver/harvest 应订正。

## 活动商品级（F3/F4）说明
活动商品限购下拉（el-select）与活动级同为"限购类型 + 数量 + 重置点"配置，形态见 frame-05。
- ⚠️ **边界（PRD F3/F4）**：月/年不允许配在**门店活动商品**上（保存拦截，见 frame-07）。

## 渲染方式与穷尽A/B证据
详见 `_render-notes.md`：起服务命令 / 两处踩坑（openssl flag 在 node16 应去掉、hash路由帧间污染需 about:blank bounce）、真实 el-* 组件计数、C端兜底档C的穷尽证明（build-web 实测只出"当前访问的人有点多"兜底页）。脚本在 `/tmp/render-018.cjs`（8帧主渲染）等。**不写知识库**（PRD 阶段可视产物）。
