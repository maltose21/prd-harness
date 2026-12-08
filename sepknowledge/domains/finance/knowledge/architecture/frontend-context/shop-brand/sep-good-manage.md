# shop 端 · 商品管理（sepGoodManage）页面信息架构

> 2026-07-15 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepGoodManage/`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]

---

## 页面定位

商家/运营在**商家后台**管理积分兑换商品的入口：查询商品、新建各类兑换商品、上下架、编辑、批量上传京东商品。是"兑换能力"面向商家侧的配置入口。

子页面（5）：
| 子页 | 作用 |
|------|------|
| 商品列表（goodsManage）| 主页：查询 + 列表 + 操作，**本切片重点** |
| 新建商品（createGoods）| 按商品类型分流的建品表单（自营实物/京豆/红包/优惠券/自定义等）|
| 商品详情（goodDetail）| 查看单品详情（来源类型 7 只读）|
| 分组管理（groupManage）| 商品分组维护 |
| 热门商品（hotGoodManage）| 热门位管理 |

---

## 商品列表页（主页）信息架构

### 区块 1 — 查询条件（6 字段）

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 商品ID | 数字输入 | 用户输入 | 有最大长度限制 |
| 业务商品ID | 文本输入 | 用户输入 | 带问号说明："外部来源的商品，在对方系统中的商品ID" |
| 商品名称 | 文本输入 | 用户输入 | 最多 50 字 |
| 商品分组 | 下拉（可搜索）| 接口返回分组列表 | 含"全部" |
| 商品来源 | 下拉 | ⚠️[待补] 接口 metaData.exchangeWareType 动态返回 | 含"全部" |
| 商品状态 | 下拉 | 上架 / 下架 | 含"全部" |

操作：搜索 / 重置。

### 区块 2 — 工具栏（新建 + 批量）

| 操作 | 形态 | 条件 |
|------|------|------|
| 新建 | 下拉菜单，按商品来源类型分流建品 | 类型列表来自接口，排除类型 7 |
| 批量上传京东商品 | 按钮 | 仅特定业务分组可见（businessGroup ≠ 2025）|
| 上传记录 | 按钮 | 同上 |

> 新建的商品类型分两种建品模式：自定义模式（类型 6/11-18/23-30）走自定义建品页，其余走标准建品页。[from:前端代码 isCustomGoods]

### 区块 3 — 商品表格（9 列 + 操作列）

| 列 | 字段 | 说明 |
|----|------|------|
| 商品ID | id | |
| 业务商品ID | wareBusinessId | 带问号说明 |
| 兑换商品名称 | wareShowName | 过长截断，hover 显示全名 |
| 商品分组 | categoryName | |
| 商品来源 | exchangeWareType | ⚠️[待补] 枚举值接口返回 |
| 商品库存 | stock | |
| 预占库存 | preStock | 带问号说明："积分兑换或营销活动设置的预留商品数量" |
| 已消耗数量 | alreadyExchangeQty | |
| 商品状态 | status | 上架 / 下架 |

操作列（右侧固定）：
| 操作 | 出现条件 |
|------|---------|
| 编辑 | 商品来源 ≠ 7 |
| 详情 | 商品来源 = 7（外部来源，只读）|
| 上架/下架 | 按当前状态切换（上架态显"下架"，反之）|

### 区块 4 — 分页

页容 `[10,20,30,50]`，布局：总数 / 每页数 / 上一页 / 页码 / 下一页 / 跳页。

### 弹窗

- 上下架确认弹窗（common-dialog）。
- 批量上传弹窗、上传记录弹窗。

---

## 后端能力关联（全链路）

> 详见 `capability-map.md`「商品管理」条目 + `cross-calls.md`。页面经 login4shop BFF → web-soa。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 查询商品列表 | 商品查询 | `POST ware/list` | shop BFF → web-soa 商品查询 provider |
| 查看详情 | 商品详情 | `POST ware/detail` | shop BFF → web-soa |
| 新建/编辑商品 | 商品创建/维护 | 建品页表单提交 | shop BFF → web-soa |
| 上下架 | 商品状态变更 | `PUT ware/modify/status` | shop BFF → web-soa |
| 分组下拉 | 商品分类 | `getCategoryInfo` | shop BFF → web-soa 分类缓存 |
| 商品元数据（来源/状态枚举）| 元数据查询 | 元数据接口（1-分组/2-类型/3-状态/6-兑换商品类型…）| shop BFF → web-soa |
| 库存/预占/已消耗展示 | 库存查询 | 随 `ware/list` 返回 | 关联 ware-stock，web-soa 为 master |

> [from:前端代码 src/api/index.js] BFF 路由已核实。`ware/*` 是 login4shop BFF 的 HTTP 路由，BFF 内部再 JSF 调 web-soa（157 consumer→soa）。
> ⚠️[待补] web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓进一步核实（非本切片必需）。
