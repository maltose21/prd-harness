# PRD-2026-018 原型渲染记录（_render-notes.md）

> 记录：真实渲染的起服务/截图全过程（成功+失败）、字段真伪来源、穷尽 A/B 的证据。供 deliver §3A 复核与真伪审计。

## 一、渲染方式与结论

| 端 | 页面 | 档位 | 结论 |
|----|------|------|------|
| 商家后台（fed.shop-brand） | 活动管理列表 `/activity` | **路径A 真实渲染** | frame-00，真实 el-table 列表 |
| 商家后台 | 活动新建/编辑 `/activity/modify`（活动限购 = el-radio-group） | **路径A+B** | frame-01（现状基线）真实渲染；frame-02/03/04/06/06b 在真实 DOM 上路径B注入"每人每月/每人每年"两 radio + 重置点控件 |
| 商家后台 | 活动商品配置 `/activityShopManage`（用户兑换限制 = el-select） | **路径A+B** | frame-05（下拉新增2项）、frame-07（门店拦截 toast）真实页面 + 注入 |
| C端（jdreact-jsbundle-JDReactSEP） | 兑换商品详情页 | **兜底档C·非真实渲染** | frame-08，穷尽A/B后确认无法离线真实渲染，见下 §四 |

## 二、成功的起服务过程（商家后台，路径A打通）

1. 改本地 `~/jd-repos/fed.shop-brand/vue.config.js` devServer：`host:'localhost'`、`https:false`、`port:8099`、`open:false`。**（已 `git checkout vue.config.js` 还原，不留改动）**
2. `nvm use 16`（v16.20.2）。⚠️ **踩坑1**：`NODE_OPTIONS=--openssl-legacy-provider` 被 node16 拒绝（`--openssl-legacy-provider is not allowed in NODE_OPTIONS`）；作为 CLI 参数 `node --openssl-legacy-provider ...` 也报 `bad option`（node16 用 OpenSSL 1.x，该 flag 是 node17+ 才需要的）。**正解：node16 直接 `node node_modules/@vue/cli-service/bin/vue-cli-service.js serve --host 0.0.0.0`，无需任何 openssl flag。**
3. `lsof -iTCP:8099 -sTCP:LISTEN` 确认真 listen（`node ... TCP *:8099 (LISTEN)`），非只看日志"App running"。
4. playwright（`~/.npm-global`）context.route 拦截所有 XHR/fetch 返 `{errCode:0,success:true,data:<mock>}`，静态资源（js/css/img/localhost:8099）放行。
5. **关键mock（否则白屏）**：`allBusTypesByUser`→`{businessTypesMap:{99:'京东健康'}}`；`getLoadMetadata`→含 `limitType:{1:不限购,2:每人每天,3:活动期间每人,4:每人每天每门店,5:活动期间每人每门店}`；`getBusinessDetail/merchantInfo`→`business:{businessGroup:7007,businessStructure:1,...}`；`getActivityList`→3条示例活动；`getActivityDetail`→现状 activityLimitType:1。
6. **踩坑2（帧间污染）**：hash 路由是同文档跳转，body 级注入的 DOM（下拉面板/toast）会跨帧残留（首轮 frame-06 混入了 frame-05 的下拉）。**正解：每帧截图前 `page.goto('about:blank')` bounce 一次强制重载 + 截图前 `document.querySelectorAll('[data-injected]').forEach(n=>n.remove())` 双保险。**
7. 探针实测两新页面无白屏：`/activity` appLen≈29k（真实 el-table）、`/activityShopManage` appLen≈12k（真实 el-select "用户兑换限制"）。页面残留的 pageerror（`Unexpected token ':'` 等）来自被 stub 的第三方脚本，不影响业务 DOM 渲染。

脚本：`/tmp/render-018.cjs`（8帧主渲染）、`/tmp/probe-018.cjs`（白屏探针）、`/tmp/probe-cend.cjs`+`/tmp/shot-cend.cjs`（C端）。

## 三、真实渲染证据（HTML 存证里的真 el-* 组件数）

| 帧 | el-radio | el-select | el-table | el-input |
|----|---------|-----------|----------|----------|
| frame-00 活动列表 | 0 | 20 | 215 | 23 |
| frame-01 活动配置基线 | 27 | 0 | 0 | 11 |
| frame-03 每人每月选中 | 35 | 0 | 0 | 17 |
| frame-05 活动商品下拉 | 33 | 16 | 0 | 22 |

每张 png 有同路径同名 html（deliver hard-hook 落盘条件），真实 el-* 组件留在 html 里可复核真伪。

## 四、C端为何走兜底档C（穷尽A/B的证明）

- C端 = `~/jd-repos/jdreact-jsbundle-JDReactSEP`，**JDReact React-Native 0.59.9 bundle**，非浏览器 Vue 应用。
- 已尝试其 `build-web/` 产物（web H5 打包）：`python3 -m http.server 8098` 静态起服务，playwright 375px 拦截网络后加载 `index.html`。
- **实测结果**：页面只渲染出兜底页文案"当前访问的人有点多 为了保证大家都能顺畅参与，请稍等片刻哦～ 点击重试"（截图 `/tmp/cend-probe.png`）。RN-web 运行时需真实后端返回商品/活动数据 + 登录态 + 多个远程 CDN 运行时脚本（sgm/m-tk/risk/jssdk）才能 bootstrap 到兑换详情页，离线 mock 无法驱动完整兑换流拿到"达限"态。
- **结论**：C端达限提示无合法的离线真实渲染路径 → 走**兜底档C手写**，但**文案100%取自 C端真实源码**（见 §五），页面结构为高保真示意并显式水印"⚠️ 兜底档C·非真实渲染"。

## 五、字段真伪来源（真实渲染 / PRD新增 / 兜底文案）

**来自真实源码/渲染（未编造）：**
- 活动限购控件形态 = **el-radio-group**（单选 radio，非下拉！）；现有档位 = `1不限购 / 2每人每天x个 / 3活动期间每人x个 / 4与其他活动共用限购数量`（`activityModify/index.vue` L162-183，第4项仅 businessGroup 7007/7001 可见）。限购数量 X = 宽100px 的 el-input，数字过滤。
- 活动商品限购控件形态 = **el-select 下拉**，bind `limitType`；选项来自 `metaData.limitType` 经 `filterObj(...,['1','2','3'])` 过滤（`activityShopManage/index.vue` L80-104；`editDialog.vue` L131-157 同款）。数量 = el-input + append"个"。
- C端达限：CTA 按钮禁用态文案 = **"可兑换次数已超限"**（源码 `btnText`，`exchangeAllowed===false` 时）；toast = **"兑换次数已超限"**（源码 `Toast.MESSAGE`）；正常态 CTA = "立即兑换"/"确认兑换"。⚠️ **纠正 draft v2 §4/§10 假设的"已达兑换上限"——真实文案不是这个**，deliver/harvest 应订正为上述真实文案。
- 真实入口链路：活动管理列表 `/activity`（menu 活动管理）→ 点"新建"/"编辑"→ 路由 `activity-modify`（`/activity/modify`）→ 活动基本信息表单含"活动限购"区。活动商品限购在 `/activityShopManage`（从活动编辑页"新增/追加商品"进入）。

**PRD新增（原型标绿"PRD新增"标签，线上尚不存在）：**
- 活动限购新增 radio "每人每月 x 个""每人每年 x 个"；活动商品下拉新增 option "每人每月""每人每年"。
- 联动重置点控件：月 = `每月[N]号 [时:分:秒]更新`；年 = `每年[M]月[N]号 [时:分:秒]更新`（含 X 数量输入）。控件形态取 draft §3 UI 示意 + D2 自决。
- 默认值（坐实 draft Reviewer RV-1/P-3）：每月/每年 **1号 00:00:00**（frame-03/04）。
- F6 非法日兜底就地红字提示（frame-06）"所选31号在小月/2月不存在，按当月实际最后一天重置，不跳过整月"——PRD F6/§4第6条的产品口径可视化，控件与提示样式仿 el-input error 态。
- 门店活动商品拦截 toast（frame-07）文案"本期暂不支持门店活动商品配置每人每月/每人每年周期限购…"——PRD F3/F4 边界 + §6第3条的产品口径，toast 样式仿 Element `$message.error`。

**⚠️ 推断/示意（非真实渲染，已标注）：**
- frame-08 整帧（C端），见 §四；商品主图、积分价、plus标签均为示意占位。
- frame-07 门店拦截 toast 的具体触发（当前用 businessStructure:1 非门店结构渲染基底页 + 注入 toast 演示"若配门店活动商品则拦截"的结果态，非真跑门店活动商品保存流程）。

## 六、帧清单（对照 interaction-path-matrix 7必需帧）

| 帧文件 | 矩阵帧 | 说明 |
|--------|--------|------|
| frame-00-activity-list | **第1帧 入口发起**（真实入口页） | 活动管理列表 `/activity`，menu选中+列表+"新建"入口，证明限购配置挂在"新建/编辑活动"里 |
| frame-01-activity-config-baseline | 现状基线 | 活动配置表单真实现状（限购 radio 3项+共用项） |
| frame-02-activity-limit-new-options | 第2帧 填写（选项态） | 限购 radio 新增"每人每月/每人每年"两项（未选） |
| frame-03-activity-limit-month | 第2帧 填写（月联动态） | 选"每人每月"→每人每月[5]个 每月[1]号[00:00:00]更新 |
| frame-04-activity-limit-year | 第2帧 填写（年联动态） | 选"每人每年"→每人每年[50]个 每年[1]月[1]号[00:00:00]更新 |
| frame-05-goods-limit-dropdown | 第2帧 填写（活动商品级/F3F4） | 活动商品"用户兑换限制"el-select 下拉新增"每人每月/每人每年"两option |
| frame-06-activity-save-validation | **第3帧 异常态** | 重置日填31号→红框+就地红字兜底提示（F6） |
| frame-07-goods-store-block | **第3帧 异常态** | 门店活动商品配月/年→保存拦截 toast（F3/F4边界） |
| frame-06b-activity-save-success | **第4帧 提交结果反馈** | 保存成功 toast"修改成功" |
| frame-08-cend-limit-reached | C端受限态（兜底C） | 兑换详情"本月已兑5/5达上限"+禁用CTA"可兑换次数已超限"+toast |

> 本需求为**配置类写操作**（无删除/撤销不可逆动作），矩阵第6/7帧（二次确认/确认后结果）不适用——保存即生效、无高危二次确认弹窗。第5帧主体列表 = frame-00 活动列表。

## 七、不写知识库
本目录为 PRD 流程可视产物阶段，不写入知识库；终版确认后由 /harvest 采集（含 §五的 C端真实文案订正）。
