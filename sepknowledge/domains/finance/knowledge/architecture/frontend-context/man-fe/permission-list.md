# man 端 · 权限列表（PermissionList）页面信息架构

> 2026-07-15 建立 · 来源：`~/jd-repos/sep-man-fe/src/pages/Permissions/PermissionList/index.tsx` + 弹窗 `components/AddPermisson/index.tsx`
> 用业务语言描述"运营看到什么、能操作什么"，不写组件类名（核心原则 #2）。
> 归属：man 端 = jd-sep **web-man**，直连不经 BFF [arch:jd-sep]
>
> **三角验证**：源码 ✓ · 接口 ✓ · 截图 ✓（`11-权限列表.png`：查询区"业务组名称 / 租户名称 / 用户Pin / 角色"，表格列 权限ID/业务组/租户名称/用户Pin/登录端/账号体系/角色/修改时间/操作 + "添加"按钮，与源码一致）→ **[已确认]**

---

## 页面定位

运营给某个人（用户 Pin）在某业务组 + 某租户下**授予角色权限**的入口。控制"谁能登哪个端（man 端 / shop 端）、以什么角色、什么账号体系操作哪个租户"。是跨租户权限分配的运营页——比 shop 端多"业务组 / 租户 / 登录端 / 账号体系"多维度。

- 与租户/业务组的关系：先选业务组，再选该组下的租户，再把某个用户 Pin 绑到这个租户上并赋角色。
- 特殊分支：业务组为"店铺会员"（编码 5）时租户量太大，租户下拉只查有权限的；业务组"伊藤"（编码 2025）为父子店，会额外查子店补进租户下拉。

---

## 区块化信息架构

### 区块 1 — 查询条件区（4 项）

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 业务组名称 | 下拉（可搜索）| `/businessGroup/list`（进页拉前 100 条业务组）| 切换业务组会联动重拉租户下拉 |
| 租户名称 | 下拉（可搜索）| 按所选业务组查租户；店铺会员组走"仅有权限的租户"专用查询 | 含"全部"选项 |
| 用户Pin | 文本输入 | 用户输入 | |
| 角色 | 下拉 | 全局枚举 `roleList`（`/common/searchEnum`）| |

操作：查询 / 重置。

> 联动逻辑：切业务组 → 清空并重拉租户下拉；选"全部"租户查询时按空租户下传。

### 区块 2 — 工具栏

| 操作 | 形态 | 行为 |
|------|------|------|
| 添加 | 按钮 | 打开"修改配置"弹窗新增一条权限 |

### 区块 3 — 权限表格（7 显示列 + 操作列）

| 列 | 字段 | 说明 |
|----|------|------|
| 权限ID | id | |
| 业务组 | businessGroup | 映射为业务组名称显示 |
| 租户名称 | businessType | 映射为租户名称；为"全部"（-1）时显空 |
| 用户Pin | userPin | 被授权的账号 |
| 登录端 | accountType | man端（1）/ shop端（2）|
| 账号体系 | accountSystem | 映射全局枚举 `accountSystemList` |
| 角色 | role | 映射全局枚举 `roleList` |
| 修改时间 | modified | |

操作列：
| 操作 | 行为 |
|------|------|
| 删除 | 弹确认框"是否删除？"，确认后删除并刷新 |

### 区块 4 — 分页

支持每页条数切换 + 跳页，默认每页 10 条，显示"共搜索到 X 条数据"。

### 弹窗 — 修改配置（添加权限）

| 字段 | 控件 | 值来源 | 必填 |
|------|------|--------|------|
| 角色 | 下拉 | 全局枚举 `roleList` | 是 |
| 业务组名称 | 下拉（可搜索）| `/operation/tenant/businessGroupList` | 是 |
| 租户名称 | 下拉（输入搜索，带防抖）| 按业务组模糊查租户；伊藤（2025）补子店 | 是 |
| 用户Pin | 文本输入 | 用户输入 | 是 |
| 登录端 | 下拉 | man端（1）/ shop端（2）| 是 |
| 账号体系 | 下拉 | 全局枚举 `accountSystemList` | 是 |

> 弹窗行为：选业务组 → 重置并按输入模糊查租户（防抖 800ms）；全部必填校验通过后提交新建。

---

## 后端能力关联（man 端直连 web-man）

> man 接口写死在 `src/services/permission.ts`（权限增删查）、`business.ts`/`index.ts`（业务组/租户下拉）、`tenant.ts`（弹窗业务组/租户）。清单交叉 `/tmp/man-api/all-endpoints.txt`「permission」「business」「index」「tenant」组。

| 页面操作 | 后端能力 | 接口路径 | 落点 |
|---------|---------|---------|------|
| 查询权限列表 | 权限查询 | `POST /permission/list`（业务组/租户/用户Pin/角色 + 分页）| web-man 权限管理 |
| 添加权限 | 权限创建 | `POST /permission/add`（角色/业务组/租户/Pin/登录端/账号体系）| web-man |
| 删除权限 | 权限删除 | `POST /permission/delete` | web-man |
| 编辑权限（服务层备用）| 权限维护 | `POST /permission/update` | web-man（页面当前未直接用）|
| 查询区·业务组下拉 | 业务组查询 | `POST /businessGroup/list` | web-man |
| 查询区·租户下拉（普通组）| 租户查询 | `POST /operation/tenant/list`（按业务组）| web-man |
| 查询区·租户下拉（店铺会员组）| 有权限租户查询 | `POST /business/getPermissionBusinessType` | web-man，仅店铺会员组（数据量大）|
| 弹窗·业务组下拉 | 业务组查询 | `GET /operation/tenant/businessGroupList` | web-man |
| 弹窗·租户模糊搜索 | 租户查询 | `POST /operation/tenant/list`（业务组 + 名称模糊 + 伊藤补子店）| web-man |
| 角色/账号体系枚举 | 枚举查询 | `GET /common/searchEnum` | web-man，全局共享 |

> ⚠️[待补] web-man 侧对应 controller/service 方法名可用 codegraph 在 jd-sep 仓核实。
