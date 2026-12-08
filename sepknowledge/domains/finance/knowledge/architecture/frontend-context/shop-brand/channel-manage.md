# shop 端 · 积分计划 / 积分渠道管理（channelManage）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepIntegralManage/channelManage/`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：①真实渲染截图 `docs/prototypes/real-shop/18-积分计划.png` ②Vue 组件源码 ③BFF 接口 `src/api/index.js`

---

## 页面定位

商家/运营在**商家后台**为某一种积分（私有积分或联盟积分）管理**发放渠道（积分计划）**：查询渠道、创建渠道、启用/禁用、编辑、看详情。渠道定义"这种积分从哪个来源、按什么规则发放"（消费返利 / 营销活动 / 其他）。从"私有积分"卡片的「渠道管理」进入，路由带 scoreId + scoreType。

> 页面按积分类型分流渲染：
> | scoreType | 渲染内容 | 说明 |
> |-----------|---------|------|
> | 1（私有积分）| 本页主体（渠道列表）| 本切片重点 |
> | 2（联盟积分）| 联盟渠道管理子视图 | 另一套联盟积分渠道界面，见文末 |

> ⚠️ **三方一致性提示（重要）**：真实渲染截图（release 部署版，标题"积分计划"）与本地 master 源码存在字段命名/列差异：
> - 截图查询区仅 2 项（计划状态、计划名称）；源码为 3 项（状态、渠道名称、渠道code）。
> - 截图表格 8 列（计划ID/渠道编码/计划名称/计划类型/创建时间/有效期/状态/操作）；源码 7 列（渠道code/渠道名称/渠道类型/创建时间/有效期/状态/操作），无独立"计划ID"列。
> - 术语：截图用"计划"，源码用"渠道"（同一实体 scoreIncrChannel 的两种叫法）。
> 说明业务已将"渠道"对外表述为"积分计划"，且 release 版新增了计划ID 展示列。**字段/控件以源码为准标注，命名差异如上**。⚠️[待补] release 分支 `channelManage/index.vue` 可用 `git show origin/release:` 核实截图版列结构。

---

## 区块化信息架构（scoreType=1 私有积分渠道列表）

### 区块 1 — 查询条件

| 字段 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 计划状态（源码：渠道状态）| 下拉 | 可用 / 禁用 / 全部状态 | 默认全部 |
| 计划名称（源码：渠道名称）| 文本输入 | 用户输入 | — |
| 渠道code | 文本输入 | 用户输入 | ⚠️ 仅源码有，截图未见（release 疑似移除）|

操作：搜索（重置查询回第 1 页）。截图另有"重置"按钮，源码查询区未见独立重置，标 ⚠️[待补]。

### 区块 2 — 工具栏

| 操作 | 形态 | 说明 |
|------|------|------|
| 创建计划（源码：创建积分渠道）| 按钮 | 跳转渠道新建表单，路由带 scoreId/scoreType/-1 |

> "手动发放"按钮 + 上传弹窗在源码中注释未开放。[from:前端代码 showDialog / 注释]

### 区块 3 — 渠道（计划）表格（源码 7 列）

| 列 | 字段 | 取值规则 |
|----|------|---------|
| 渠道code（截图：渠道编码）| channelCode | 渠道编码 |
| 渠道名称（截图：计划名称）| incrChannelName | |
| 渠道类型（截图：计划类型）| incrChannelType | 1=消费返利 / 2=营销活动 / 3=其他 |
| 创建时间 | created | 格式化"年.月.日 时:分:秒"，空显"-" |
| 有效期 | incrChannelTermType | 1=长期有效；否则展示 起~止 时间区间 |
| 状态 | channelStatus | 1=可用（成功标签）/ 其他=禁用（危险标签）|

> 截图额外的"计划ID"列源码无对应列，标 ⚠️[待补]。

操作列（3 个行内操作）：
| 操作 | 行为 | 条件 |
|------|------|------|
| 禁用 / 启用 | 二次确认后切换状态（可用↔禁用）| 按当前状态显示相反动作 |
| 详情 | 跳转渠道详情页（路由带渠道 ID）| — |
| 编辑 | 跳转渠道编辑表单（路由带 scoreId/scoreType/渠道 ID）| — |

### 区块 4 — 分页

页容 `[10,20,30,50]`，布局：总数 / 每页数 / 上一页 / 页码 / 下一页 / 跳页。

### 子页面（路由跳转，非本切片展开）

| 子页 | 路由 | 作用 |
|------|------|------|
| 创建/编辑渠道 | `/integration/channel-action/:scoreId/:scoreType/:id`（id=-1 新建）| 配置渠道来源与发放规则（表单较大，⚠️[待补] 字段清单）|
| 渠道详情 | `/integration/channel-detail/:id` | 只读查看渠道配置（⚠️[待补] 字段清单）|
| 联盟积分渠道 | scoreType=2 时同页渲染联盟子视图 | 联盟积分的渠道管理（⚠️[待补]）|

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。BFF 路由取自 `src/api/index.js`。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 查询渠道（计划）列表 | 积分渠道列表/条件查询 | `POST scoreChannel/list` | shop BFF → web-soa 积分渠道 provider |
| 创建渠道 | 积分渠道创建 | `POST scoreChannel/add` | shop BFF → web-soa |
| 编辑渠道 | 积分渠道修改 | `POST scoreChannel/edit` | shop BFF → web-soa |
| 渠道详情 | 积分渠道详情 | `GET scoreChannel/detail/{scoreIncrChannelId}/{businessType}` | shop BFF → web-soa |
| 启用/禁用 | 积分渠道启用或禁止 | `POST scoreChannel/operate` | shop BFF → web-soa（传新旧状态 + 渠道 ID）|
| 联盟积分渠道列表 | 联盟积分列表 | `POST scoreUnion/list` | shop BFF → web-soa（scoreType=2 子视图）|

> [from:前端代码 src/api/index.js] `scoreChannel/list`（662 行）、`add`（668）、`operate`（674）、`detail`（680）、`edit`（689）、`scoreUnion/list`（702）BFF 路由已核实。
> 数据源：积分渠道/计划属 **sep-score 积分中台**能力域（积分发放/渠道/风控 SaaS），web-soa 聚合后经 login4shop BFF 透出。渠道是"积分产品（scoreProduct）"下的发放通道，一个私有积分挂多个渠道。
> ⚠️[待补] web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实。启用/禁用为状态流转写操作，传 channelStatusOld + channelStatus 供后端做乐观校验。
