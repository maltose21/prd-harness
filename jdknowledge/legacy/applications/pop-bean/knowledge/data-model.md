# pop-bean 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：core/pop-bean.md BR 中的枚举/状态机 + 已解答事项段。
> 保留全部枚举值与代码常量。

## 商家京豆账户（BeanAccount）

- 商家须先开通京豆账户（状态非关闭）方可创建计划。
- **可用余额 = 主账户充值 + 副账户回收回流**。
- 充值类型 BeanAccChargeType：RECHARGE(1 充值订单) / CONVERSION(2 兑换订单)。
- 账户流水：BeanAccountFlowRecord。

### 账户状态（BeanAccStatus）
| 状态 | 触发/含义 |
|------|----------|
| 正常 | 开户后 |
| CLOSE | 账户注销：closeAccount 置 BeanAccStatus.CLOSE；关闭后 validateBeanAccount 抛 BEAN_ACC_CLOSE_WARN 禁止一切发放 |

### 额度冻结机制
- 额度冻结 = 创建/追加计划时 setFreezeNum + costAccBeanNum 扣减可用额度。

### 主/副账户资金机制（BR-POP-011）
- 计划预算可来自主账户(充值)与副账户(回收回流)。
- 发放时按 recount 规则拆分（**优先副账户**），记 mainNum/subNum 明细。
- **回收回流的京豆不能用于支付服务费**。
- BeanManagerImpl:1300-1398；BeanPlanManagerImpl:251-253。

## 发放计划（BeanPlan）

### 计划类型（BeanPlanType，共 5 型，BR-POP-009）
| 值 | 类型 | 资金来源 |
|----|------|---------|
| 1 | COMMON（普通） | 主+副（总额） |
| 2 | FEE（含服务费） | 主+副（总额）；服务费必须用主账户 |
| 3 | DIRECT（直发） | **只能用主账户(充值)余额** |
| 8 | LOOP（回收） | — |
| 9 | TRANSFER（中转） | **只能用主账户(充值)余额** |

### 计划状态机（BeanPlanStatus，状态码非连续，BR-POP-002）
| 值 | 状态 |
|----|------|
| 0 | OPEN（创建即生效，无审核） |
| 1 | CLOSE |
| 2 | CANCEL |
| 6 | STOP |

状态流转（已解答事项 2026-06-23）：
```
创建即 OPEN(0)
OPEN → STOP(6)   stopPlan
OPEN → CLOSE(1)  closePlan
OPEN → CANCEL(2) cancelPlan
STOP → OPEN(0)   openPlan
```

> 走 OA 审批的是"商家接入备案申请 BeanAccessApplication"（有 processInstanceID），与发放计划无关——备案归 pop-bean-man（BR-POP-010）。

### 风控等级（pinRiskLevel，BR-POP-003）
- 当前仅接受新枚举 **BeanPlanRiskLevel 11~16**（11=none1 最严 → 16=risk2 最宽松，16 直接放行不校验）。
- 映射阈值 RiskValueTransformEnum：
  | 等级 | 阈值 |
  |------|------|
  | 11/12/13 | 0d（最严） |
  | 14 | 1d |
  | 15 | 5d |
  | 16 | 10d（最松，直接放行） |
- 发放时**仅当全局开关 `beanConsumerRisk` 开启**才调风控服务取用户风险分，`用户风险分 > 计划映射阈值则拒发`。
- 旧枚举 BeanPlanRisk 0/5/10 **已废弃**：新计划不可设（checkParam 强制 11-16），仅历史兼容 HIGH_RISK=10 仍被当宽松放行，0/5 主动报警拦截。
- 备案 riskType 限定商家可创建的计划等级上限。
- BeanGatewayServiceImpl:368-418。

### 营销豆/普通豆分流（BR-POP-013）
- 计划 `isOpenMarketingBean=true` 时设 marketingEffectiveDays 并 createPlanMarketingPool 建计划豆池（营销豆按到期日），否则发普通豆。
- BeanPlanWriteServiceImpl:140-149；BeanGatewayServiceImpl:326-351。

## 回收计划（BeanRecoverPlan，BR-POP-006）

- type=8 LOOP。回收=对用户账户同步强制扣豆，失败即抛 BEAN_RECOVER_ERROR；成功后 recoverPre 发 MQ 仅写回收明细。

## 服务费模型（ServiceFeeParam，BR-POP-007）

- 含服务费计划（FEE type=2）创建时按 `serviceMoneyBudget` 预算并冻结主账户额度。
- **服务费金额由调用方传入（ServiceFeeParam.beanNum，无系统自动费率）**，校验不超预算。
- 实际"收取" = 把对应京豆从商家账户 transferPopBeans 转移至其采销事业部京豆池（JD_{buBusinessId}）。
- 独立的对外 chargeServiceFee 接口已废弃。
- BeanManagerImpl:978-1035；BeanPlanManagerImpl:228,244。

## 计划预算缓存

- 发放仅扣减计划预算缓存(decrBudgetNumCache)，不足则回滚并报错(BEAN_PLAN_NOT_ENOUGH)；不校验账户余额（已在创建时冻结）。[BR-POP-005]
