# 三条逆向语义辨别闸（CN5，京豆财经域）

> **CN5 闸**：含“退/回滚/退豆/冲正”的需求，**写之前必须先辨别属于哪一条逆向语义**。三条都改变京豆余额，但语义、触发方、执行行为完全不同，混淆会写出语义错误的逆向逻辑（如把逆向退豆当回滚，丢失有效期重算）。
> 三条全在**京豆域内**执行（区别于卡中台“退款越界”——不要照搬越界结论）。
> 来源：迁移自原 domain 层 cross-module-rules.md（重要逆向边界 + XM-6，已并入本层 cross-app-rules.md）+ 原 core 层 consume.md（三条逆向语义表 + BR-CSM-003/009，已并入 applications/marketingbeans/knowledge/business-rules.md）。代码真相以 applications/marketingbeans 为准。

## 三条语义一览（单一辨别表）

| 语义 | 触发场景 | 行为本质 | 调用方 | 执行方 |
|------|---------|---------|--------|--------|
| **回滚 Rollback** | 结算卡单撤销消费 | **还原**：原路退回原营销豆子账户（非新发） | 结算中台 | 京豆 |
| **逆向退豆 reverseChargeback** | 退款退货 | **补偿新发**：按 dayData 逐笔新发一笔（不退原账户） | 聚宝盆（退款系统） | 京豆 |
| **过期 Expire** | 超有效期 | **单向失效**：分桶余额清零/扣除 | 定时任务 | 京豆 |

> [from:applications/marketingbeans/knowledge/business-rules.md §三条逆向语义（CN5，代码层区分）]

## 一、回滚 Rollback（还原，非无条件）

撤销消费，京豆原路退回原营销豆子账户（结算中台触发）。**关键：不是无条件还原**：
- 回滚时**仍未过期**（endTime≥now 且 state∈可用/已用）：恢复批次余额（currBalance+=绝对值）、state→可用、累加分桶余额，负账户时生成抵扣任务。
- 回滚时**已过期**（endTime<now）：**额外再插一条 EXPIRE 明细（负额对冲）**累计过期金额，**用户拿不回这部分豆**，且仅当原批次 state=已用且 balance=0 时才把批次状态置过期。
- 实现：循环对**每一笔**原扣豆批次先无条件插一条 ROLLBACK 明细（operate_type=3，正额），过期批次再叠 EXPIRE（operate_type=4，负额），两条净额为 0 的对冲流水，**不是“一笔过期明细”**。以新增流水实现（非原地反转）。

[from:applications/marketingbeans/knowledge/business-rules.md BR-CSM-003｜代码验证 SingleMarketingConsumeRollbackNewServiceImpl:243-282]

## 二、逆向退豆 reverseChargeback（补偿新发）

退款退货时重新发放京豆（不是退回原账户，是**新发一笔**）。聚宝盆从台账获取应退金额后调 reverseChargeback。
- **同步退豆（chargeBack）**：一次调用完成计算+发放。
- **异步退豆（reverseChargeback）**：分两阶段——计算（更新 task）+ 发放（按 dayData 逐笔新发）。dayData = TreeMap<到期日, 金额>，按到期日聚合的退回金额，发放阶段按此逐日期新发营销豆。
- **新旧版路由**：newTaskFlag="1" 走新版（fillEndTimeForDetail 补填 end_time），否则旧版逐笔反查主表。newTaskFlag 由 pin 灰度开关 isHitMarketingBeanSwitch 决定，**不是调用方传入**。

[from:applications/marketingbeans/knowledge/business-rules.md BR-CSM-009/010｜代码验证 ChargeBackServiceImpl:81-219、SingleChargeBackTaskAdapter:39]

### 关键产品决策：是否重算有效期（2026-01-01 改造）

- **旧规则**（已废）：重算有效期，新发一笔 **90 天**营销豆。
- **新规则**（现状）：按**原营销豆批次的原有效期不重算**（继承 oldBeanDetail.endTime，已过期则不退）。**动机=反刷单逃避过期**。
- **降级**：仅降级开关（chargeBackDowngradeSwitch）开 / 找不到原流水兜底时，发一笔 **180 天**营销豆（addDayLastSecond(now,180)）。
- 普通豆退款同样转营销豆并适用此口径。
- 主路径继承原有效期：SingleChargeBackTaskNewServiceImpl:454,478；退并转子路径同样继承：SingleRefundTaskNewServiceImpl:592,634。

[from:applications/marketingbeans/knowledge/business-rules.md §三条逆向语义改造说明 + BR-CSM-014｜PM口述 + 实证#10 + 代码验证]

### 退豆相关门槛与降级（写逆向退豆 PRD 必查）

- **前置门槛**：入口先校验①必须营销豆豆池（isMarketing!=1→拒绝）②扣除记录须含营销豆交易（marketingAmount==0→拒绝），按子单查父单 + 加分布式锁。[BR-CSM-018｜ChargeBackServiceImpl:88-123]
- **超发校验**：请求金额 > (总消费营销豆金额 − 已退金额) 时拒绝（返超发码，同步判定不发 MQ）。风控监控 MQ 是独立信号，仅异步路径首次执行发、正常/超发均发。[BR-CSM-012]
- **降级豆种**：达条数上限或低于阈值（isLimitThreshold/chargeBackBeanAmountThreshold）时改发普通豆。[BR-CSM-013]
- **降级有效期**：新版异步路径降级发 180 天营销豆；同步/旧版异步路径按条数/金额阈值发普通豆或营销豆（无固定 180 天）。[BR-CSM-011]
- **Refund 退并转**：transferAmount 转移产生新旧两条对冲流水，主路径继承原有效期，仅降级/找不到原流水兜底发 180 天。[BR-CSM-014]

## 三、过期 Expire（单向失效）

余额台账域超有效期单向失效。
- 过期由定时任务触发，默认取昨天，遍历所有分库并行处理。[from:BR-BAL-003]
- 普通豆：年度 FIFO 聚合过期；营销豆：分桶余额单向清零。
- 过期前置校验：分桶之和须等于可用批次余额之和；不等则兜底校验当年桶==当年区间过期金额，当年桶对平也放行。[from:BR-BAL-010]
- **延期宽限窗口（产品决策开关）**：过期可有延期宽限窗口（活动配置“是否支持延期”+人工延期，每笔仅一次，如过期后约 3 天）。[from:实证#10 跨年边界举例]

## 辨别后必落的产品决策（写 PRD 时强制）

含逆向场景的功能点，辨别结果必须写清属哪条。若涉**逆向退豆**，必须落子两个产品决策：
1. **是否重算有效期？** □重算新效期（聚宝盆重发） □按原发放效期不重算（退当笔，过期日不变，已过期不退）
2. **过期是否有延期宽限窗口？** □无 □有（活动配置“是否支持延期”+人工延期，每笔仅一次）

> ⚠️ 与卡中台不同：京豆三条逆向全在域内执行，**不要写“退款越界不展开”**。是否重算=产品决策开关，非固定语义。[实证 #10]

## 台账层差异影响（XM-6）

- **回滚**：扣减明细标记退回状态（chargeBackStatus：0未退/1部分退/2全部退，乐观锁更新），京豆退回原桶。
- **逆向退豆**：按 dayData（到期日聚合）逐日期新发营销豆，不退原账户。
- **过期**：分桶余额单向清零。
- ⚠️[需确认] 部分退回（chargeBackStatus=1）时台账明细如何记录？

[from:domains/finance/knowledge/cross-app-rules.md XM-6]
