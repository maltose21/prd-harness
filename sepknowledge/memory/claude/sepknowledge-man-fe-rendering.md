---
name: sepknowledge-man-fe-rendering
description: "sep-man-fe(man运营后台前端)真实渲染截图的起服务方法+依赖踩坑,补前端档案时复用"
metadata: 
  node_type: memory
  type: reference
  originSessionId: f04bb237-a9b8-4439-83eb-8beb8100aec1
---

给 sepknowledge 补 man 端(运营后台)前端页面档案时,用真实渲染截图做三角验证的方法。仓库 `~/jd-repos/sep-man-fe`(React16+TS4.2+antd4+webpack5,master 分支,24 功能模块,路由 `src/router.tsx`)。

**起服务(依赖踩坑,2026-07-15 打通):**
- 顶层 `ajv@6` 与 `ajv-keywords@^8` 冲突(缺 `ajv/dist/compile/codegen`)。修:`npm i ajv@8 @types/node@16 --no-save` **一次装两个**(分开装 npm 会互相覆盖回滚)。
- `@types/node` 必须降到 16:新版含 `ffi.d.ts` 用 TS5 `const` 泛型,TS4.2 解析直接崩(50 errors)。
- 启动命令:`LOCAL_ENV=jd ENV=prod NODE_OPTIONS=--openssl-legacy-provider ./node_modules/.bin/webpack serve --config scripts/webpack.dev.js --host 127.0.0.1 --port 8866 --no-open`。host 默认 `local.jd.com`(不在 hosts)用 `--host` 覆盖;node25 触发 OSSL 须 legacy-provider;`cross-env` 不在 PATH 直接内联环境变量。
- 端口被僵尸进程占 → `kill -9` 后重起,确认 `lsof -iTCP:8866 -sTCP:LISTEN` 真监听。

**渲染(playwright 在 `~/.npm-global`):**
- 拦 `**/api/**` 返 `{success:true,failCode:null,data:...}`。man 成功契约看 **failCode≠'401'**(不是 shop 的 errCode:0,也不是 C 端的 errorCode:1000)。
- 拦掉去 `ssa.jd.com` 的 SSO 跳转(failCode==='401'/HTTP401/location含oidc 都会强跳)。
- **BrowserRouter 真实路径深链**(非 hash):`http://127.0.0.1:8866/pm/list`。
- 脚本 `/tmp/shot-man.cjs`(mock 对未知接口返 `[]` 数组防 `.map is not a function`;enumData 字段如 exchangeWareTypeList 要给数组)。真图存 `docs/prototypes/real-man/`。

**接口真值最佳来源=源码不是抓包:** man 接口是相对路径写死在 `src/services/*.ts`(22 文件/149 接口,如 `/ware/list`)。直接读源码提取比运行时抓包准(抓包被 mock 拦截污染,且真实调用打内网域名不含 8866)。符合"代码唯一来源"。

**同能力跨端差异(能力线关键):** man 是跨租户运营视角,同"商品管理"比 shop 商家侧多"业务组/租户/供应商"维度,且 man 商品列表只查看+上下架无建品(shop 有)。这种差异正是 [[sepknowledge-capability-graph-upgrade]] 能力线要捕捉的。

关联:[[sepknowledge-project]] · 前端知识层入口 `domains/finance/knowledge/architecture/frontend-context/index.md`。
