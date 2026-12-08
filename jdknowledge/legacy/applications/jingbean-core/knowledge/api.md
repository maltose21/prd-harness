# jingbean-core 接口契约（api）

> 单应用真实接口事实层。来源：源码 jingbean-core-api（Facade/SPI 接口）+ application 层实现类 + domain 层调用链。
> 技术标识符仅供内部验证，PRD 输出用业务语言。

## 核心 Service 入口（jingbean-core 侧）

| 入口 | 类型 | 职责 | 关联规则 |
|------|------|------|---------|
| `AssetTradePayService.preparePay` | 统一支付 SPI | 京豆扣豆 try（TCC prepare） | BR-PAY-001~004, BR-TCC-001 |
| `AssetTradePayService.prepareReverse` | 统一支付 SPI | 京豆回滚 try（交易撤销） | BR-RVS-001~003 |
| `AssetTradePayService.prepareRefund` | 统一支付 SPI | 京豆退款 try（售后/换货） | BR-RFD-001~005 |
| `AssetTradePayService.commit` | 统一支付 SPI | TCC 二阶段提交 | BR-TCC-002, BR-TCC-003 |
| `AssetTradePayService.rollback` | 统一支付 SPI | TCC 二阶段回滚 | BR-TCC-002, BR-TCC-004 |
| `JingBeanDeductionFacade.deductionRuleCalcAndSplit` | JSF 门面 | 抵扣规则计算 + SKU 拆分 | BR-DCAL-001~003 |
| `JingBeanTransFacade.transToJingbean` | JSF 门面 | 积分兑换京豆 | BR-EXC-001~003 |
| `JingBeanTransFacade.queryFailTansLog` | JSF 门面 | 查兑换失败记录（运维补偿） | BR-EXC-003 |
| `JingBeanWorkFacade.refundTaskHandle` | JSF 门面 | 营销豆退款逆向任务处理 | BR-RFD-003~005 |
| `JingBeanGatewayFacade` | color 网关门面（接口定义） | 余额/流水/过期/送豆订单/待评价查询入口 | 查询类（实现在调用方层，本仓未含 impl） |

> SPI 入口（AssetTradePayServiceImpl）是统一支付专用扣豆接口，固定给结算页定制：**强制要求不传豆池参数**，豆池参数由本仓从 `ConsumeBeanBusinessIdConfig` 内置注入。[AssetTradePayServiceImpl:460-467]

## TCC 扣豆主流程调用链（preparePay）

```
统一支付 SPI preparePay(AssetTradePayParam, BusinessContext)
  → 入参转换 convertParam：校验资产类型=京豆(JPOINT)、金额×100 转分、内置豆池参数、拼 SN=pin_bizOrderId
  → ConsumeBeansService.doPrepare（AbstractTransactionService 模板）
      → 校验 txId/actionId 非空
      → 空回滚悬挂标记校验（EMPTY_ROLLBACK_FLAG 缓存存在则拒绝，防 TCC 悬挂）
      → checkParam：签名/站点/黑名单/活动规则(存在+进行中+有效期)校验
      → doPrepareBusiness：
          ① 幂等校验 checkUnique（缓存 CONSUME_PREFIX+pin+transcode，命中返回 REPEAT + 原扣豆数）
          ② 查用户余额（乐观走缓存/悲观查库，受 pessimisticUserBalance + isBalanceFromCache 控制）
          ③ 合并同事务在途发豆（jingbean_prepare 同 txId 的 INCOME 记录 waitBalance）
          ④ 总可用豆<请求扣豆 → 余额不足拒绝
          ⑤ 计算应扣营销豆/普通豆（先过期先扣 or 先营销后普通，见 BR-PAY-002）
          ⑥ 事务内：插交易防重码 → 扣账户余额(乐观锁,负值回滚) → 插 jingbean_prepare(prepare态,记借贷) → 扣同事务在途发豆 → 插不可见用豆流水
          ⑦ 写扣豆金额缓存 + 删用户余额缓存
  → 返回：success + 扩展字段{marketAmount, generalAmount}（本次营销豆/普通豆扣减组成）
```

**扣豆核心入参（业务语言）**：用户标识 + 资产类型(限京豆) + 本次抵扣京豆数 + 主站订单号 + 统一支付事务上下文（事务号/动作号）。
**扣豆核心出参**：成功/失败 + 结果码 + 本次扣减的「营销豆数」与「普通豆数」明细。

## TCC 回滚主流程调用链（prepareReverse）

```
统一支付 SPI prepareReverse(AssetTradeReverseParam, BusinessContext)
  → convertParam：内置豆池参数 + 签名，SN=requestId，businessBill1=订单号
  → RollbackBeanService.doPrepare
      → 按 pin+订单号查原交易明细（过滤本豆池），按交易号排序
      → 幂等校验（ROLLBACK_PREFIX+pin+orderId 缓存）
      → 计算待回滚普通豆/营销豆数（汇总原明细 amount/marketingAmount）
      → 事务内：按序插回滚防重码(原码+_BACK)→（若营销豆发放）查营销豆批次+校验→插 jingbean_prepare(ROLLBACK态,负向 require/wait)
      → 写回滚金额缓存
  → commit 阶段 doSingleRollback 按明细类型分派（见 data-model 状态机）：
      marketingAmount>0：营销豆发放回滚（批次置作废 state=4、balance=0、扣账户营销豆、插 ROLLBACK 明细）
      marketingAmount<0：营销豆消费回滚（加回普通豆部分 + 插营销豆消费回滚异步任务）
      marketingAmount=0：普通豆发/扣回滚（发放回滚=减、扣除回滚=加）
```

**回滚核心入参**：用户标识 + 原订单号 + 统一支付请求号 + 事务上下文。
**回滚核心出参**：成功/失败 + 回滚的「普通豆数」「营销豆数」。

## TCC 退款主流程调用链（prepareRefund）

```
统一支付 SPI prepareRefund(AssetTradeRefundParam, BusinessContext)
  → checkRefundParam：校验 pin/buId(限京东)/子单号(数字)/请求号/资产=京豆/子资产=普通豆或营销豆；
      原退金额>0；转移金额≥0 且≤原退金额；转移场景需关联单号
  → convertRefundParam：原退数=退款数+转移数，按子资产类型(普通/营销)合并，生成交易码/签名
  → RefundBeanService.doPrepare → RefundServiceImpl.prepareRefund
      → 经 OrderRelationService 由子单号查父单号（查不到拒绝）
      → 按 pin+父单查原扣豆流水：无原流水 → 转移场景拒绝 / 全退场景直接发豆放行
      → 校验退款数≤原扣数、营销豆退款数≤原扣营销豆数（超额拒绝 REFUND_EXCEED）
      → 营销豆退款校验批次明细总额一致 + 豆池 isMarketing=1
      → doPrepareBusiness：父单分布式锁(10s)→查已退记录(子单+请求号+refundType 防重)→超发校验→
         事务内插 charge_back_detail + jingbean_prepare(REFUND态)
  → commit 阶段 doRefund：
      普通豆退款>0 → 经 incomeService.income 直接发普通豆
      营销豆退款>0 → 写 refund_task 逆向任务（异步 refundTaskHandle 处理）
      有转移 → 插旧单退回流水 + 新单合并扣减流水
```

**退款核心入参**：用户标识 + 子单号 + 请求号 + 关联单号(转移场景) + 退款资产明细列表[子资产类型(普通/营销豆) + 原退金额 + 转移金额]。
**退款核心出参**：成功/失败 + 结果码（实际退/转/过期金额经退款结果 MQ 异步返回，见 events.md）。

## 抵扣规则计算 + SKU 拆分调用链（deductionRuleCalcAndSplit）

```
JingBeanDeductionFacade.deductionRuleCalcAndSplit(BeanDeductionCalcAndSplitReq)
  → checkParam：siteId/pin/订单金额/京享值/用户属性(定长)/SKU 列表/调用方 domain 非空；拆分京豆数>0
  → 无感换货场景额外校验旧单信息（原豆=原普通豆+原营销豆，均≥0）
  → BeanDeductionRuleService.deductionRuleCalcAndSplit
      ① 经 jifen-soa(JingBeanJsfFacade.balanceBeans) 查用户京豆余额（负账号允许，不卡控）
      ② BeanDeductionRuleBaseService 计算：
         查规则表达式(BeanDeductionRuleQueryApi) → 按用户标/京享值匹配规则 →
         算 exchangeRate/deductionType(0最高比例/1最低实付)/upperLimit/lowerLimit/usableOrderAmount →
         deductionMode：仅当站点 tradeMasterDeductionMode 与京豆 deductionMode 均=2 才按 SKU 维度，否则整单
      ③ 经 OCS(OcsCalculationService) 按 SKU 拆分京豆金额（普通豆/营销豆分项）
  → 返回：可抵扣京豆数 + 抵扣金额 + 汇率 + 上下限 + SKU 拆分明细 + 用豆组成(普通/营销)
```

**抵扣核心入参**：用户标识 + 京享值 + 站点 + 渠道 + 订单金额 + 用户属性标 + SKU 商品列表 + 拆分京豆数 + 调用方。
**抵扣核心出参**：可抵扣京豆数、抵扣订单金额、汇率、抵扣上下限、按 SKU 维度的京豆金额拆分（含普通豆/营销豆分项）、用户京豆余额。

## 积分兑换调用链（transToJingbean）

```
JingBeanTransFacade.transToJingbean(TransToJingbeanParam)
  → checkParam：transactionCode/源积分类型/pin/源积分数(非0)/汇率/目标京豆数/调用方非空；
     汇率必须==DUCC 配置汇率；目标京豆数==ceil(源积分/汇率)（防篡改）
  → checkAmount（防刷）：经 jifen-soa 查源积分余额；
     余额=0 禁止转负积分；余额<0 必须一次性全额转；余额>0 禁止进位转移/禁止转负
  → 幂等：查 points_trans_log（同 transactionCode+源类型+pin），命中成功直接返回，失败/等待则重试
  → 按目标京豆数分支：
     =0（-1 源积分换 0 京豆）：仅补发源积分（incomeBeans）
     <0（负账户）：强扣京豆(enforceConsumeBeans) → 发源积分(incomeBeans)
     >0（存量转）：扣源积分(consumeBeans) → 发京豆(incomeBeans)
  → 更新 points_trans_log 状态=成功
```

**兑换核心入参**：交易号 + 用户标识 + 源积分类型 + 源积分数 + 汇率 + 目标京豆数 + 源/目标豆池业务参数 + 调用方。
**兑换核心出参**：成功/失败 + 结果码 + 失败原因。

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 统一支付 finance-unified-payment | AssetTradePayService.preparePay/prepareReverse/prepareRefund/commit/rollback | 结算扣豆/撤销回滚/售后退款 + TCC 两阶段 | AssetTradePayServiceImpl |
| 结算页/交易中台 | JingBeanDeductionFacade.deductionRuleCalcAndSplit | 下单前算可抵扣京豆 + SKU 拆分 | JingBeanDeductionFacadeImpl |
| 外部合作方（七鲜等） | JingBeanTransFacade.transToJingbean | 自有积分兑换京豆 | JingBeanTransFacadeImpl |
| 退款任务调度（MQ/job） | JingBeanWorkFacade.refundTaskHandle | 营销豆退款逆向分批处理 | RefundTaskServiceImpl |

发起（作为调用方）：
| 调用方(jingbean-core) | 被调方 | 方式 | 场景 | 来源 |
|-----------------|-------|------|------|------|
| JingbeanBaseServiceImpl | jifen-soa JingBeanJsfFacade.balanceBeans | JSF | 抵扣计算/兑换查余额 | JingbeanBaseServiceImpl:46-76 |
| JingBeanTransFacadeImpl | jifen-soa JingBeanJsfFacade.incomeBeans/consumeBeans/enforceConsumeBeans | JSF | 兑换发豆/扣豆/强扣 | JingBeanTransFacadeImpl:362-524 |
| RefundServiceImpl | 交易中台 OrderRelationService.getRelatedOrderTreeById | JSF | 退款子单号查父单号 | OrderRelationRpcServiceImpl:31-42 |
| BeanDeductionRuleService | OCS OcsCalculationService | JSF | 抵扣结果按 SKU 拆分 | BeanDeductionRuleService:48,76 |
| RuleQueryApiImpl | 外部规则服务 BeanDeductionRuleQueryApi.queryRule | JSF | 查抵扣规则表达式 | RuleQueryApiImpl:40-66 |
| ConsumeBeansService | JPOS JposExpireRpcService.queryCommonPointsExpire | JSF | 扣豆时查年底过期普通豆量 | ConsumeBeansService:342 |

> 注：扣豆/回滚/退豆 SPI 路径下，账户余额/营销豆/流水由本仓**直接读写共享分库分表**（非经 jifen-soa JSF），仅抵扣计算与积分兑换路径经 JSF 调 jifen-soa。此为 jingbean-core 与 jifen-soa 数据访问的关键差异。
