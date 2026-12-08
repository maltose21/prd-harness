# 前端知识索引（frontend-context）

> 2026-07-15 建立 · 前端事实层入口，平级后端 `code-context/`；2026-12-08 复核 3 个有增量前端仓并新增 Saga 页面档案
> 用途：补全"用户实际看到的页面"这一环，与后端事实同构；作为原型生成的信息架构来源。
> 溯源：前端代码事实 [from:前端代码 <file>]｜**真实渲染截图** [from:真实渲染]｜运行时/接口动态返回未验证 ⚠️[待补]
> 本轮基线：fed.shop-brand `85f6e2af9cdd`（master）、jdreact-jsbundle-JDReactSEP `2e577efd1b89`（master）、sep-man-fe `c8f44d6fa218`（release-only，master 仍 `2c817e3ca155`）。本轮只写源码事实；受影响旧截图均标历史/待重截，不生成或伪造渲染图。

---

## ★ 关键方法：真实渲染 > 手抄源码（2026-07-15 打通，两端均成功）

**shop 端**能真实渲染截图，比手抄样式准。踩坑与解法固化如下：
- **起服务**：node（本机仅 v24，实测可用）+ `--host 0.0.0.0`（默认绑 IPv6 导致 curl 不通，是白屏假象主因之一）+ 改本地 `vue.config.js` 关 https/换 localhost/定端口 8099。用 `lsof -iTCP:8099 -sTCP:LISTEN` 确认真 listen（不能只看日志 "App running"）。
- **白屏根因**：纯前端连不上内网后端 → 401 → 数据挂 → `Object.keys(undefined)` 中断渲染。
- **解法**：playwright（装在 `~/.npm-global`）拦截所有 XHR/fetch 返回 `{errCode:0,success:true,data:<mock>}`，静态资源放行。**关键 mock 结构**：`allBusTypesByUser` 必须返回 `{businessTypesMap:{99:'京东健康'}}`（嵌套字段，触发 App.vue 初始化链），`loadMetadata` 给 exchangeWareType/wareStatus 枚举，列表接口给 `{totalCount,wares}`。
- **脚本**：`/tmp/shot-shop.cjs`、`/tmp/shot-all.cjs`（改 `#/hash` 截任意页）。真图存 `docs/prototypes/real-shop/`。
- **真菜单**（此前臆测的菜单是错的）：**商品管理 / 数据中心 / 活动管理 / 订单管理 / 商家管理**（顶栏"京东健康 切换"）。

**C 端**（RN/JDReact）也已渲染成功，坑更深：
- **产物**：仓库自带 `build-web/` 但 JS bundle 不全，须重编：项目 `.npmrc` 配齐京东 scope（`@ares/@jdreact/@legos/@areslabs` → `registry.m.jd.com`），`npm install`，`node ./node_modules/@jdreact/jdreact-core-web/local-cli/cli.js bundle`。
- **老 node 坑**：`jdreact-core-web` 依赖 `http-deceiver`（经 spdy）调 `process.binding('http_parser')`，node12+ 已移除该模块 → 编译崩。**解法**：patch `node_modules/http-deceiver/lib/deceiver.js` 第 21 行，用 try/catch 包 `process.binding('http_parser')`，失败降级到字符串键分支（bundle 静态打包不需要 spdy）。
- **起服务**：`build-web/` 起静态服务器（`python3 -m http.server 8100`），URL 参数驱动路由：`?rn_route=ProductDetail&businessType=99&activityId=18201&skuId=<sku>`。
- **限流兜底根因**：C 端接口走统一网关（`api-sep.duiou.com.cn/api`、`api.m.jd.com`），靠 body `functionId` 区分（`SEP_ACTIVITY_WARE_DETAIL`=商详、`SEP_USER_SCORE_NAME_QUERY`=积分名、`SEP_PAGE_RATIO`=页面配置）。**成功契约 = `res.success===true && res.errorCode===1000`**（不是 0！`errorCode:0` 会触发"当前访问的人有点多"兜底页）。mock 按 functionId 分发 + errorCode 1000。
- **脚本**：`/tmp/shot-client.cjs`（375 视口 isMobile）。真图存 `docs/prototypes/real-client/`。

---

## 覆盖范围

| 端 | 仓库 | 技术栈 | 本地路径 | 状态 |
|----|------|--------|---------|------|
| shop 端（商家后台）| `sep-fe/fed.shop-brand` | Vue2 + Element UI | `~/jd-repos/fed.shop-brand` | ✅ 可真实渲染截图（7 页已截）|
| C 端（用户侧）| `jdreact/jdreact-jsbundle-JDReactSEP` | React Native / JDReact | `~/jd-repos/jdreact-jsbundle-JDReactSEP` | ✅ 可真实渲染（9 页已截，9 页档案已建，见 `jdreact-client/`）|
| man 端（运营后台）| `sep-man-fe` | React16 + TS4.2 + antd4 | `~/jd-repos/sep-man-fe` | 历史真图可用；2026-12-08 新增 1 个 Saga 源码档案（共 17 个页面档案 + index），新页及 3 个列表页待重截|

---

## 文件导航

| 文件 | 内容 |
|------|------|
| `design-tokens.md` | 设计规范（主色/字号/间距/圆角/组件风格），原型视觉基座 |
| `shop-brand/sep-good-manage.md` | 商品管理页信息架构（查询区/工具栏/表格/操作）+ 后端能力关联 |
| `shop-brand/_menu-and-pages.md` | shop 真实菜单 + 各页信息架构（从真图提取；库存执行结果 2026-12-08 源码增量待重截）|
| `man-fe/saga-transaction.md` | 积压 Saga 事务查询页（2026-12-08 新建，源码事实，未渲染）|
| `real-shop/*.png`（在 docs/prototypes）| **shop 全 35 页真实渲染截图** |
| `real-client/*.png`（在 docs/prototypes）| **C 端 9 页真实渲染截图** |
| `editable-shop/*.proto.html` | 语义化可编辑原型（交互调整载体，按需生成）|

---

## 全页面清单（真图已截，docs/prototypes/）

**shop 端 35 页**（`real-shop/`）：商品管理、新建京东商品、新建自定义商品、分组管理、热门商品、活动管理(旧)、活动管理(新)、订单管理、发货模板、数据中心、数据看板、商家管理、账号管理、积分管理、积分记录、积分概览、用户记录、积分计划、渠道分析、积分发放、联盟管理、黑名单、积分清零、限购管理、店铺素材中心、店铺模板、活动奖品池、单品抽管理、签到管理、青绿积分、门店管理、兑换优惠价活动、购物返积分、购物返积分黑名单、切换店铺。
> `:param` 详情/编辑页（如 activity/modify、exchange/detail、createGoods 编辑态）需上级页跳转带数据，单独按需截。

**C 端 9 页**（`real-client/`）：商品详情、商品列表(GoodsList)、订单列表、订单详情、结算页(Settlement)、积分明细(ScoreList)、地址管理(AddressList)、物流详情、活动规则(RuleInfo)。
> C 端路由：`build-web/index.html?route=<id>&businessType=99&...`（route id 见 `route/routes.js`）。部分页列表数据为示例（mock 字段未逐一对齐），但页面结构真实。

## 2026-12-08 运行监控源码增量

- **F-C-07**：C 端 SGM Web 从 4.2.0 升至 4.3.1；生成 bundle 同步变化，但不把 bundle 变化另计为业务事实。本条仅源码事实，不证明监控后台已收到新数据。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `2e577ef` `web/index.tpl.vm:27`]
- 商品列表、商详、结算页的 2026-07-15 截图均为历史版本，受本轮切量/签名/身份/成功分流影响的页面待重截；本轮未生成任何新图。

---

## 与后端事实的关系

前端页面是"后端能力的入口"。链路：**页面 → BFF（login4shop）→ web-soa provider**。
- 页面 ↔ 后端能力关联 → 见 `capability-map.md`（商品管理条目已补前端入口指针）。
- 跨仓调用 → 见 `cross-calls.md`。

不新建平行图谱，只给现有能力/调用图补"入口"环（奥卡姆剃刀）。

---

## 待补清单

- ~~man 后台页面档案~~ ✅ 已建（`man-fe/` 16 页 + index，渲染方法见 man-fe/index.md）。剩余非业务页（FormDemo/TestTool 等）不建。
- shop 端其余 13 页信息架构（Phase 2）。
- C 端 12 页静态提取 + 运行时数据标注（Phase 2）。
- web-soa 侧 JSF provider 方法名与 BFF 路由的精确映射（按需 codegraph 核实）。
