# C端 · 收货地址管理（地址列表 / Address）页面信息架构

> 2026-07-15 建立 · 来源三角验证：
> ① 真实渲染截图 `docs/prototypes/real-client/07-地址管理.png`（证页面存在，截图为空态）
> ② 组件源码 `~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP/pages/Address/`（index.js + components/AddItem.js / HandleAdd.js / ConfirmDialog.js / ChangeDialog.js）（证字段/区块/交互）
> ③ functionId（证接口调用，见文末关联表）
> 用业务语言描述"用户看到什么、能点什么、跳哪"，不写 RN 组件名（延续核心原则 #2）。
> 归属：C端（用户侧）= jd-sep web-client（BFF），页面为 jdreact-JDReactSEP（React Native/JDReact）[arch:jd-sep]
> 成功契约：`res.success === true && res.errorCode === 1000`（部分接口另校验 `errorMsg === 'SUCCESS'`）

---

## 页面定位

用户在京东 APP 内管理**积分兑换实物商品的收货地址**的页面（标题"地址列表"）。两个进入语境，行为不同：
1. **普通管理**（无 exchangeId）：从"我的"入口进，纯管理增删改，点地址 → 跳结算页。
2. **改单换址**（带 exchangeId，从已生成兑换单进）：点地址 → 弹"仅修改一次"确认框，确认后调收货地址修改，回订单详情。[from:前端代码 _selectAddress / ChangeDialog]

用户体系分两类，走不同接口族（代码事实，非推断）：
- **京东系账号**（userType=1）：走 `SEP_ADDRESS_*` 接口族（sep 平台地址）。
- **非京东系账号**（userType=2，外部租户）：走 `SEP_OUT_ADDRESS_*` 接口族，查询带分页（pageSize=1000）。
> userType 从本地缓存 BUSINESS_INFO 读取。[from:前端代码 _getUserType / _initData]

---

## 移动端信息架构（375 宽，自上而下）

### 顶部 — 导航栏

标题"地址列表"（web 环境下调原生 setTitle）。

### 主体 — 地址列表 / 空态

**空态（截图 07 即此态）：** 居中定位图标 + 灰字"您还未创建收货地址哦~"，无地址卡片。

**有地址时，每张地址卡片：**

| 区域 | 字段 | 数据来源 | 说明 |
|------|------|---------|------|
| 选中标记 | 勾选图标 | selected | 当前选中项左侧显示勾 |
| 姓名 | 收货人姓名（Name）| 地址查询（解密后）| 单行截断 |
| 手机号 | 联系电话（Mobile）| 地址查询（解密后）| 敏感字段前端解密展示 |
| 默认标签 | "默认"红标 | addressDefault | 仅默认地址显示 |
| 编辑入口 | 编辑图标（行右）| — | 点击 → 跳编辑地址页 |
| 详细地址 | 省市区+详址（Where / 拼接 fullAddress）| 地址查询（解密后）| 整段展示 |

> 敏感字段（姓名/手机号/详址）由接口返回密文、前端解密后展示。[from:前端代码 decrypt + newNameArr]

**列表排序：** 选中项/默认地址置顶，其余顺次排列。[from:前端代码 _newResetAddressList]

**左滑操作（每张卡片向左滑出）：** 两个按钮
| 按钮 | 颜色 | 动作 |
|------|------|------|
| 设置默认 | 橙 | 把该地址设为默认 |
| 删除 | 红 | 弹删除确认框 → 确认后删除 |

### 主体交互 — 点击地址卡片

- **普通语境**：记录切换动作，跳结算页（带 addressId）。
- **改单换址语境**（带 exchangeId）：弹确认框 → 见下。

### 底部 — 固定操作区

红色圆角大按钮"**新增地址**"（截图 07 底部即此按钮）。
- 点击前判上限：地址数 ≥ 20 时 Toast"抱歉，当前地址已达上限~"，不跳转。
- 未达上限 → 跳新增地址页。[from:前端代码 _addNew，上限=20]

### 弹窗

| 弹窗 | 触发 | 内容 | 确认动作 |
|------|------|------|---------|
| 删除确认框 | 左滑"删除" | 确认删除该地址 | 调删除接口，成功 Toast"删除地址成功"并刷新列表 |
| 改单换址确认框 | 改单语境点地址 | "订单仅支持修改一次，请确认收货地址是否正确"+ 小字"当修改地址和发货操作同时发生时，可能会无法改变物流收货地" + 收货人/联系方式/所在地 | 调收货地址修改，成功 Toast"修改成功"，1 秒后回订单详情页；失败提示"已修改过一次收货地址，无法再次更改" |

> 改单换址是 C 端唯一涉及"改单（AMEND）"的地址动作，业务上强约束"只改一次"。[from:前端代码 ChangeDialog 文案 + catch 兜底]

---

## 后端能力关联表（用户操作 × 后端能力 × functionId × 落点）

> C端接口经 web-client BFF 网关（京兑版 `api.m.jd.com/api`、兑鸥版 `api-sep.duiou.com.cn/api`），按 body 内 functionId 区分。落点均为 jd-sep web-soa 侧对应 provider。[from:前端代码 service/index.js]

| 用户操作 / 场景 | 后端能力 | functionId | 前端方法 | 用户体系 | 落点 |
|----------------|---------|-----------|---------|---------|------|
| 进页面拉地址列表 | 地址列表查询 | `SEP_ADDRESS_QUERY_LIST` | getAddressQueryList | 京东系(1) | web-client BFF → web-soa |
| 进页面拉地址列表 | 地址列表查询（外部）| `SEP_OUT_ADDRESS_QUERY_LIST` | getAddressLists | 非京东系(2) | web-client BFF → web-soa |
| 删除地址 | 地址删除 | `SEP_ADDRESS_DELETE` | addressDel | 京东系(1) | web-client BFF → web-soa |
| 删除地址 | 地址删除（外部）| `SEP_OUT_ADDRESS_DELETE` | deleteAddress | 非京东系(2) | web-client BFF → web-soa |
| 设置默认 / 更新地址 | 地址更新 | `SEP_ADDRESS_UPDATE` | addressUpdate | 京东系(1) | web-client BFF → web-soa |
| 设置默认 / 更新地址 | 地址更新（外部）| `SEP_OUT_ADDRESS_UPDATE` | updateAddress | 非京东系(2) | web-client BFF → web-soa |
| 改单换址确认（带 exchangeId）| 兑换单收货地址修改 | `SEP_UPDATE_RECEIVE_ADDRESS` | receiveAddress | 通用 | web-client BFF → web-soa；改单仅允许一次 |
| 新增地址（跳新增页后提交）| 地址新增 | `SEP_ADDRESS_ADD` / `SEP_OUT_ADDRESS_ADD` | addressAdd / addAddress | 按体系 | web-client BFF → web-soa（提交在新增地址页，本页仅跳转）|

> 关联能力（不在本页直接调，来自地址新增/编辑页）：级联省市区 `SEP_AREA_QUERY_LIST`（getAreaQueryList）、家政地址校验 `SEP_VALIDATE_AREA_HOUSEKEEPING`。
⚠️[待补] 各 functionId 在 web-soa 侧对应 JSF provider 方法名，可用 codegraph 在 jd-sep 仓核实。
⚠️[待补] `SEP_ADDRESS_QUERY_DETAIL`（地址详情）在代码中注释停用，本页未使用。
