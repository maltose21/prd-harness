# jingbean-core 历史风险与边界坑

> 单应用历史风险/坑/边界事实层。来源：源码中的防护逻辑、注释告警、占位/失活代码、跨系统口径差异。
> 已沉淀项均带 file:line；无历史事故复盘输入处标"待沉淀"。

## 资金安全 / 一致性风险（代码已设防，逆向验证保留）

| 风险 | 现象/触发 | 现有防护 | 来源 |
|------|----------|---------|------|
| TCC 悬挂（try 晚于 cancel 到达） | 网络乱序致 prepare 在 rollback 之后执行，造成永不被决议的预占 | rollback 空回滚写 EMPTY_ROLLBACK_FLAG 缓存(2h)，prepare 开头校验该标记则拒绝 | AbstractTransactionService:71-75；TransactionCommenBean:219-226 |
| 二阶段并发重复决议 | 同一 tx 的 commit/rollback 并发或重投 | 乐观锁改 tx_stage（lockJingBeanPrepare 失败即抛异常回滚）+ checkTxStage 阶段一致性/REPEAT 幂等 | TransactionCommenBean:155-165/216-256 |
| 扣豆后账户为负 | 并发扣减/缓存与库不一致 | 扣账户余额用乐观锁（WHERE 余额>=扣减值），扣后检测为负则 detectBalanceFailed 回滚拒绝 | ConsumeBeansService:548-557/635-637 |
| 退款超发 | 同一父单多次退/请求数>原扣数 | 父单分布式锁(10s) + charge_back_detail 防重 + 超发校验 + Work 任务二次超发校验发 risk MQ | RefundServiceImpl:240-302；RefundTaskServiceImpl:172-188 |
| 积分兑换刷豆 | 余额=0 转负积分 / 余额充足时进位转移 / 负账户非全额转 | checkAmount 三闸拦截（含注释明确刷豆攻击场景） | JingBeanTransFacadeImpl:195-228 |

## 已知坑 / 注意事项

| 项 | 说明 | 来源 |
|----|------|------|
| 抵扣计算无幂等 | deductionRuleCalcAndSplit 为纯计算查询接口（不落账），但若调用方误把多次计算结果当作可叠加用豆，会重复抵扣——抵扣计算与实际扣豆（preparePay）解耦，幂等责任在扣豆侧 | JingBeanDeductionFacadeImpl:57-90 |
| SKU 维度拆分门控隐蔽 | 仅站点与京豆 deductionMode 双=2 才走 SKU 维度，否则静默走整单——调用方若期望 SKU 拆分但站点配置非 2，会拿到整单结果 | BeanDeductionRuleBaseService:179-181 |
| 退款消息 producer 名复用 | 退款/风险/豆池消息均用 `@JmqProducer(name="marketingbeans")`，独立的 jingBeanCore producer 类已整体注释失活——排查 MQ 时勿找 JingBeanCoreMqServiceImpl | MarketMqServiceImpl:28；JingBeanCoreMqServiceImpl 全注释 |
| 充值 SPI 未实现 | AssetTradeRechargeServiceImpl 全部 return null，若上游误调充值会得到 null（非异常），易被误判成功 | AssetTradeRechargeServiceImpl:26-49 |
| 共享库直写 vs JSF 双链路 | 扣/回滚/退 SPI 直写共享分库分表；抵扣/兑换经 JSF 调 jifen-soa。同一份京豆余额有两条访问路径，缓存失效/口径需对齐（扣豆后主动删用户余额缓存） | ConsumeBeansService:616；JingbeanBaseServiceImpl:46-76 |
| RollbackBeanService 查询校验疑似缺陷 | rollbackTx/queryJingbeanPrepare 处 `CollectionUtils.isEmpty(list) || list.size() != 0` 条件逻辑可疑（size!=0 恒在非空时为真），需复核是否原意为 size()!=1 | ConsumeBeansService:1147（rollbackTx 同类写法） |
| 营销豆消费回滚异步化 | marketingAmount<0 的回滚不在 commit 同步完成，落 marketing_rollback_consume_task 异步处理——回滚"成功"返回时营销豆台账可能尚未最终一致 | RollbackBeanService:602-631 |

## 跨系统口径差异（裁决保留）

- **统一支付新链路 vs jifen-soa 老链路**：_overview.md 描述的 jifen-soa→marketingbeans（MQ/JSF 口径争议）是老发放/消费链路；jingbean-core 是统一支付**新链路**，扣/回滚/退直连共享同库（强一致，无 MQ 台账同步）。二者勿混为一谈。
- **余额 SoT**：抵扣计算/兑换查余额经 jifen-soa（逻辑 SoT）；扣豆直读共享库 UserAccounts（受缓存影响）。需求涉及"余额口径"时须区分调用路径。

## 待沉淀（需 PM / 线上事故复盘输入）

- 线上真实事故案例（扣豆/退款/兑换的资损或客诉）——暂无输入，待沉淀。
- TCC 决议失败的人工补偿流程与监控阈值——暂无输入，待沉淀。
- 营销豆切量开关（SwitchTool ratio）灰度过程中的新旧逻辑差异事故——暂无输入，待沉淀。
