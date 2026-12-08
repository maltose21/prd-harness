# 接续 Plan：知识库前后端全景关联升级（56 条能力线）

> 2026-07-15 会话末尾固化。新会话读此文件 + `docs/superpowers/specs/2026-07-15-capability-line-linking-design.md` 即可无缝接续。
> 本任务 PM 定级：**最重要，最大算力，不偷懒不走捷径，可用 agent team、loop 机制、自压缩上下文**。

---

## 当前进度（已完成）

1. **三端前端仓已 clone 到 `~/jd-repos/`**：
   - shop：`fed.shop-brand`（Vue2+Element，35 页真图已截 `docs/prototypes/real-shop/`）
   - C 端：`jdreact-jsbundle-JDReactSEP`（RN，9 页真图 `docs/prototypes/real-client/`）
   - man：`sep-man-fe`（React16+TS+webpack，24 页，**依赖已装好**，真图**未截**）
2. **前端知识层已建**：`domains/finance/knowledge/architecture/frontend-context/`（index + design-tokens + shop 菜单 + sep-good-manage 页）
3. **关联设计定型**：薄链接 + `capability-graph.yaml`（不物化胖档案，经干净 subagent 对抗验证否决胖档案方案）
4. **schema v0.3 定型**：`capability-graph.yaml`，兑换下单 1 条样板节点已填，经 2 轮空白 subagent 对抗验证（过拟合 高→中偏低）

## 下一步（新会话从这里开始）

**Loop 继续，按序：**

### Step A：起 man 服务截 24 页真图 + 抓 man/C 接口
- man 是 React+webpack，起服务命令看 package.json（`start:jd` 用 webpack serve）。**大概率也要 node + host 绑定处理**（参考下方渲染方法）。
- 截图方法同 shop/C：playwright + mock 拦截。man 接口格式待抓（可能同 C 端网关 functionId，或 REST）。
- 产出 man 页真图 `docs/prototypes/real-man/` + 页面档案 `frontend-context/man-fe/*.md`。

### Step B：建断链校验脚本
- `scripts/validate-capability-graph.*`：校验 graph 里每个 `## 标题`、`→行:X` 行名、`frontends.ref` 文件是否真实存在。铺开前必做（防假锚，对抗验证反复强调）。

### Step C：agent team 并行铺 56 条 graph 节点
- 按 capability-map 7 大类分组（兑换核心/商品活动库存/积分/风控黑名单冻结/履约支付物流退款/后台入口/平台数据通用）。
- 每个 agent 认领一类，产出该类能力的 graph 节点（按 v0.3 enum 填 shape/trigger/frontends/arch）+ 补缺的页面档案。
- **主 agent 汇总去重 + 跑校验脚本 + 每批派 reviewer agent 对抗抽检**（PM 要求每步对抗验证、防过拟合）。

### Step D：接入 PRD 流程
- 改 `/extract`、`/draft` skill：命中能力（by_page/by_intent/by_term/by_backend）→ 顺 pointers 现场拼贯通线 → 喂 PRD 的涉及系统/改动点/风险。

---

## 关键踩坑记录（新会话别重踩）

### 前端真实渲染方法（已打通，固化在 frontend-context/index.md）
- **不是 node 版本问题**：本机只有 node v24（nvm ls 显示的 v10-22 是别名没真装）。shop/C 都用 v24 跑通。
- **shop 起服务**：改本地 `vue.config.js`（host:localhost/https:false/port:8099）→ `node node_modules/@vue/cli-service/bin/vue-cli-service.js serve --host 0.0.0.0`。**必须 0.0.0.0**（默认绑 IPv6，curl/playwright 连不上，白屏假象）。`lsof -iTCP:8099 -sTCP:LISTEN` 确认真 listen。
- **白屏根因**：纯前端连不上内网后端→401→数据挂→`Object.keys(undefined)`中断渲染。**解法**：playwright 拦截 XHR/fetch 返回 mock，静态资源放行。
- **shop mock 关键**：`allBusTypesByUser`→`{businessTypesMap:{99:'京东健康'}}`（嵌套，触发 App.vue 初始化链）。
- **C 端**：`npm run web-build` 前须 patch `node_modules/http-deceiver/lib/deceiver.js`（try/catch 包 `process.binding('http_parser')`，node24 已移除该模块）。web 入口 `jsbundles/JDReactSEP.web.js` 已 patch：从 URL query 读 route 注入 initialProps（原本靠 RN 容器注入）。起静态服务 `python3 -m http.server 8100`，URL `?route=<id>&businessType=99`（id 见 route/routes.js）。
- **C 端成功码是 `errorCode:1000` 不是 0**（否则触发"当前访问的人有点多"限流兜底页）。mock 按 functionId 分发。
- playwright 装在 `~/.npm-global/lib/node_modules/playwright`，CJS 用 `require`。
- 截图脚本：`/tmp/shot-all.cjs`（shop）、`/tmp/shot-client.cjs`（C 端）。
- **本地改动**（不在本项目仓库，在 ~/jd-repos）：shop vue.config.js、C 端 .npmrc + http-deceiver patch + web.js patch、man .npmrc。任务完成后 PM 可能要还原。

### schema 决策（对抗验证得出，别推翻重来）
- 薄链接不物化：能力↔页↔后端是三重多对多，胖档案必重复漂移。
- shape 复用 `requirement-type-spines.md` 四类，不新增概念。
- 指针只指 `## 真标题`，能力用 slug/行名不用假锚。
- 索引模糊键（by_intent/by_term）命中越界词返回边界说明（如"退款"不在积分商城域）。

---

## 可复用资产
- capability-map.md（56 条能力，7 大类）+ cross-calls.md（13 节后端调用图）= 后端真相源，扎实，只链接不抄。
- 对抗验证要用**空白上下文 subagent**（general-purpose），PM 明确要求。
