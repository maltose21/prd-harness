# shop 端 · 商家管理 / 查看租户信息（merchantManage）页面信息架构

> 2026-07-16 建立 · 来源：`~/jd-repos/fed.shop-brand/src/views/sepAccount/merchantManage/index.vue`
> 用业务语言描述"用户看到什么、能操作什么"，不写 Vue/组件类名（延续核心原则 #2）。
> 归属：shop 端 = jd-sep web-shop（login4shop BFF，293 路由 / 157 consumer→soa）[arch:jd-sep]
> 三角验证：真实渲染截图（`docs/prototypes/real-shop/12-商家管理.png`）+ Vue 组件源码 + BFF 路由三方一致 → [已确认]

---

## 页面定位

商家在**商家管理**下查看本租户（商户）信息并做商城级配置的入口。页面标题为"查看租户信息"（目录名 merchantManage，实为单商户自身信息 + 配置页，非商户列表）。承载 4 类能力：
1. **商户基本信息**展示（含商户名称可改）；
2. **商户主账号**展示 + 更换主账号；
3. **商城通用配置**——"兑换成功-兑换更多"跳转链接；
4. **兑换流水配置**——兑换/失败回滚/取消退回三类积分流水文案。

关键约束（来自前端代码，[from:前端代码]）：
- 进页按当前商家（businessType）拉取租户全量信息（含各项配置），一次接口返回。
- 更换主账号：仅当前登录用户本身是主账号时可点（否则置灰）。
- "兑换更多"链接有强校验：启用时链接不能为空、不能填系统默认链接、不支持填自定义兑换商品列表页。

---

## 信息架构

### 区块 1 — 商家基本信息（卡片）

| 字段 | 值来源 | 说明 |
|------|--------|------|
| 商户编码 | businessType | |
| 商户名称 | name | 右侧"编辑"可改，弹窗修改 |
| 经营结构 | businessStructure | 单店（=1）/ 多店 |
| 上级商户名称 | upperBusinessType/upperOutBusinessName | 顶级（=-1）/ 上级名称 |
| 统一社会信用代码 | usci | |
| 营业执照注册号 | businessLicenseNum | |
| 税务登记证号 | taxRegistrationNum | |
| 商城版本 | mallType | 门店版（=2）/ 商城版 |

### 区块 2 — 商户主账号（卡片）

| 字段 | 值来源 | 说明 |
|------|--------|------|
| UserID | userPin | |
| 账号 | account | |
| 注册方式 | registerTypeDesc | |
| 密码 | — | 恒显 `**********`（不回显真实密码）|

操作：**更换主账号**（仅当前用户是主账号时可点）→ 打开弹窗。

### 区块 3 — 收银台功能（卡片，条件展示）

> 仅当商户开通混合支付（mixedPay）或为 ERP 订单商户时出现；截图为未命中该条件的商家，故不显示。⚠️[待补] mixedPay/ERP 订单商户判定的业务口径未在本切片确认。

| 字段 | 控件 | 说明 |
|------|------|------|
| 收银台商户号 | 文本输入 | 编辑态可改 |
| DesKey | 文本输入 | 编辑态可改 |
| RsaKey | 文本输入 | 编辑态可改 |

操作：新增/编辑（切换编辑态）、确认、取消、启用/停用；附"企业认证开通"跳转（未开通支付功能时前往企业认证）。

### 区块 4 — 商城通用配置 · 跳转配置

| 字段 | 控件 | 值来源 | 校验/说明 |
|------|------|--------|-----------|
| 兑换成功-兑换更多 | 链接输入 + 启用开关 | 商户配置 exchangeMoreUrl / exchangeMoreUrlStatus | 编辑态可改；旁附启用中/停用中状态标签 |

规则（页面红字说明，[from:前端代码]）：
1. 没配链接时默认用商品兑换列表页，无需启用；
2. 有配链接但未启用时，仍用默认商品兑换列表页链接；
3. 默认链接形如 `https://m-sep.jd.com/GoodsList?businessGroup={业务分组}&shopId={外部商户ID}`；
4. 保存校验：启用的链接不能为空；不能填系统默认链接（提示无需启用）；不支持填自定义兑换商品列表页（须用默认链接）。

### 区块 5 — 兑换流水配置

顶部状态：启用中 / 未启用；操作：编辑 → 保存（二次确认"保存后立即生效"）/ 退出。

| 字段 | 控件 | 值来源 | 校验 |
|------|------|--------|------|
| 是否启用 | 开关 | 商户配置 exchangeFlowStatus | 编辑态可见 |
| 兑换扣减 | 文本输入 | exchangeSubtractFlow | 必填，不可含空格/换行 |
| 兑换失败回滚 | 文本输入 | exchangeFailRollbackFlow | 必填，不可含空格/换行 |
| 用户取消退回 | 文本输入 | userCancelRollbackFlow | 必填，不可含空格/换行 |

规则（页面红字说明，[from:前端代码]）：支持中英文数字标点与变量，商品名称变量为 `{skuName}`，可"固定内容+变量"拼接；三项均不可为空；积分流水最长 50 位、超出不显示（不做长度校验）；不可输入空格和换行；保存后实时生效，之后行为使用新流水。

> 业务含义：这三段文案是"积分/京豆流水"里向用户展示的备注文案（兑换扣减时、兑换失败回滚时、用户取消退回时各一段），对应 CN 逆向语义中的退回场景文案，非金额规则本身。

### 弹窗

- **更换主账号**：账号类型（手机号/邮箱=置灰不可选，ERP、PassPort=可选）+ 主账号选择（按类型远程模糊搜索候选账号）→ 确认切换。切换成功后刷新租户信息并重定向。
- **修改商户名称**：输入新商户名称 → 确认。

---

## 后端能力关联（全链路）

> 页面经 login4shop BFF → web-soa。BFF 路由为事实（[from:前端代码 src/api/index.js]），web-soa 侧 provider 方法名 ⚠️[待补]（可用 codegraph 在 jd-sep 仓核实）。

| 页面操作 | 后端能力 | shop BFF 路由 | 落点 |
|---------|---------|--------------|------|
| 进页拉取租户信息 | 租户/商户信息查询（含各项配置）| `GET /business/info/{businessType}` | shop BFF → web-soa 商家/租户 provider |
| 修改商户名称 | 商户信息维护 | `POST /business/updateBusinessName` | shop BFF → web-soa 商家 provider |
| 保存兑换更多链接 + 兑换流水配置 | 商户配置维护 | `POST /business/updateBusinessConfig` | shop BFF → web-soa 商家 provider（两组配置共用此接口提交）|
| 更换主账号-候选搜索 | 账号模糊查询 | `POST /account/searchAccountInfo` | shop BFF → web-soa 账号 provider |
| 更换主账号-确认切换 | 主账号变更 | `POST /business/changeMainAccount` | shop BFF → web-soa 商家 provider |
| 更换后刷新当前用户权限 | 账号权限查询 | `POST /account/findUserInfoByBusinessTypeUserPin` | shop BFF → web-soa 账号 provider |
| 收银台功能保存/启停 | 支付配置维护 | `POST businessPay/edit` | shop BFF → web-soa 支付配置 provider |

> ⚠️[待补] 收银台功能（收银台商户号/DesKey/RsaKey）涉及支付通道配置，其与京东支付平台的绑定链路未在本切片确认；本页只做该配置的读写，实际支付/退款仍走京东支付平台（AGENTS.md/CLAUDE.md 系统定位，XM-9 退款不经积分商城边界）。
