# 指定基线阶段性证据 v2 — PRD-2026-030

日期：2026-10-28。状态：三段独立取证有实际返回，主流程已复核关键事实；其中老现金短段适用范围仍未闭合。两仓完整深查、三档判定及独立对抗仍未完成。本文件不作为清单或PRD审核通过凭证。

## 1. 基线与证据范围

| 仓库 | 本地 origin/release 不可变基线 | 已准备原文范围 |
| --- | --- | --- |
| jd-sep | 8f5e15b7e2dab9bc4415dcdb99acedb6f9728940 | 4718份主源码/配置快照，尚未完整语义核验 |
| fin-point-mall | d0e737787f8c1833053946e21ae08db188eb62f2 | 785份主源码/配置快照；相关模型、提交、查询、枚举已由成功模型段检索 |

两仓HEAD与指定基线不同；codegraph仅用于定位，不证明索引等于release。没有fetch、checkout或修改源码。上述本地ref不代表最新远端或生产版本。

原主流程69份源码、候选清单和原始搜索见[既有证据清单](release-evidence/meta.json)。快照数不是全文阅读或审核数。独立退款报告和11份原文见[independent-refund-v1.md](independent-refund-v1.md)。第6次成功模型段的原始全文报告本轮未从指定历史文件恢复；以下将续聊摘要中的报告要点与本轮直接复核明确分开，不冒充原样返回报告。

## 2. 沿用且仍有效的局部事实

| 编号 | 已核验事实 | 原文及范围 | 保留的盲区 |
| --- | --- | --- | --- |
| GE-01 | 新提交参数包含单个SKU与quantity；活动父子标识不是兑换父子关系 | [ExchangeApiParam](release-evidence/fin-point-mall/fin-pointmall-client/fin-pointmall-api/src/main/java/com/jd/fin/pointmall/client/exchange/param/ExchangeApiParam.java)，21–28、108–116行 | 所有兄弟入口尚未闭合；数量强制校验补证见GE-08 |
| GE-02 | ERP提单现有BundleRelation不能证明组套已实现；该路径只构造一个清单、固定MAIN_ITEM | [提单网关](verified-model-source/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java)，426–457行 | 外部ItemTypeEnum全成员与组套契约、实际拆单回传未核验 |
| GE-03 | ExchangeOrderSyncSplitHandler是数据库分表同步，以原兑换ID计算分表并写同一记录 | [分表同步](release-evidence/jd-sep/jd-sep-web-worker/src/main/java/com/jd/sep/worker/jobhandler/timetask/ExchangeOrderSyncSplitHandler.java)，26–27、75–96行 | 不能据Split命名推断父子拆单 |
| GE-04 | 老ERP退款透传商城订单号和用户，再按兑换记录取消/回滚 | [老消息入口](release-evidence/jd-sep/jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ErpOrderRefundConsumeHandler.java)，70–85行；[处理](release-evidence/jd-sep/jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/common/ErpOrderHandler.java)，301–338、538–551行 | 库存/限购归还内部粒度、原始售后通知完整契约仍未闭合 |
| GE-05 | 新ERP退款按业务订单号查询兑换，按兑换ID发起取消；取消异常在退款处理层仅记录日志 | [独立退款原文](independent-refund-source/OrderRefundGatewayImpl.java)，53–107行 | 查询异常在上述catch之外；消息重投、最终补偿未闭合 |
| GE-06 | 已读新回滚请求取原扣减SN和原积分数，不能凭operateScore/rollBackUuid字段认定支持多次部分退分 | [独立退款证据](independent-refund-v1.md)，IR-2–4及读取清单 | 门面/账本与非京豆后端其他部分退分能力未核验，不能判全系统没有 |
| GE-07 | 老现金退款任务确实调用jdPayService.refundPayOrder，限于待退款支付任务路径 | [现金退款执行](release-evidence/jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/RefundAmountHandler.java)，90–108行 | 任务生成、商品类型和启用范围未闭合；不扩展本次ERP组套售后为新增本方现金退款流程 |

## 3. 本轮直接复核的新事实

### GE-08：新链路该提交路径确实限制quantity为1

[ParamCheckHandler原文](verified-model-source/fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/checkhandler/submit/impl/ParamCheckHandler.java)第87–90行：quantity为空或不等于1即校验失败。本轮已全文读取，并核对原文SHA-256与指定基线manifest一致。

结论范围：这是该新链路提交校验的代码事实，不是“所有新老入口都只允许一件”的全局结论；不能仅改数量校验就认定组套、明细分摊和部分退款已经满足。

### GE-09：有成本分摊透传，但不是已证明的子品交易分摊

- [PromoCostDetailDTO](verified-model-source/fin-pointmall-infra-api/src/main/java/com/jd/fin/pointmall/infra/rights/erp/dataobject/PromoCostDetailDTO.java)第9–17行：按skuId携带部门及成本金额列表。
- [JingBeanCostDetailDTO](verified-model-source/fin-pointmall-infra-api/src/main/java/com/jd/fin/pointmall/infra/rights/erp/dataobject/JingBeanCostDetailDTO.java)第8–16行：按skuId携带部门及京豆成本数量列表。
- [提单网关](verified-model-source/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java)第460–517行：仅京豆业务组写成本扩展；按SKU匹配写入商品XML。第445–457行仅构造一个商品并绑定清单。

本轮实际读取以上两个定义全文和网关426–556行，四份文件SHA-256校验通过，见[保存清单](verified-model-source/manifest.json)。不能漏掉现成成本透传，也不能将部门成本金额/京豆成本直接当用户实付现金/实际扣减积分及可退额度。未证明存在子品购买实例、成交金额守恒、分摊快照冻结或子品退款执行。

### GE-10：ERP“不退分”状态的重试分支与注释不一致

[PointServiceImpl](independent-refund-source/PointServiceImpl.java)第58–100行：效期中断时写NoNeedRollBack并返回成功；已处于NoNeedRollBack时第89–93行仍调用rollbackPoint。本事实已实际复核，不能照注释写成“只修改状态”。尚未证明生产资损或远端重复落账。

## 4. 成功模型段报告要点（未恢复原样全文，不替代直接原文）

续聊摘要记录第6次模型取证实际完成，基线d0e737…62f2，实测338519毫秒、131372 subagent tokens、10次工具使用。摘要中的其他事实：

1. 公开提交和领域参数未含结构化子品集合，输入extMap未由提交转换器透传；主体、扩展、支付和七持久模型没有已核验的结构化兑换父子关系。数据库DDL唯一索引未查。
2. 创建扩展数量及查询返回数量写1；oldExchangeId=id不是兑换父子关系，活动父子字段属于活动/库存关系。
3. 积分取活动商品配置，现金取履约返回实际订单金额；是兑换单级记录。查询缺支付记录时回退活动商品金额，不能用这种回退作为退款购买快照。
4. C端列表/详情/支付链接、商家列表/详情/游标查询所核验返回均为扁平记录；DTO有字段不等于转换器实际返回有效数据。
5. 相关商品、活动、支付、库存、取消及订单状态枚举有完整检索记录；外部trade2组套类型与履约拆单仍是盲区。

上述要点本轮没有逐条重做全量语义核验，后续判档需要原报告或对应原文读取台账，不能直接用摘要宣称两仓深查已完成。

## 5. 风险必须传入后续方案与PRD

| 风险 | 组套/子品退款如何放大 | 最低缓解方向 |
| --- | --- | --- |
| 退分仍使用原兑换积分数与原扣减流水 | 多子退款可能退原单总积分，或不同子退款被整笔去重吞掉 | 关联原扣减渠道和凭据；每次退款稳定标识；使用购买快照的本次应退数；成功和在途均占用累计上限 |
| 不退资格状态在重试分支仍发起退分 | 多子退款增加同一资格判断被重复触发的机会 | 退款资格与处理状态统一校验，明确无需退分的终态和允许重试边界 |
| 取消失败被日志吸收 | 多子品使局部失败更多，消息层结束不等于本次退分成功 | 独立记录退款处理结果，失败可查询、可重试、可对账；不以消息接收作为成功 |
| 查询缺支付记录回退活动价格（报告要点，待补原文） | 改价后子品分摊/退款不可核对 | 查询标明购买快照缺失；退款不得取当前活动价，不猜金额或积分 |
| 兑换记录级库存/限购归还（内部粒度未闭合） | 每退子品调用整单取消可能重复返整套库存和资格 | 未核验前不调用整单恢复替代子品处理；按原占用对象及数量归还，组套资格与子品库存分别约束 |

## 6. 三档判定及未闭合项

R1–R6均仍未正式落三档：老仓完整相关模型/接口/枚举、路由与现金任务范围、库存限购/伊藤共享路径、积分门面与后端部分退分、外部提单/售后契约尚未闭合。没有gap对抗、清单Reviewer、scope-filter或PRD Reviewer通过记录。

## 实际读取清单

既有69份快照和两段报告范围分别按各自manifest/原报告记账。本轮直接复核：ParamCheckHandler全文；PromoCostDetailDTO全文；JingBeanCostDetailDTO全文；JdPassSubmitOrderGatewayImpl 426–556行；PointServiceImpl沿用已经直接复核的58–100行。四份新增长期保存源码均验证SHA-256；未运行生产测试或构建。

## 7. 第10次成功短段：现金退款任务仍未追到生成入口

独立短段有真实返回，本方另读不可变快照复核：CancelExchangeTaskHandler 110–213、248–325行，ExchangeServiceImpl 1018–1078行，ExchangeManagerImpl 493–558行，RefundAmountHandler 202–225行。原文保存在[old-cash-source/manifest.json](old-cash-source/manifest.json)：6份文件SHA-256一致，其中额外同名MQ任务枚举仅复制，未计语义读取。

### GE-11：混合支付取消改变支付状态，不等于生成现金退款任务

[CancelExchangeTaskHandler](old-cash-source/jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/CancelExchangeTaskHandler.java)第123–134、248–250行只对SCORE_AND_MONEY走混合支付取消；182–191行系统取消置WAIT_REVOKE，商家/默认用户取消置WAIT_REFUND。269–322行构建积分、库存、限制回滚任务，本段没有创建现金退款任务。

[ExchangeServiceImpl](old-cash-source/jd-sep-service/src/main/java/com/jd/sep/service/exchange/impl/ExchangeServiceImpl.java)第1039–1044行转交并调度传入任务；[ExchangeManagerImpl](old-cash-source/jd-sep-manager/src/main/java/com/jd/sep/manager/exchange/impl/ExchangeManagerImpl.java)第511–534行更新状态并持久化这些任务。不能以“待退款”状态证明现金任务生成或确定ERP组套售后必走此路径。

[RefundAmountHandler](old-cash-source/jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/RefundAmountHandler.java)第216–223行退款金额取payAmount，交易流水现场生成随机值。它仍是支付订单级金额来源，不能直接当子品现金退款方案。

### GE-12：父活动限购已存在于取消回滚判断

CancelExchangeTaskHandler第302–317行含BIND_MAIN_ACTIVITY_LIMIT、日/月/年/活动期等限制回滚条件。本事实提示后续限购不能凭少数枚举或新仓单一字段判“需要从零新增共享父活动能力”。ExchangeManagerImpl第500–502行库存回滚使用原兑换quantity；库存内部目标和伊藤路径仍需顺链核验，不能判完整子品库存归还已实现。

### 独立返回原文（完整保留，不作为整体审核结论）

```text
生成点未闭合，不能据此认定ERP组套售后必走现金退款链。

已证实：
- TaskTypeEnum第79行将类型16映射到refundAmountHandler。Handler第90–108、216–221行实际仅允许WAIT_REFUND，按兑换单获取支付订单，退款金额取payAmount；注释中的“可重试退款”并非实际放行条件。
- 上溯取消链3个实现文件：CancelExchangeTaskHandler第123–134、248–250行，仅SCORE_AND_MONEY进入混合支付取消；第182–191行系统取消设待撤销，商家/默认用户取消设待退款。
- 该Handler第269–322行只构建积分、库存、限制回滚任务；ExchangeServiceImpl第1039–1044行转交并调度；ExchangeManagerImpl第511–534行更新状态、持久化传入任务。这段链没有创建现金退款任务。

未闭合：类型16的真正生成入口、商品类型限制及ERP组套售后入口；达到上溯限额后停止，不能将“设置待退款”视为“生成现金任务”。

[读取清单]
全部commit：8f5e15b7e2dab9bc4415dcdb99acedb6f9728940（按指定快照，未用Git核验）。下列为实际Read范围或grep返回行。
原文目录前缀：/tmp/zero-prd030-sep-release-20261028-nr50b52c/
- jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/RefundAmountHandler.java：1–226
- jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/CancelExchangeTaskHandler.java：1–415
- jd-sep-service/src/main/java/com/jd/sep/service/exchange/impl/ExchangeServiceImpl.java：1018–1078；grep 238–249、348–349、402–403、421–422、436–437、738–739、770–771、1012–1013、1083–1084、1106、1237、1355–1356、1563
- jd-sep-manager/src/main/java/com/jd/sep/manager/exchange/impl/ExchangeManagerImpl.java：493–558
- jd-sep-domain/src/main/java/com/jd/sep/domain/enums/TaskTypeEnum.java：grep 77、79、81、83
- jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/RevokeOrderPayHandler.java：grep 78
- jd-sep-service/src/main/java/com/jd/sep/service/exchange/impl/CancelExchangeServiceImpl.java：grep 26、55、156、168、186–189、191–194、426、437、474、526–527、536、547
- jd-sep-web-worker/src/main/java/com/jd/sep/worker/task/RefundAmountWork.java：grep 11
- jd-sep-web-worker/src/main/java/com/jd/sep/worker/task/RevokeOrderPayWork.java：grep 21、25
- jd-sep-domain/src/main/java/com/jd/sep/domain/third/jdpay/dto/TradeRefundReqDto.java：grep 257
- jd-sep-web-soa/src/main/java/com/jd/sep/soa/service/impl/JdPayNotifyServiceImpl.java：grep 207
- jd-sep-manager/src/main/java/com/jd/sep/manager/exchange/ExchangeManager.java：grep 118
[/读取清单]
```

说明：上述原文保留所有结论和读取项，展示时移除Markdown加粗/行内反引号并将重复目录前缀集中列出；不是字节级原样副本。随后老主体/路由新正常段首次执行再次429，无完成报告，只有未附锚点的局部返回，不采信为完整取证。十次恢复额度已用尽，不继续无限恢复。
