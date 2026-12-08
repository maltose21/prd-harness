# man 端 · 租户列表（TenantList）页面信息架构

> 2026-07-15 建立 · 来源：`~/jd-repos/sep-man-fe/src/pages/TenantManage/TenantList.tsx` + 子表 `components/SubTenantList.tsx`
> 用业务语言描述"运营看到什么、能操作什么"，不写组件类名（核心原则 #2）。
> 归属：man 端 = jd-sep **web-man**，直连不经 BFF [arch:jd-sep]
>
> **三角验证**：源码 ✓ · 接口 ✓ · 截图 ⚠️[待补]——`08-租户列表.png` 页面路由渲染成功、左侧导航高亮"租户列表"，但正文报错 `channelList.map is not a function`（mock 把业务组下拉数据返成非数组），查询区/表格未渲染出来。页面存在性确认，正文布局以源码为准。真实数据下正文可正常渲染。

---

## 页面定位

运营在运营后台按**租户**（businessType 维度）查询、启停、新建的入口。**跨租户视角**：一个业务组下挂多个租户，租户之间可有父子层级（有子租户的行可展开看子租户）。是 SaaS 多租户体系里"租户"这一层的运营管理页。

- 与 shop 端差异：shop 商家只看自己单店，man 端运营跨所有租户查、可启停任意租户。
- 与业务组列表差异：业务组是租户的上层分组（一个业务组含多个租户），此页是租户本身。

---

## 区块化信息架构

### 区块 1 — 查询条件区（4 项）

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 业务组 | 下拉 | `/operation/tenant/businessGroupList` 返回的业务组（编码+名称）| |
| 兑换类型 | 下拉（多选，可折叠标签）| 全局枚举 `exchangeWareTypeList`（`/common/searchEnum`）| 多选后以逗号拼接下传 |
| 状态 | 下拉 | 全局枚举 `userStatusEnumMapList` | 启用 / 停用 |
| 搜索方式 + 关键词 | 下拉 + 文本输入 | 搜索方式：按名称筛选 / 按编码筛选 | 选"按名称"关键词作租户名称查；选"按编码"关键词作租户编码查 |

- 固定下传"顶级租户"标识（upperBusinessType = -1），即列表默认只列顶级租户，子租户走行展开。
- 操作：提交 / 重置。
- 页面另有"优惠券兑换类型"筛选项在源码中被注释，当前不展示。

### 区块 2 — 工具栏

| 操作 | 形态 | 去向 |
|------|------|------|
| 新建 | 按钮 | 进入新建租户向导（多步表单：租户信息→主账号→业务信息→App配置）|

### 区块 3 — 租户表格（8 显示列 + 操作列）

| 列 | 字段 | 说明 |
|----|------|------|
| 租户编码 | businessType | 租户唯一编码 |
| 业务组 | businessGroupName | 所属业务组名称 |
| 租户名称 | name | |
| 经营结构 | businessStructure | 单店 / 多级 |
| 商品兑换类型 | exchangeWareTypeName | 该租户支持的商品兑换类型 |
| 优惠券兑换类型 | exchangeCouponCategoryName | 该租户支持的优惠券兑换类型 |
| 状态 | businessStatus | 启用 / 停用（映射全局状态枚举）|
| 创建时间 | created + createdBy | 时间 + 创建人两行 |

操作列（右侧固定）：
| 操作 | 行为 |
|------|------|
| 查看 | 进入租户详情页（只读查看该租户配置）|
| 启用 / 停用 | 按当前状态切换（当前停用则显"启用"，反之显"停用"），点击弹确认框 |

### 区块 4 — 子租户展开行（父子租户）

有子租户的行（子租户数 > 0）可展开，展开后是一张子表，按"父租户编码"查该父下的子租户。

| 子表列 | 字段 | 说明 |
|--------|------|------|
| 租户编码 | businessType | |
| 渠道 | businessGroupName | |
| 租户名称 | name | |
| 经营结构 | businessStructure | 单店 / 多级 |
| 兑换类型 | exchangeWareTypeName | |
| 状态 | businessStatus | 启用 / 停用（映射 启用=1/停用=2）|
| 创建时间 | created | |
| 操作 | — | 查看 / 启用停用切换 |

### 区块 5 — 分页

支持每页条数切换 + 跳页，默认每页 10 条，显示"共搜索到 X 条数据"。

### 弹窗

- 启用/停用确认框："确认启用/停用租户吗"，确认后调启停接口并刷新当前页。

---

## 后端能力关联（man 端直连 web-man）

> man 接口是写死在 `src/services/tenant.ts` 的相对路径，直连 web-man（不经 shop 的 login4shop BFF）。清单交叉 `/tmp/man-api/all-endpoints.txt`「tenant」组。

| 页面操作 | 后端能力 | 接口路径 | 落点 |
|---------|---------|---------|------|
| 业务组下拉 | 业务组查询 | `GET /operation/tenant/businessGroupList` | web-man 租户管理 |
| 查询租户列表 / 子租户 | 租户查询 | `POST /operation/tenant/list`（业务组/兑换类型/状态/名称或编码/父租户/分页）| web-man 租户管理 |
| 查看详情 | 租户详情 | `POST /operation/tenant/details/${businessType}`（详情页调用）| web-man |
| 启用租户 | 租户状态变更 | `POST /operation/tenant/enable/${businessType}` | web-man |
| 停用租户 | 租户状态变更 | `POST /operation/tenant/disable/${businessType}` | web-man |
| 新建租户（向导）| 租户创建 + 账号 + 业务配置 | `POST /operation/tenant/add`、`/operation/tenant/permission/add`、`/operation/tenant/account/add`、`/operation/tenant/ware/save`、`/operation/tenant/businessAppConfig/add` 等 | web-man（多步提交）|
| 兑换类型/状态枚举 | 枚举查询 | `GET /common/searchEnum` | web-man，全局共享 |

> ⚠️[待补] web-man 侧对应 controller/service 方法名可用 codegraph 在 jd-sep 仓核实（非本切片必需）。
