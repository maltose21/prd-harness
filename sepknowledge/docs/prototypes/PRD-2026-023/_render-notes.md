# PRD-2026-023 C 端原型渲染说明（_render-notes.md）

> 2026-09-13 · 需求：PLUS 异业权益（类型码 29）兑换命中风控 → C 端提示"请求次数过多，请稍后再试"
> 走的路径：**A/B 真实渲染成功**（真实 build-web bundle + mock 接口），非降级手写。

## 一、结论

- 走通 **路径 A/B（真实渲染）**：加载 C 端真实 build-web bundle（`~/jd-repos/jdreact-jsbundle-JDReactSEP/build-web`），playwright 起本地静态服务 + 拦截接口注入 mock，真实 React 应用真渲染出商详页、二次确认框、命中风控后的失败提示。**未降级、未手写 HTML**。
- 4 张 png 各有同名 html（脚本已剥离，为冻结的静态真实 DOM，双击即所见即所得，是 deliver Check9 落盘条件 + 真伪复核凭据）。

## 二、渲染方法（可复现）

- 渲染脚本：`docs/prototypes/PRD-2026-023/_render.cjs`
- 起服务：`cd ~/jd-repos/jdreact-jsbundle-JDReactSEP/build-web && python3 -m http.server 8300`
  （端口取 8300 是刻意的——C 端 `getApiUrl` 用 `host.includes('300')` 判本地环境；且 build-web 的白屏监控脚本在 hostname 含 `local` 时才跳过，这里靠拦截直接 abort 掉监控脚本）
- 目标页：`http://localhost:8300/index.html?route=ProductDetail&businessType=120804&skuId=100012345678&activityId=88880001&businessGroup=7007&shopId=7007`
- 关键 mock（业务事实，来自源码取证）：
  - `SEP_ACTIVITY_WARE_DETAIL` 返回 `exchangeWareType=29`（PLUS 异业）+ `businessInfo.userType=2`（外部用户，绕开京东 App 内 `JDLogin` 跳登录）
  - `SEP_EXCHANGE_SUBMIT` 返回 `success:false` + 目标文案（模拟命中风控拦截）
  - `SEP_USER_SCORE_NAME_QUERY`→ `scoreName:京豆, isPlus:true`；`SEP_PAGE_RATIO`→ 老版提单（虚拟类当页提单）
- 视口 375×812、DPR 3、UA 含 `jdapp`。示例商品名/价格（2999 京豆）为构造，已在图内横幅标注"示例数据"。

## 三、A/B 曾经卡住的点（已解决，记录供后人）

1. **CORS**：C 端 `fetch` 用 `credentials:'include'`，mock 若回 `Access-Control-Allow-Origin:*` 会被浏览器拒（不允许通配符 + 凭据）。解决：mock 回**回显 origin** + `Access-Control-Allow-Credentials:true`，并处理 OPTIONS 预检。
2. **点"立即兑换"跳登录**：内部用户走 `JDLogin.doLogin` 会跳出页面。解决：`businessInfo.userType=2`（外部用户体系）走 `dealWithClick()` 直连提单，符合异业真实链路。
3. **外部监控脚本 hang**：`sgm-static / jd-jssdk / risk/handler / monitor.js` 等拖住 networkidle。解决：拦截 abort（不影响业务渲染）。

> 以上均为渲染夹具问题，**非 bundle 跑不起来**——真实业务 DOM 全程真渲染（商详名/价格/倒计时/规则/按钮/弹窗均由真实组件产出）。

## 四、关键代码事实（影响原型形态，需求方/研发注意）

> ⚠️ **命中风控后 C 端的真实展示位不是"浮层 toast"，而是"兑换结果弹窗"**（对 type-29 虚拟类而言）。

- type-29 属虚拟类（源码 `ProductDetail/index.js` 分流数组 `[2,15,16,17,23,...,29,30]`），点"立即兑换"→**当页二次确认框**（`components/submitExchange.js` 的 `JDConfirmDialog`："确定要消耗 X 京豆兑换吗"）→ 确认后调提交接口。
- 提交失败（含命中风控，errorCode≠1000）→ 走 `submitExchange.js` 的 **`JDDialog` 结果弹窗**：黄色感叹号图标 + 标题"提交兑换失败" + 灰色副文案（即接口返回的 `errorMsg`）+ "查看其它兑换商品"按钮。**风控命中文案就展示在这个副文案位**（见 `03-风控命中拦截.png`）。
- 另有一个 `JDToast`（`ProductDetail/index.js` 底部，圆角 6 / `rgba(0,0,0,0.55)` / 2 秒）——只用于"用户未登录""当前模式不支持"等轻提示，**当前源码里提交失败不走它**。PM 口径的"toast"更接近这个形态，故额外出 `04-toast变体.png` 作对照（真实 JDToast 组件渲染同文案）。
- **给需求方的取舍**：文案"请求次数过多，请稍后再试"落在哪个位——
  - 现状虚拟类失败＝**结果弹窗**（03 图，需点"查看其它兑换商品"关闭，较重）；
  - 若要"轻提示 toast 自动消失"（04 图形态），需研发把风控命中错误码单独路由到 `JDToast` 而非结果弹窗——这是**前端展示改动**，PRD §3.3 只写了"独立错误标识+文案"，未明确展示形态。建议 deliver §3A 用 03 作主图（现状真实失败位），04 作备选形态，由产研确认最终用弹窗还是 toast。

- **旁证**：build-web bundle（2026-07）里已埋 `SAFETY_NET_ERROR` / `SAFETY_LIMIT_ERROR` 两个风控相关图片常量（图片 hash 命名日期约 2026-10），但**本 bundle 里尚未接入任何展示流程**——说明风控命中的专用视觉在需求落地时可能另有设计，本原型以"现状失败展示位 + 目标文案"为准，形态以产研最终实现为准。

## 五、真实性自证

- bundle 来源：`~/jd-repos/jdreact-jsbundle-JDReactSEP/build-web/{index.html,main.*.js,vendor.*.js,manifest.*.js}`（与 7 月渲出 `docs/prototypes/real-client/01-商品详情.png` 同一套）。
- 4 张 html `scripts=0`（已冻结）、从磁盘重开仍完整渲染出目标文案（03/04 含"请求次数过多，请稍后再试"）。
- 文案一字不差核对：`请求次数过多，请稍后再试`（图内、html 内均一致）。
