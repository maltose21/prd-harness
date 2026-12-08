---
name: sepknowledge-shop-fe-rendering
description: "fed.shop-brand(shop商家后台前端)真实渲染截图方法+白屏根因(publicPath /sep/),做 shop 原型/补档案时复用"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 7da47417-7a91-49f2-8ecd-d03c90c8c6be
  modified: 2026-08-13T08:39:45.574Z
---

给 sepknowledge 做 shop 端（商家后台）原型或补前端档案时，用真实渲染截图的方法。仓库 `~/jd-repos/fed.shop-brand`（Vue2+Element UI，qiankun 微前端子应用，node v25 可用，node_modules 已装）。与 man 端方法不同（man 见 [[sepknowledge-man-fe-rendering]]）。

**白屏根因（2026-07-21，花8轮才定位，务必先看）：**
- `vue.config.js` 里 `publicPath: '/sep/'`（dev 也是），所以**正确访问 URL = `http://localhost:8099/sep/#/activity`**（hash 路由）。**根路径 `/` 访问必白屏**——chunk 挂在 `/sep/` 下，根路径加载不到 JS，Vue 从不 mount（`#app` innerHTML 长度=0、零报错，极具迷惑性）。
- 这是白屏首因，排在 host/mock/node版本之前。appLen=0 且无 pageerror 时，第一个就查 publicPath 前缀。

**起服务：**
- 改 `vue.config.js`：`devServer.host:'0.0.0.0'`（默认 `local.jd.com`+https 连不上）、`https:false`、`port:8099`，加 `lintOnSave:false`（否则改 .vue 时 prettier 格式警告被 eslint-loader 当编译错误阻断 HMR）。
- 起：`node node_modules/@vue/cli-service/bin/vue-cli-service.js serve --host 0.0.0.0`（默认 node v25 实测可用，不必 nvm16）。`lsof -iTCP:8099 -sTCP:LISTEN` 确认真 listen。
- 改 vue.config 要重启才生效；改 .vue 源码 HMR 自动重编。

**渲染（playwright 在 `~/.npm-global`）：**
- URL **必须带 `/sep/`**。拦 XHR/fetch 返 `{errCode:0,success:true,data}`（shop 成功契约=errCode:0，区别于 man 的 failCode、C端的 errorCode:1000），静态资源(script/stylesheet/font/image)放行。
- 关键 mock：`allBusTypesByUser`→`{businessTypesMap:{99:'京东健康'}}`（触发 App 初始化链，否则白屏）、`loadMetadata`→枚举、列表接口按各页 service 名（如活动商品 `listUnFinishActivityWare`→`{totalCount,activityWares}`、库存任务 `inventoryJobList`→`{isStock,inventoryJobResults,totalCount}`）。
- **点击用 JS `page.evaluate` 触发**，不用 playwright 原生 click——弹窗层 `.el-dialog__wrapper` 会拦截 pointer events 导致 click 超时。
- 脚本残留 `/tmp/flow4.cjs`(现状流程)、`/tmp/flow5.cjs`(改造后)。真图存 `docs/prototypes/real-shop/`(35张)、`docs/prototypes/PRD-2026-003/`(本次)。

**基于真实页面改（PM 硬要求，手抄不行）：** 要在真实页上加控件（如加批量按钮），**直接改真实 .vue 源码**（如 `src/views/sepActivityManage/components/GoodTable.vue`），HMR 热更新后截图，**截完 `git checkout` 还原**（不留改动在仓库）。这才是"基于真实页面改"，比 DOM dump 或手抄准。

**接口真值来源=源码：** shop 接口相对路径写死在 `src/api/index.js`；组件在 `src/views/sep{模块}/`。读源码提取比抓包准。

**⚠️ shop 有两套活动页，做原型前必先确认用哪套（2026-08-13 PRD-2026-015 踩坑）：**
- **老版**`src/views/sepActivityManage/`：限购配置是**页面内联表单**。活动级=编辑活动页 `#/activity/modify?id=`「活动限购」radio 组（不限购/每人每天/活动期间每人）；活动商品级=活动商品信息页 `#/activityShopManage?id=`「用户兑换限制」下拉+数量框。`activityModify` 用 `pageType`(1创建/2详情/3编辑)控展单，`modifyable = new Date()<startTime && status===1` 且 **startTime 须时间戳数字**(字符串比较得 NaN→按钮不出)。
- **新版**`src/views/sepActivity/activityList/`（路由 `/event*`）：限购在 `components/editDialog.vue`**弹窗**里。
- 两套形态完全不同（内联 vs 弹窗），默认别猜——PM 要的通常是老版。踩过：默认做了新版弹窗被 PM 纠正重做。

关联：[[sepknowledge-prd-2026-003-batch-stock]]（首次用此法做原型）· [[sepknowledge-man-fe-rendering]]（man端对称方法）· design-tokens 在 `frontend-context/design-tokens.md`。
