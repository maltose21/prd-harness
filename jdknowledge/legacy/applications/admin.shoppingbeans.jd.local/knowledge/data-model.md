# admin.shoppingbeans.jd.local 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/19-admin_shoppingbeans_jd_local.md（§5/§8）+ 源码枚举 file:line 验证。
> 本仓维护**自身台账与任务表**（发豆/扣豆明细、手动领取台账、比率配置）；京豆账户余额/有效期不在本仓（归京豆运营平台 JPos）。

## 核心表/字段

### 任务表（计算→派发的中间态）

| 表 | 维度 | 核心字段 |
|----|------|---------|
| 订单 MQ 任务 OrderMqTask | 订单 | pin、businessId(订单号)、context(OrderInfo JSON)、type、status、retryTimes、created/modified |
| 退款 MQ 任务 RefundMqTask | 退货 | pin、businessId(订单号)、backId(退货 id)、context(RefundInfo)、status |
| 待发放任务 OrderJpeasTask | 订单+SKU+豆类型 | pin、businessId、skuId、jbeansType、jpeasNum/extNum/totalNum、skuNum、orgId、productType、status |
| 扣豆任务 RefundJpeasTask | 退货+SKU | backId、pin、skuId、skuNum、businessId、jbeansType、jpeasNum、一/二/三级类目、status |

### 台账（成本核算 SoT，HBase + ACF 双写双读）

> ACF 优先读，HBase 兜底。[BR-SHOP-033]

| 表 | 维度 | 核心字段 |
|----|------|---------|
| 发豆台账 SendAccountDetailHbase / AcfOrderSkuAccount | pin+订单+SKU+豆类型 | base_num（基础豆）/addi_num（额外豆）/ext_num（平台承担）/skuNum/remark |
| 扣豆台账 DeductAccountDetailHbase | pin+订单+SKU | 逆向扣豆明细 |
| 防重表 SendAvoidRepeatHbase / OrderFinishMqRepeat | 订单 | 订单号、context、type=SHOPPING |

### 手动领取台账

| 表 | 维度 | 核心字段 |
|----|------|---------|
| ManualCollectOrderDetail | pin+订单 | orderJpeasNum、days（领取有效期天数）、collectStatus、collectDeadline |
| ManualCollectOrderSkuDetail | pin+订单+SKU | jpeasType、originSkuNum/originSkuJpeasNum、refundSkuNum/refundSkuJpeasNum、ext |
| 过期账 OrderManualCollectExpireAccountHbase | pin+订单 | 已过期领取的过期记录 |

### 配置/日志

| 表 | 维度 | 核心字段 |
|----|------|---------|
| 自营比率 SelfRatio / POP 比率 PopRatio | 一/二级类目 | ratio（比率）、amount（门槛金额）、auditStatus（审批状态）、status（生效状态） |
| 过滤原因日志 CalcFilterReasonLog | 订单/SKU/pin | reasonNo、reasonDesc、uuid（记录未发豆原因） |

## 状态机/枚举

### MQ 任务状态 EMqStatus（计算/派发/退款任务通用）

> `EMqStatus.java:24-40`（已对源码验证）

| 值 | 名称 | 终态 |
|----|------|------|
| -1 | 不处理 NOT_PROCESSED | ✅ 终态（超重试上限/超时无效） |
| 0 | 未处理 UNDO | |
| 1 | 已处理 PROCESSED | |
| 2 | 处理中 PROCESSING | |
| 99 | 聚宝盆已处理 CORNUCOPIA_REPETITION | ✅ 终态（重复扣订单屏蔽，购物不再走逆向） |

流转：`UNDO →(预占)→ PROCESSING →` 成功删除 / 失败还原 UNDO / 超限 -1；重复扣 → 99。

### 手动领取状态 EManualCollectStatus

> `EManualCollectStatus.java:10-27`（已对源码验证）

| 值 | 名称 | 终态 |
|----|------|------|
| 0 | 待领取 WAIT_COLLECT | |
| 1 | 领取中 COLLECTING | |
| 2 | 已领取 COLLECTED | ✅ 终态 |
| 3 | 已过期 EXPIRED | ✅ 终态 |
| -1 | 无效 INVALID | ✅ 终态 |

流转：`WAIT_COLLECT → COLLECTING → COLLECTED / EXPIRED / INVALID`。
退款逆向时：待领取可扣减；已过期写 HBase 过期账；**已领取抛异常（不可逆）**。[BR-SHOP-031]

### 比率审批状态 ESelfRatioAuditStatus

> `ESelfRatioAuditStatus.java:24-32`（已对源码验证）

| 值 | 名称 | 说明 |
|----|------|------|
| 0 | 审批中 PROCESSING | 新增比率初始态 |
| 1 | 已审批 APPROVED | 生效 |
| -1 | 驳回 REJECT | |

流转：`审批中 → 已审批(生效) / 驳回`。[BR-SHOP-039]

### 比率生效状态 ESelfRatioStatus

> `ESelfRatioStatus.java:24-28`：未进行(0) / 进行中(1)

### 多倍返活动状态 RebateActivityStatusEnum

> `RebateActivityStatusEnum.java:16-36`：草稿 / 未开始 / 进行中 / 已结束 / 终止

### 返豆类型 EJbeansType（大盘相关）

> `EJbeansType.java:24-67`

| 值 | 含义 | | 值 | 含义 |
|----|------|---|----|------|
| 0 | 普通送豆（含 PLUS） | | 5 | 补发 |
| 1 | 校园 | | 6 | 大盘额外 |
| 2 | 合并 | | 8 | 青绿 |
| 3 | 大盘基础 | | 9 | 普改增扣豆 |
| 4 | PLUS | | 18 | 京豆多倍返 |

### 送豆类型 ESendBeanType（多积分类型）

> `ESendBeanType.java`：青绿系列(11 拍拍 / 12 3C换新 / 13 青绿商标 / 19 青绿美妆) / 茅台(10) / 酒水(14) / 减碳值(15) / PLUS积分(16) / 黔货出山(17)

### 积分类型 EPointsType

> `EPointsType.java:8-22`：京豆(0) / 青绿(1，新10) / 茅台(20042) / 酒水(20045) / 减碳值(20065) / PLUS(20066) / 黔货出山(20069)

### 其他

- 商品类型 EProductType（`EProductType.java:24-28`）：自营(1) / POP(2)
- 领取类型 EManualCollectType（`EManualCollectType.java:10-14`）：自动领取(0) / 手动领取(1)

## 存储说明

- HBase：发豆/扣豆台账、防重表、合并日志、过期账
- ACF 库：台账/防重双写（与 HBase 互为兜底）
- JIMDB / Redis：分布式锁（PIN 锁/抽数锁）、缓存（黑名单/比率/活动）、防重
- JSS：多倍返活动 SKU 文件

## 关联知识

- 业务规则（权威）→ business-rules.md
- 接口契约 → api.md
- 事件契约 → events.md
