# shop 端 · 购物返积分（sepConsumeGiveScore）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepConsumeGiveScore/`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：①真实渲染截图 `docs/prototypes/real-shop/33-购物返积分.png` ②Vue 组件源码 ③BFF 接口 `src/api/index.js`

---

## 页面定位

商家/运营在**商家后台**配置"用户下单购物后返多少积分"的**名单规则**：维护返积分商品名单（增删）、导出、用查询工具核对某商品是否返积分，并查看所有增删操作的操作日志。是"消费返利"类积分发放在商家侧的**名单运营入口**。

> **返积分基本规则由租户配置决定（returnPointsRule），页面按其分流两种模式**（同一实体两套字段）：
> | returnPointsRule | 名单类型（wareListType）| 名单主键 | 顶部工具栏差异 |
> |------------------|------------------------|---------|---------------|
> | 1 | 商品ID白名单（wareListType=1）| SKUID | 增/删白名单、导出 |
> | 其他（默认 2）| 买手岗ID白名单 + 商品ID黑名单（wareListType=3）| 买手岗ID | 增/删白名单、导出、**黑名单管理**、**查询工具** |
> [from:前端代码 index.vue businessInfo.returnPointsRule + ListTable wareListType]
>
> ⚠️ 截图仅渲染出下半部"操作日志"区块（上半部返积分名单区依赖 `businessInfo.returnPointsRule` 有值才渲染，截图租户可能未配置）。名单区字段以源码为准标注。
> 页面由两大板块纵向拼接：**板块 A 返积分名单**（ListTable）+ **板块 B 操作日志**（主页面 index）。黑名单管理为独立子页（见 consume-give-blacklist.md）。

---

## 板块 A — 返积分名单（页面上半部）

### 区块 A1 — 规则说明（只读提示）

展示：`积分租户：{租户名}（基本返积分规则：商品ID白名单 / 买手岗ID白名单+商品ID黑名单）`。规则文案随 returnPointsRule 切换。[from:前端代码 ListTable]

### 区块 A2 — 查询条件（3 字段）

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 白名单ID（模式2 名单类型时为"商品ID"）| 文本输入 | 用户输入 | 主键随模式变化 |
| 创建时间 | 日期时间区间 | 用户选择 | 起止精确到秒 |
| 创建人erp | 文本输入 | 用户输入 | 操作人域账号 |

操作：搜索 / 重置。

### 区块 A3 — 工具栏

| 操作 | 形态 | 出现条件 | 说明 |
|------|------|---------|------|
| 增加白名单（黑名单模式显"增加黑名单"）| 按钮 | 全部 | 打开上传弹窗 |
| 删除白名单（黑名单模式显"删除黑名单"）| 按钮 | 全部 | 打开上传弹窗 |
| 导出 | 按钮 | 全部 | 浏览器直链下载"购物返积分.xlsx"，固定拉 pageSize=5000 带筛选 |
| 黑名单管理 | 按钮 | 仅买手岗模式（wareListType=3）| 跳转黑名单子页 `cgs-black-list` |
| 查询工具 | 按钮 | 仅买手岗模式（wareListType=3）| 打开查询工具弹窗 |

### 区块 A4 — 名单表格（按模式列数不同）

| 列 | 字段 | 出现模式 | 取值规则 |
|----|------|---------|---------|
| SKUID | skuId | 仅商品ID黑名单模式(2) | — |
| 返积分白名单ID（SKUID / 买手岗ID）| skuId | 白名单模式(1/3) | 标题主键随模式 |
| 返积分比例 | proportion | 白名单模式(1/3) | 展示为"1:{比例}"，空则空 |
| 创建时间 | created | 全部 | — |
| 创建人erp | createdByErp | 全部 | — |

### 区块 A5 — 分页

页容 `[10,20,30,50,100]`，布局：总数 / 每页数 / 上一页 / 页码 / 下一页 / 跳页。

### 弹窗 A6 — 增加/删除名单（上传 Excel）

- 标题随动作+模式："增加/删除 白/黑名单（SKU / 买手岗ID）"。
- 生效提示（业务规则，重要）：
  - 增加白名单：即时生效，以订单完成时间为准；新增 SKU/买手岗ID 与已有白名单重叠则**替换**，按新比例执行。
  - 增加黑名单：已存在的商品ID沿用；即时生效。
  - 删除白/黑名单：即时生效（白名单以订单完成时间为准）。
- 操作：下载对应模板 → 上传 xlsx/xls（≤100M）→ 后端校验（可能提示"存在部分白名单和已生效白名单重叠，确认提交将会覆盖"并给重叠名单下载）→ 确定提交。
- 提交成功后刷新名单列表并联动刷新操作日志。[from:前端代码 ActionDialog + ListTable refreshRecord]

### 弹窗 A7 — 查询工具（仅买手岗模式）

按商品ID查单个商品的返积分命中情况，只读结果表：
| 列 | 字段 | 取值 |
|----|------|------|
| SKUID | skuId | |
| 是否返积分 | returnPoints | 是/否 |
| 是否命中返积分规则 | hitPointsRule | 是/否 |
| 返积分比例 | proportion | "1:{比例}" |
| 所属规则白名单 | whiteList | |
| 是否命中黑名单 | hitBlackList | 是/否 |

---

## 板块 B — 操作日志（页面下半部，截图所示）

### 区块 B1 — 查询条件

| 字段 | 控件 | 值来源 |
|------|------|--------|
| 操作时间 | 日期时间区间 | 用户选择（起止精确到秒）|

操作：搜索 / 重置。

### 区块 B2 — 日志表格（3 列，只读）

| 列 | 字段 | 说明 |
|----|------|------|
| 操作时间 | created | 格式化到秒 |
| 操作人 | createdBy | |
| 操作内容 | opName | 内容旁若有提交记录链接（opContent）可点开新窗看"提交记录"|

### 区块 B3 — 分页

页容 `[10,20,30,50,100]`，同上布局。

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。BFF 路由取自 `src/api/index.js`，返积分名单接口前缀 `marketingReturnPoints/`。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 查询返积分名单 | 购物返积分商品名单查询 | `GET marketingReturnPoints/queryWareList` | shop BFF → web-soa 营销返积分 provider |
| 增加名单（提交）| 添加/修改返积分名单 | `POST marketingReturnPoints/addWareList` | shop BFF → web-soa（买手id规则上限5千条商品）|
| 删除名单（提交）| 删除返积分名单 | `POST marketingReturnPoints/delWareList` | shop BFF → web-soa |
| 上传名单文件 | 名单 Excel 上传校验 | `POST marketingReturnPoints/uploadWareListFile/{businessGroup}/{businessType}/{wareListType}/{actionType}` | shop BFF → web-soa，返回校验结果/重叠名单链接 |
| 导出名单 | 名单导出 | `GET marketingReturnPoints/downloadWareList`（浏览器直链）| shop BFF → web-soa，返回 xlsx |
| 查询工具核对 | 单商品返积分命中查询 | `POST marketingReturnPoints/queryTool` | shop BFF → web-soa |
| 查询操作日志 | 返积分操作日志查询 | `POST marketingReturnPoints/queryOperateLog` | shop BFF → web-soa |

> [from:前端代码 src/api/index.js] `queryWareList`（915 行）、`addWareList`（918）、`delWareList`（923）、`queryOperateLog`（927）、`queryTool`（931）BFF 路由已核实。`uploadWareListFile` 与 `downloadWareList` 未在 index.js 单独封装，为组件内拼接直链（前缀同域 `marketingReturnPoints/`），标 [from:前端代码 ActionDialog / ListTable]。
> 数据源：购物返积分属**消费返利**类积分发放，规则/名单存于 web-soa（营销返积分域），实际发放走 **sep-score 积分中台**发放能力。名单为白/黑名单形态，命中后按比例返积分。
> ⚠️[待补] web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实。名单增删为写操作，"即时生效以订单完成时间为准"是关键业务规则（新单按新名单、历史单按下单时名单）。
