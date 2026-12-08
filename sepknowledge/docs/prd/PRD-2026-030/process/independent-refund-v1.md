# 独立实时取证 — 新链路退款短段

日期：2026-10-28。状态：独立取证已实际完成；不是完整gap对抗、清单Reviewer或PRD Reviewer通过报告。
本轮最多10次重试中的第1次成功，退款短段的重复执行停止；后续未完成段仍继续串行取证，不表示剩余9次派发全部停止。此结果只证明本次调用可用，不能单独归因于降低并行数。

## 执行范围与基线

- 独立Explore上下文；未读取知识文件、旧PRD、主流程gap依据或指定快照。
- 仓库：fin-point-mall；本地origin/release：d0e737787f8c1833053946e21ae08db188eb62f2。
- 代理逐项git show核验。代理报告未实测codegraph查询，仅定位到本地DB；不以此判无能力。
- 本方保存代理引用的11份原文到[independent-refund-source/manifest.json](independent-refund-source/manifest.json)，均取自上述不可变commit，非当前HEAD。
- 工具观测：133515毫秒、41266 subagent tokens、4次工具使用；不推算人工采纳或全流程效率。

## 独立返回的关键事实

| 编号 | 事实 | 指定基线来源 |
| --- | --- | --- |
| IR-1 | 按业务订单号与用户查到一张兑换单，再按兑换单ID取消；取消编排含取消权益、退积分、退缓存、置已取消 | OrderRefundGatewayImpl 53–107；ExchangeOrderDomainService 118–145；SagaStateMachineFactory 135–152 |
| IR-2 | 退积分数由兑换单pointNum，经PointBO.pointNumber、oldScore进入退款请求amount；本段不取子品数量或分摊积分 | PointBOConverter 7–20；ScoreParamConverter 62–84；JPeasRequestConverter 100–125；PointGatewayImpl 128–162 |
| IR-3 | 取消请求使用随机UUID，但退积分SN取兑换单原requestId，与原扣减SN映射一致；已有取消/skip标记会跳过 | OrderRefundGatewayImpl；RollbackUserPointActionImpl 32–62；PointBOConverter；JPeasRequestConverter 54–79/100–125 |
| IR-4 | 积分执行在data非空且返回成功、重复或已回滚码时才判成功 | PointGatewayImpl 205–213 |
| IR-5 | 积分执行异常抛出，退积分动作返回false，取消服务失败抛出，退款处理层捕获后仅记录日志；查询异常不在该catch内 | OrderRefundGatewayImpl；ExchangeOrderDomainService；RollbackUserPointActionImpl；PointGatewayImpl |
| IR-6 | ERP效期中断分支会写NoNeedRollBack并返回成功；已处于该状态时的分支却仍调用rollbackPoint，与“只改状态”注释不一致 | PointServiceImpl 58–100 |

## 主流程采信与风险传递

- IR-1–5与已有阶段性GE相容，补齐原退积分流水和数值来源，但不能据此宣称门面/账本没有其他部分退分能力。
- IR-6已由主流程额外读取不可变基线PointServiceImpl 52–102行核验：第89–93行在NoNeedRollBack分支确实调用rollbackPoint。该风险不能用注释当真实行为覆盖。
- 后续需求/方案须防止同一子退款重试误退原单全部积分，以及效期中断应不退却因重试分支再次退分；缓解方向为按原权益退款资格判定与本次退款状态统一校验、稳定退款标识、累计上限和退款对账。具体改动仅在完整gap取证和独立对抗后落档。
- IR-5提示不能把消息处理返回视为取消或退分成功；MQ重投与Saga重试/补偿语义仍须核验，保留结果查询、失败可见和对账补偿约束。

## 未闭合项

子单映射、部分退款完整能力、远端幂等/累计额度契约、MQ重投、Saga实际重试、库存限购/伊藤影响均未由本短段闭合。不得将本报告当作整份清单通过凭证。

## [读取清单]

知识库文件：无。旧PRD/主流程依据/指定源码快照：未读取。
实际代码文件及关键依据（完整路径见manifest，下面链接到指定commit快照）：

- [OrderRefundGatewayImpl.java](independent-refund-source/OrderRefundGatewayImpl.java)：退款查询、取消发起及catch范围。
- [ExchangeOrderDomainService.java](independent-refund-source/ExchangeOrderDomainService.java)：取消失败向上传播。
- [SagaStateMachineFactory.java](independent-refund-source/SagaStateMachineFactory.java)：取消编排步骤。
- [RollbackUserPointActionImpl.java](independent-refund-source/RollbackUserPointActionImpl.java)：skip与退积分结果处理。
- [PointBOConverter.java](independent-refund-source/PointBOConverter.java)：原请求标识、原积分数来源。
- [PointServiceImpl.java](independent-refund-source/PointServiceImpl.java)：ERP效期与无需回滚分支。
- [ScoreParamConverter.java](independent-refund-source/ScoreParamConverter.java)：原数值/流水映射。
- [JPeasRequestConverter.java](independent-refund-source/JPeasRequestConverter.java)：原扣减/回滚SN及amount。
- [PointGatewayImpl.java](independent-refund-source/PointGatewayImpl.java)：远端调用、异常与成功判定。
- [CancelExchangeActionImpl.java](independent-refund-source/CancelExchangeActionImpl.java)：取消落账。
- [DealCancelExchangeActionImpl.java](independent-refund-source/DealCancelExchangeActionImpl.java)：已读，未承载上述关键结论。

[/读取清单]
