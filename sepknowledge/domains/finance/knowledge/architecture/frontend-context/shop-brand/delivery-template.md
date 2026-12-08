# shop 端 · 发货模板（deliveryTemplate）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/deliveryTemplate/index.vue` + `src/components/add-template-dialog.vue`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：真实渲染截图（`docs/prototypes/real-shop/09-发货模板.png`）+ Vue 组件源码 + BFF 路由三方一致 → [已确认]

---

## 页面定位

商家在**订单管理**下维护"发货信息模板"的入口：一条模板 = 一套寄件人信息（寄件人姓名/电话 + 省市县镇发货地址 + 详细地址 + 商家配送编码）。自营实物兑换单发货时可直接选用已存模板，免去每单重填。属于"兑换履约"面向商家侧的发货配置。

关键约束（来自前端代码，[from:前端代码]）：
- **每商家最多 20 条模板**：已达 20 条时点新增会拦截提示"最多可创建20条发货信息模板，可删除不常用的模板"。
- **商家配送编码强依赖物流系统**：新增弹窗提示"请确保登录账号已在物流系统绑定该编码，否则无权限提交"——该编码（eclpCustomerCode）指向京东物流 ECLP 客户编码，模板本身存在积分商城侧，但编码有效性由物流系统裁决。⚠️[待补] ECLP 校验落点未在本切片确认。
- 列表按当前商家（businessType）拉取，固定取前 20 条，无独立分页控件。

---

## 信息架构

### 区块 1 — 工具栏

| 操作 | 形态 | 条件 |
|------|------|------|
| 新增发货信息模板 | 按钮 | 模板数 < 20 才可新增，否则弹提示拦截 |
| 返回 | 按钮 | 返回上一页 |

### 区块 2 — 模板表格（7 列 + 操作列）

| 列 | 字段 | 说明 |
|----|------|------|
| 发货模板名称 | templateName | 模板标识名，最多 15 字 |
| 商家配送编码 | eclpCustomerCode | 京东物流 ECLP 客户编码，最多 20 字（仅字母/数字/下划线）|
| 发货地址 | provinceName+cityName+countyName+townName | 省 + 市 + 县 + 镇拼接展示 |
| 详细地址 | addressDetail | 街道/楼盘号，最多 50 字 |
| 寄件人电话 | userPhone | 最多 20 字（仅数字）|
| 寄件人姓名 | userName | 最多 10 字 |
| 默认地址 | defaultTemplateType | 是 / 否（1=是，0=否）|

操作列（每行）：
| 操作 | 说明 |
|------|------|
| 修改 | 打开编辑弹窗，回填该模板 |
| 删除 | 二次确认"是否确认删除该发货信息模板？"后删除 |

> 无"暂无数据"外的空态特殊逻辑；截图为空商家渲染态（暂无数据）。

### 区块 3 — 新增/编辑模板弹窗

标题按场景切换：新增发货模版 / 编辑发货模版。字段（全部必填）：

| 字段 | 控件 | 值来源 | 校验 |
|------|------|--------|------|
| 模板名称 | 文本输入 | 用户输入 | 必填，≤15 字 |
| 商家配送编码 | 文本输入 | 用户输入 | 必填，≤20 字，自动过滤非字母数字下划线字符 |
| 寄件人姓名 | 文本输入 | 用户输入 | 必填，≤10 字 |
| 寄件人电话 | 文本输入 | 用户输入 | 必填，≤20 字，自动过滤非数字字符 |
| 寄件地址 | 省/市/县/镇四级级联下拉 | 地区接口按父级逐级返回 | 必填（至少选到市级）|
| 详细地址 | 文本输入 | 用户输入 | 必填，≤50 字，附提示"该地址为实际揽件地址，多个仓库请注意区分" |
| 默认地址 | 单选（是/否）| 用户选择 | 默认"否" |

> 地区级联：选省→拉市，选市→拉县，选县→拉镇；编辑态切换省份会清空下级。保存时前端把选中地区的名称一并回填后提交。

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。BFF 路由为事实（[from:前端代码 src/api/index.js]），web-soa 侧 provider 方法名 ⚠️[待补]（可用 codegraph 在 jd-sep 仓核实）。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 查询模板列表 | 发货模板查询 | `GET logistics/queryDeliveryTemplate` | shop BFF → web-soa 物流/发货模板 provider（存于 sep 侧）|
| 新增模板 | 发货模板创建 | `POST logistics/addDeliveryTemplate` | shop BFF → web-soa 物流 provider |
| 修改模板 | 发货模板维护 | `PUT logistics/updateDeliveryTemplate` | shop BFF → web-soa 物流 provider |
| 删除模板 | 发货模板删除 | `DELETE logistics/deleteDeliveryTemplate` | shop BFF → web-soa 物流 provider |
| 弹窗地区级联 | 行政区划查询 | `POST logistics/areaList` | shop BFF → web-soa 地区/物流基础数据 provider |

> ⚠️[待补] 商家配送编码（ECLP 客户编码）的有效性/绑定关系校验在物流系统 ECLP，本切片未拿到该校验链路源码。发货模板 CRUD 存储在积分商城（sep）侧，与"物流走 ERP、退款走京东支付平台不在积分商城域"（AGENTS.md/CLAUDE.md 系统定位）不冲突——此处只是引用 ECLP 编码，不代表履约链路在本域。
