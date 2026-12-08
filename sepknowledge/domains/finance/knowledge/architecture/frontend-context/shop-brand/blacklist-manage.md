# shop 端 · 积分黑名单管理（blackListManage）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepIntegralSystemManage/blackListManage/`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：①截图 `docs/prototypes/real-shop/22-黑名单.png`（空态，表头完整）②Vue 组件源码 ③`src/api/index.js` 接口

---

## 页面定位

商家/运营管理**积分风控黑名单**的入口：把违规用户（按用户 pin）加入黑名单，限制其积分获取和兑换权限；支持单条移出、批量移出、Excel 批量导入 pin。属于积分体系的风控侧能力。

> 页面依附于当前积分体系：查询携带 scoreId（积分ID）+ scoreType（积分类型），故需先有积分体系才有意义。

---

## 信息架构

### 区块 1 — 查询条件 + 工具栏（同一行）

| 元素 | 控件 | 值来源 | 备注 |
|------|------|--------|------|
| 用户pin | 文本输入 | 用户输入 | 最多 50 字 |
| 搜索 | 按钮 | — | 重置到第 1 页查询 |
| pin上传 | 按钮（靠右）| — | 打开批量导入弹窗 |
| 批量移除 | 按钮（靠右）| — | 对勾选行批量移出黑名单 |

### 区块 2 — 黑名单表格（4 列 + 勾选列 + 操作列）

| 列 | 字段 | 取值语义 |
|----|------|---------|
| （勾选）| — | 多选框，配合"批量移除" |
| 用户pin | 用户pin | 被拉黑用户标识 |
| 加黑名单时间 | 加入时间 | 格式 `YYYY.MM.DD hh:mm:ss` |
| 兑换权限 | 兑换管控级别 | 1=冻结，其他=禁用 [from:前端映射 controlLevelExchange] |
| 获取权限 | 获取管控级别 | 1=无法获取，其他=空 [from:前端映射 controlLevelGet] |

操作列：移出黑名单（单条，二次确认"确定移出黑名单？"）。

> 截图 22 为空态（暂无数据），但表头「用户pin / 加黑名单时间 / 兑换权限 / 获取权限 / 操作」与源码完全一致 [已确认]。表格中"当前持有积分/已消耗积分/已过期积分"三列在源码中已注释屏蔽，页面不展示 [from:前端代码注释]。

### 区块 3 — 分页

页容 `[10,20,30,50]`，布局：总数 / 每页数 / 上一页 / 页码 / 下一页 / 跳页。空列表且非首页时自动回退一页。

### 弹窗 — pin 批量上传

| 元素 | 说明 |
|------|------|
| 批量上传 | 选文件（仅 xls/xlsx，不超过 100M）|
| 模板下载 | 固定模板 URL（黑名单.xlsx，storage.jd.local）[from:前端硬编码] |
| 确定 / 取消 | 提交上传（携带积分ID+积分类型）/ 关闭 |

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。以下路由为 `src/api/index.js` 核实的 shop BFF HTTP 路由 [from:前端代码 src/api/index.js]。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 查询黑名单列表 | 风控用户查询 | `POST riskUser/list` | shop BFF → web-soa 风控 provider（⚠️前端方法名叫 exchangeManageList 但实际路由是 `riskUser/list`）|
| 批量导入黑名单（Excel）| 黑名单批量新增 | `POST exchangeManage/batchAddBlacklist` | shop BFF → web-soa（表单上传，携带积分ID+积分类型）|
| 单条/批量移出黑名单 | 黑名单批量移除 | `POST exchangeManage/batchRemoveBlacklist?businessType={businessType}` | shop BFF → web-soa（body 为待移除条目数组）|

> ⚠️ 值得记录：查询走 `riskUser/list`、增删走 `exchangeManage/*`，两个业务域路由前缀不同——黑名单本质是"风控用户"的一种，读侧挂在风控、写侧挂在兑换管理。[from:前端代码 src/api/index.js]
> ⚠️[待补] web-soa 侧对应 JSF provider 方法名可用 codegraph 在 jd-sep 仓核实（非本切片必需）。
