# pop-bean 历史风险与已知问题（common-risks）

> 单应用历史风险层。来源：core/pop-bean.md 历史坑/已解答事项段 + global.md 读写分离决策 + code-context/pop-bean.md。

## 关键历史决策

- **读写分离（pop-bean）**：API 层将读(Retrieve)和写(Write)接口完全分离。[AI提取，⚠️ 需PM补充决策原因][core/global.md]

## 已知风险点（来自业务规则）

- **发放默认不校验商家操作权限**：发放路径(JSF) 默认 ignoreAuth=1，不校验调用 pin 的商家操作权限；仅校验客户端 ip/pin、来源账户类型授权(备案)、账户状态、计划可发、防重、次数限制、单笔上限。[BR-POP-005]
- **发放不校验账户余额**：发放仅扣减计划预算缓存(decrBudgetNumCache)，不足回滚报错(BEAN_PLAN_NOT_ENOUGH)，账户余额在计划创建时已冻结。[BR-POP-005]
- **回收与发放不对称**：回收是同步强制扣豆（失败即抛 BEAN_RECOVER_ERROR），发放是异步入账（MQ 失败重试 3 次+回滚预算）。[BR-POP-006/008]
- **旧风控枚举历史兼容隐患**：旧枚举 BeanPlanRisk 0/5/10 已废弃，但历史兼容 HIGH_RISK=10 仍被当宽松放行（0/5 主动报警拦截）。新计划强制 11-16。[BR-POP-003]
- **回收回流京豆不可付服务费**：副账户（回收回流）京豆不能用于支付服务费；服务费/直发/中转必须用主账户。资金来源约束易混。[BR-POP-007/009/011]
- **服务费无系统费率**：服务费金额由调用方传入（ServiceFeeParam.beanNum），无系统自动费率，仅受 serviceMoneyBudget 上限约束。对外 chargeServiceFee 接口已废弃。[BR-POP-007]

## 已解答事项（2026-06-23 代码审计）

- **风控等级划分标准**：BeanPlanRiskLevel 11-16，经 RiskValueTransformEnum 映射阈值 11/12/13→0d(最严)、14→1d、15→5d、16→10d(最松,直接放行)；判定 `用户风险分 > 阈值则拒发`。备案 riskType 限定可创建上限。
- **服务费计算规则**：无系统自动费率，费额由调用方传入(ServiceFeeParam.beanNum)、受 serviceMoneyBudget 上限约束；FEE 计划创建时冻结主账户额度；收取=转移京豆至采销事业部豆池。对外 chargeServiceFee 接口已废弃。
- **计划状态流转**：创建即 OPEN(0)；OPEN→STOP(6)(stopPlan)、OPEN→CLOSE(1)(closePlan)、OPEN→CANCEL(2)(cancelPlan)、STOP→OPEN(openPlan)。
- **账户冻结/注销触发条件**：额度冻结=创建/追加计划时 setFreezeNum+costAccBeanNum 扣减可用额度；账户注销=closeAccount 置 BeanAccStatus.CLOSE，关闭后 validateBeanAccount 抛 BEAN_ACC_CLOSE_WARN 禁止一切发放。
- **充值类型 BeanAccChargeType**：RECHARGE(1 充值订单)/CONVERSION(2 兑换订单)。

## 历史坑与已排除方案

- [待PM补充]
