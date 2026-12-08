# 指定基线阶段性取证 — PRD-2026-030

状态：主流程阶段性证据；相关能力尚未完整语义核验，未执行独立gap对抗，不可据此完成三档判定或进入交付。
日期：2026-10-27。证据来自本地origin/release，不代表已fetch最新远端或当前生产部署。

## 基线及取证方式

| 仓库 | 本地origin/release | 当前HEAD | 差异 |
| --- | --- | --- | --- |
| jd-sep | 8f5e15b7e2dab9bc4415dcdb99acedb6f9728940 | b04f3f24720bceda492b57fb9e0f50e1391d2e40 | 不同 |
| fin-point-mall | d0e737787f8c1833053946e21ae08db188eb62f2 | 216945b6b7e2901edf17bab411d583fa1f7a4512 | 不同 |

codegraph两仓status均可用且显示索引对检出目录up to date；这不等于索引对应origin/release。符号定位后已用git show origin/release取出指定内容，未fetch、checkout、改源码或重建索引。

实际git show保存69份源码：首轮62份、沿命中路径补7份。快照数量不等于已语义审查全部69份。完整文件/枚举/接口名称清单和原始搜索已保存，但未读全所有枚举和接口实现。

- [基线/查询执行记录](release-evidence/meta.json)
- [首轮实际git show清单](release-evidence/read-manifest.json)
- [沿调用路径补充读取清单](release-evidence/expanded-read-manifest.json)
- [jd-sep完整候选清单](release-evidence/jd-sep-inventories.json)：289个主代码枚举文件、308个兑换/积分相关接口候选；这是发现范围，不是全部相关性已审核。
- [fin-point-mall完整候选清单](release-evidence/fin-point-mall-inventories.json)：93个主代码枚举文件、129个兑换/积分相关接口候选。
- [jd-sep父子/组套原始搜索](release-evidence/jd-sep-search-parent-child.txt)、[部分退款原始搜索](release-evidence/jd-sep-search-partial-refund.txt)
- [fin-point-mall父子/组套原始搜索](release-evidence/fin-point-mall-search-parent-child.txt)、[部分退款原始搜索](release-evidence/fin-point-mall-search-partial-refund.txt)

## 已核验的局部事实

### GE-01：提交对象包含单个SKU与数量，不能由此证明固定一件

新兑换入口参数中存在单个skuId与quantity：ExchangeApiParam.java第21–28行；同文件parentActivityWareId/parentActivityId为活动关系字段，第108–116行，不能把它当兑换父子单。

[指定基线原文](release-evidence/fin-point-mall/fin-pointmall-client/fin-pointmall-api/src/main/java/com/jd/fin/pointmall/client/exchange/param/ExchangeApiParam.java)

范围限制：尚未完整核验数量校验、所有兄弟提单入口和扩展点，不能判“任何链路都只允许一件”。

### GE-02：商城提单中存在BundleRelation，不等于已经支持本需求的虚拟组套

JdPassSubmitOrderGatewayImpl.java第425–434行明确只构造一个购物清单对象，并设置ItemTypeEnum.MAIN_ITEM；第429行对虚拟组套的注释只是清单类型说明。BundleRelation是现有提单组织结构，不能因为命中Bundle一词就认定已经形成多子品兑换关系。

[指定基线原文](release-evidence/fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java)

范围限制：尚未读全外部提单依赖中的类型/关系能力；完整相关实现清单与独立对抗未完成，不提前判整体gap。

### GE-03：“Split”同步任务是数据库分表，不是兑换父子单拆分

ExchangeOrderSyncSplitHandler.java第26–27行说明兑换单同步到分表；第75–96行以原兑换id计算tableIndex、向分表插入或更新同一兑换记录。该命中不能用作虚拟组套父子订单能力证据。

[指定基线原文](release-evidence/jd-sep/jd-sep-web-worker/src/main/java/com/jd/sep/worker/jobhandler/timetask/ExchangeOrderSyncSplitHandler.java)

### GE-04：老ERP退款消息的实际透传粒度为商城订单号和用户

ErpOrderRefundConsumeHandler.java第70–85行只处理退款成功消息，并把orderId/customerId构造成OrderMsg后调用doOrderRefund。该路径未向后续传入子品标识、数量或refundAmount。

ErpOrderHandler.java第301–338行按商城订单号查询兑换单、排除新架构生成订单；第538–551行以该兑换记录推进待回滚/取消，并调用库存与限购恢复。该已读路径是兑换记录级处理，不能直接套用成独退子品。

- [老消息入口](release-evidence/jd-sep/jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/ErpOrderRefundConsumeHandler.java)
- [老退款处理](release-evidence/jd-sep/jd-sep-web-mq/src/main/java/com/jd/sep/mq/handler/common/ErpOrderHandler.java)

范围限制：库存/限购恢复的内部实现尚未完整核验；不把方法名当实际全量恢复已确认。商城原始售后通知契约也未查全。

### GE-05：新ERP退款消费者关联兑换后调用取消，而不是已证明的子品部分退分

OrderRefundGatewayImpl.java第52–79行按商城订单号找到兑换，按新兑换标记、ERP类型、PLUS店铺白名单筛选；第94–106行构造CancelExchangeParam，传兑换id并调用cancelExchange，异常被catch记录。

[指定基线原文](release-evidence/fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/mq/impl/OrderRefundGatewayImpl.java)

必须带入后续设计的风险：不能因消息层返回就假定取消/退分成功；该catch之后的最终补偿和对账机制尚未核验。实际线上白名单/切量配置不可从默认代码值推出。

### GE-06：存在operateScore/rollBackUuid字段，但已读回滚调用实际使用原积分数和原请求流水

- ScoreRollBackParam.java第19–34行包含uuid、rollBackUuid、oldScore、operateScore。
- ScoreParamConverter.java第62–83行将原pointNumber映射为oldScore，将请求标识同时放到uuid与rollBackUuid。
- JPeasRequestConverter.java第100–115行回滚请求sn使用uuid，amount使用oldScore。
- PointGatewayImpl.java第128–146行再次用oldScore设置amount并调用rollbackeBeans。

因此，“有可操作积分数字段”不能证明这个回滚执行路径已支持不同子退款分别退分；“一扣一回”知识摘要也不能证明积分门面/账本没有其他部分退分能力。

- [回滚参数](release-evidence/fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/param/ScoreRollBackParam.java)
- [参数映射](release-evidence/fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/ScoreParamConverter.java)
- [门面请求转换](release-evidence/fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/converter/JPeasRequestConverter.java)
- [积分执行调用](release-evidence/fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/score/impl/PointGatewayImpl.java)

剩余盲区：门面/账本和非京豆积分后端的完整多次部分退分契约、原扣减关联与累计额度约束未核验，不能判必须新增或直接可复用。

### GE-07：旧架构存在现金退款任务，知识全局概括与代码不一致

RefundAmountHandler.java第105–108行确实构造退款参数并调用jdPayService.refundPayOrder；第90–96行限定在兑换支付状态待退款的任务处理路径。这证明代码中存在发起现金退款的执行能力，但尚未核验其任务生成、商品类型和生产启用范围。

[指定基线原文](release-evidence/jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/task/processor/handler/RefundAmountHandler.java)

处置：不能再把知识摘要“两侧从不发起现金退款”写成全局代码事实。仍保留本次京东ERP商品售后的本方职责边界，不据此扩大需求为积分商城新增现金退款功能；须追清该既有支付任务是否与本需求链路交叉。

## 仍未闭合的深查与判定

| 需求 | 已有局部依据 | 未完成项 | 三档状态 |
| --- | --- | --- | --- |
| R1 组套兑换 | GE-01/02 | 全部商品类型/提交入口/校验与外部组套关系 | 未落档 |
| R2 父子单/子品 | GE-01/03/04/05 | 全量主体、明细、拓展映射与履约拆单更新 | 未落档 |
| R3 金额/积分分摊 | 支付与订单快照已取 | 原正式成交分摊能力、金额口径与全部相关实现 | 未落档 |
| R4 只退子品 | GE-04/05/06/07 | 原始售后契约、门面/账本及各后端、幂等/并发累计约束 | 未落档 |
| R5 查询 | 返回/模型快照已取 | 全部读路径、返回明细及父子聚合可复用性 | 未落档 |
| R6 兼容/路由 | GE-04/05及路由快照已取 | 完整路由判断、实际权威、库存限购与伊藤共享路径 | 未落档 |

独立任务累计8次明确429；本轮最多1个子任务、收窄为短段后仍失败，见[试验记录](concurrency-trial.md)。另有中断或停止事件，不记为成功审核。尚无独立gap对抗、清单审核、scope-filter或Reviewer报告。不能把局部事实包装成“完整取证已完成”。

## 实际读取清单

CLI实际全文git show文件逐项见上述两个JSON清单（共69份）。本轮主流程额外语义查看的代码为GE-01–07所链接文件，其中ExchangeApiParam/ExchangeOrderBO为字段检索，商城提单、旧退款处理和现金退款任务为标明的片段查看；不计全部快照为全文语义审核。

本轮额外实际读取知识：capability-graph.yaml第941–1252行（indexes、disambiguation及邻近validation）；该知识已TTL到期，仅作定位。代码上下文检索仅定位标题/行，未补齐全文，不计完整加载。
