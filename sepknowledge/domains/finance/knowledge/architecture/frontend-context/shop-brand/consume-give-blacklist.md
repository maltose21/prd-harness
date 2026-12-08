# shop 端 · 购物返积分黑名单（sepConsumeGiveScore/blackList）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepConsumeGiveScore/blackList/index.vue`（复用 `../components/ListTable`）
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：①真实渲染截图 `docs/prototypes/real-shop/34-购物返积分黑名单.png` ②Vue 组件源码 ③BFF 接口 `src/api/index.js`

---

## 页面定位

商家/运营在**商家后台**维护**购物返积分的商品ID黑名单**：黑名单内的商品即使命中返积分白名单也不返积分。从"购物返积分"页（买手岗模式）的「黑名单管理」按钮进入。是购物返积分名单体系的**排除项运营入口**。

> **本页 = 购物返积分名单组件（ListTable）的黑名单模式（wareListType=2）**，与 consume-give-score.md 板块 A 同源同组件，仅入参不同。故：
> - 名单主键为"商品ID（SKUID）"；
> - 无"返积分比例"列（比例仅白名单有意义）；
> - 无"黑名单管理""查询工具"按钮（那两个仅买手岗白名单模式 wareListType=3 出现）。
> [from:前端代码 blackList/index.vue ware-list-type="2" + ListTable v-if 分支]
> 页面标题"商品ID黑名单"。三方一致，标 [已确认]。

---

## 区块化信息架构

### 区块 1 — 查询条件（3 字段）

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 商品ID | 文本输入 | 用户输入 | 黑名单模式主键即商品ID |
| 创建时间 | 日期时间区间 | 用户选择 | 起止精确到秒 |
| 创建人erp | 文本输入 | 用户输入 | 操作人域账号 |

操作：搜索 / 重置。

### 区块 2 — 工具栏（3 按钮）

| 操作 | 形态 | 说明 |
|------|------|------|
| 增加黑名单 | 按钮 | 打开上传弹窗（上传商品SKUID黑名单模板 Excel）|
| 删除黑名单 | 按钮 | 打开上传弹窗（上传待删除商品ID）|
| 导出 | 按钮 | 浏览器直链下载"购物返积分.xlsx"（wareListType=2），固定拉 pageSize=5000 带筛选 |

> 无"黑名单管理""查询工具"按钮（黑名单模式不出现）。[from:前端代码 ListTable v-if wareListType===3]

### 区块 3 — 黑名单表格（3 列，只读）

| 列 | 字段 | 说明 |
|----|------|------|
| SKUID | skuId | 黑名单商品ID |
| 创建时间 | created | |
| 创建人erp | createdByErp | |

> 无"返积分比例"列（wareListType!==2 才有）。

### 区块 4 — 分页

页容 `[10,20,30,50,100]`，布局：总数 / 每页数 / 上一页 / 页码 / 下一页 / 跳页。

### 弹窗 5 — 增加/删除黑名单（上传 Excel）

- 标题："增加黑名单" / "删除黑名单"（黑名单模式无 SKU/买手岗后缀）。
- 生效提示（业务规则）：
  - 增加黑名单：黑名单中已存在的商品ID则沿用；**即时生效**。
  - 删除黑名单：**即时生效**。
- 操作：下载"商品SKUID黑名单.xlsx"模板 → 上传 xlsx/xls（≤100M）→ 后端校验 → 确定提交。提交成功后刷新黑名单列表。[from:前端代码 ActionDialog actionType/wareListType=2]

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。与购物返积分主页共用 `marketingReturnPoints/` 系列接口，仅 wareListType=2 区分黑名单。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 查询黑名单 | 购物返积分商品名单查询（wareListType=2）| `GET marketingReturnPoints/queryWareList` | shop BFF → web-soa 营销返积分 provider |
| 增加黑名单（提交）| 添加/修改返积分名单 | `POST marketingReturnPoints/addWareList` | shop BFF → web-soa |
| 删除黑名单（提交）| 删除返积分名单 | `POST marketingReturnPoints/delWareList` | shop BFF → web-soa |
| 上传黑名单文件 | 名单 Excel 上传校验 | `POST marketingReturnPoints/uploadWareListFile/{businessGroup}/{businessType}/2/{actionType}` | shop BFF → web-soa |
| 导出黑名单 | 名单导出（wareListType=2）| `GET marketingReturnPoints/downloadWareList`（浏览器直链）| shop BFF → web-soa，返回 xlsx |

> [from:前端代码 src/api/index.js] `queryWareList`（915 行）、`addWareList`（918）、`delWareList`（923）BFF 路由已核实。`uploadWareListFile`/`downloadWareList` 为组件内拼接直链，路由前缀 `marketingReturnPoints/` 同域，标 [from:前端代码 ActionDialog/ListTable]。
> 数据源：与购物返积分白名单同域（web-soa 营销返积分），黑名单是白名单的排除项，命中黑名单则不返积分（详见 consume-give-score.md 查询工具的 hitBlackList 字段）。
> ⚠️[待补] web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实。黑名单增删为写操作，"即时生效"是关键业务规则。
