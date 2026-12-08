# man 端知识（sep-man-fe · 运营后台）

> 2026-07-15 建立 · 来源：`~/jd-repos/sep-man-fe`（React16 + TS4.2 + antd4）；2026-12-08 增量按 origin/release `c8f44d6fa218`，master 仍 `2c817e3ca155`，不把 release 误写成 master
> 归属：man 端 = jd-sep **web-man**（369 路由 / 68 controller，ERP 水印 + SSO + 租户管理）[arch:jd-sep]
> 用业务语言描述"运营看到什么、能操作什么"，不写组件类名（核心原则 #2）。本轮新增/修改均为源码事实，未重新渲染或调用运行时接口。

---

## man 端定位

JD **员工/运营**侧的积分商城管理后台（区别于 shop 商家侧、C 端用户侧）。核心特征：**跨租户视角**——运营在这里配置业务组、租户、商品、活动、积分渠道、权限，下发到各租户。同一"商品管理"能力，man 端比 shop 端多"业务组/租户/供应商"维度（运营管跨租户，商家管单店）。

## 三端中的位置

`man 配置 → shop 商家设置 → C 端用户使用`。man 是**配置源头**（P8 三层下放的第一层）。

## 菜单结构（真实渲染，router.tsx）

| 一级菜单 | 页面 |
|---------|------|
| 租户管理 | 业务组列表 / 租户列表 / 业务映射Appid / 业务身份管理 / 权限列表 / 私有积分 / 调用积分中台参数查询 |
| 商品管理 | 优惠券类型 / 类目列表 / 商品列表 |
| 活动管理 | 兑换活动 |
| 数据中心 | 数据中心 |
| 账号管理 | 账号列表 |
| 系统管理 | 系统配置 / 积分渠道列表 / 模板管理 / 一品多商白名单 / 任务管理 / 订单日志查询 / **积压Saga事务查询**（2026-12-08 源码新增） |
| 管理工具 | 生成C端链接（自测工具，非业务） |
| 营销中心 | 模板发布 / 活动类型管理 / 组件管理 / 素材管理 |

> ⚠️ 积分通兑（ScoreUnion/ScoreStatistic）在 router.tsx **被整段注释**，man 端当前不启用，入口在别处。
> **F-MAN-01（2026-12-08 源码）**：新增 `/system/sagaTransaction`「积压Saga事务查询」菜单；服务接 `/exchangeOrder/recovery/transactions/page` 与 `/transaction?txId=...`。页面档案为新建 `saga-transaction.md`，未渲染。[from:前端代码 sep-man-fe origin/release @ `4ed9596`,`c34875b` `src/router.tsx:415-423`；`src/services/sagaTransaction.ts:64-75`]

## 真实渲染方法（2026-07-15 打通）

- **起服务**：`~/jd-repos/sep-man-fe`，node_modules 已装。踩坑固化：
  - **依赖冲突**：顶层 `ajv@6` 与 `ajv-keywords@^8` 冲突（缺 `ajv/dist/compile/codegen`）→ `npm i ajv@8 @types/node@16 --no-save` **一次装两个**（分开装会互相覆盖）。`@types/node` 须降到 16（新版含 `ffi.d.ts` 用 TS5 `const` 泛型，TS4.2 解析崩）。
  - **启动**：`LOCAL_ENV=jd ENV=prod NODE_OPTIONS=--openssl-legacy-provider ./node_modules/.bin/webpack serve --config scripts/webpack.dev.js --host 127.0.0.1 --port 8866 --no-open`（host 默认绑 `local.jd.com` 不在 hosts，用 `--host` 覆盖；node25 触发 OSSL 须 legacy-provider）。
  - **端口占用**：旧进程僵死占 8866 → `kill -9` 后重起。
- **渲染**：playwright（`~/.npm-global`）拦 `**/api/**` 返 `{success:true,failCode:null,data}`（man 成功契约看 **failCode≠'401'**，不是 errCode），拦掉去 `ssa.jd.com` 的 SSO 跳转。**BrowserRouter 真实路径深链**（非 hash）：`http://127.0.0.1:8866/pm/list`。脚本 `/tmp/shot-man.cjs`。真图存 `docs/prototypes/real-man/`。
- **接口真值**：man 接口是相对路径写死在 `src/services/*.ts`（22 文件 / 149 接口），**直接读源码比运行时抓包准**（抓包被 mock 拦截污染）。清单见各页档案的"后端能力关联"表。

## 页面档案导航

| 档案 | 页面 | 关联能力 |
|------|------|---------|
| `product-list.md` | 商品列表 | 商品管理 |
| `activity-list.md` | 兑换活动 | 活动管理 |
| `category-list.md` | 类目列表 | 商品分类 |
| `coupon-type.md` | 优惠券类型 | 优惠券 |
| `integral-channel.md` | 积分渠道列表 | 积分渠道管理 |
| `account-list.md` | 账号列表 | 用户/账号管理 |
| `data-center.md` | 数据中心 | 数据统计/看板 |
| `tenant-list.md` | 租户列表 | SaaS/多租户 |
| `business-list.md` | 业务组列表 | SaaS/多租户 |
| `business-identity.md` | 业务身份管理 | SaaS/多租户 |
| `permission-list.md` | 权限列表 | 权限管理 |
| `score-private.md` | 私有积分 | 积分渠道管理 |
| `system-config.md` | 系统配置 | 配置管理 |
| `whitelist.md` | 一品多商白名单 | 商品管理 |
| `order-log.md` | 订单日志查询 | 兑换日志 |
| `saga-transaction.md` | 积压Saga事务查询（2026-12-08 新建） | 异常事务查询/单条处理 |
| `task-list.md` | 任务管理 | 平台/通用 |

## 共享表单控件（2026-12-08 源码增量）

- **F-MAN-06**：共享输入框默认 placeholder 从「请选择」改为「请输入」，新增去中文 normalize 与 onBlur 扩展；活动列表和商品列表的业务组/租户编码输入直接使用，分别见 `activity-list.md`、`product-list.md`。[from:前端代码 sep-man-fe origin/release @ `9d1279b` `src/components/FormElement/NormalInput.tsx:7-28`]

## 与后端事实的关系

页面 → web-man controller（369 路由）→ service 层。man 接口不经 BFF（区别于 shop 的 login4shop BFF），直连 web-man。跨仓调用见 `../cross-calls.md`，后端能力归属见 `../capability-map.md`。
