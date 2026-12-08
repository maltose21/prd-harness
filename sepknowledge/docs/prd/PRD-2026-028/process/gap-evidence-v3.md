# PRD-2026-028 当前 release 取证 v3

日期：2026-10-27；主流程取证，**独立 gap 对抗与整份清单审核未完成**。旧轮次的“通过”不适用于本轮。

## 基线

jd-sep origin/release=`8f5e15b7e2dab9bc4415dcdb99acedb6f9728940`；fin-point-mall origin/release=`d0e737787f8c1833053946e21ae08db188eb62f2`。快照=`/tmp/zero-sep-release.5Ozu5C`。知识新鲜度消费见同目录 knowledge-context-20261027.md。

以下均为 origin/release 当前源码，而非工作区 HEAD；旧 GE-1 仅用于定位线索。提单方法与超时任务的行号已重新取得。

## GE-28-1 标识与提单

- 老 `JdPaasSubmitOrderServiceImpl.java:740` 将 exchange.uuid 设为 orderGuid。
- 新 `JdPassSubmitOrderGatewayImpl.java:652–666` 从 param.requestId 取得 uuid，再设为 orderGuid。
- 老主编排 `ExchangeWareStandardServiceImpl.java:344–371`：构建兑换单、校验混付、插入兑换单，在消费积分与提单前发生。新 CreateExchangeOrderActionImpl 已定位，创建对象及落库完整事务仍需补核，不能仅凭 requestId 字段存在断言消息一定可关联。
- 消息侧是否原样回传 guid、source、pin、完整子订单号和最终性：**未取得真实成功消息契约**。失败消息拟包含的字段不能当成功消息已支持的字段。

建议优先复用现有请求标识与权威兑换记录，不新增关联表；pin用于归属校验，不能单独关联订单。查询必须能区分“确无记录”和“查询失败/暂不可见”。

## GE-28-2 当前消息注册全集

当前 release XML实际解析：老 web-mq 22 个注册 listener，新系统9个。全量注册名称保存在本目录 `registered-listeners-20261027.json`。

老22项：binLake、商品变更、缓存同步、drc同步、用户行为、订单完成、取消、POP出库、退款、促销商品变更、青绿订单、制证、兑换ES同步、用户注销、流水、流水过期、促销审批、自营出库、对账、停车券变更、权益过期、活动商品ES同步。

新9项：数据同步、ES同步、订单完成、取消、POP出库、自营出库、对账、退款、权益过期。

新 `fin-pointmall-main/src/main/resources/profile/jmq.properties:29–41` 为六类ERP生命周期topic与权益过期topic，没有订单创建结果topic。老注册里的青绿专用消息不等于通用下单成功消息。

事实范围：已查当前主要注册XML及新profile；其他部署/注解注册的全仓穷尽下钻仍需补齐，不以一次关键词搜索代替全量证明。暂判新增成功消息消费缺口，待独立审核确认。

## GE-28-3 两仓通信异常与反查

老网关 `JdPaasSubmitOrderServiceImpl.java:174–198`：超时上抛，其他 Throwable 被记录后继续；无有效结果返回 success=false。老主编排 `ExchangeWareStandardServiceImpl.java:411–424,435–450`：超时与普通异常区分，普通失败可能走回滚/置失败。**非超时通信异常不能直接被认定最终失败**。

老 `JdErpExchangeTimeoutStrategy.java:84–106` 已有 uuid+pin 反查及补订单号；109–149 查询订单号为空时置失败并创建积分/库存回滚任务。`ExchangeServiceImpl.java:1560–1566` 插入后立即 dispatch；TaskTypeEnum EXCHANGE_TIMEOUT的延迟为0，非“24小时后才反查”。`ExchangeTimeoutTaskHandler.java:42` 仅允许兑换中，可能遗漏待支付异常单。

新 `ERPOrderHandlerImpl.java:128–197` 已有 requestId+pin 反查：

- 139–146 已知失败代码走补偿。
- 152–161 有订单号则补记且不补偿。
- 162–174 无订单号达到重试次数上限后允许后续回滚。
- **178–183 反查结果isSuccess=false也被转为补偿成功、needCompensate=true。** 是否该结果必然等于外部最终失败，代码未证明；必须核对返回码契约并保护未知结果，不能写“新链路已完全健壮”。
- 186–191 反查抛异常则继续重试。

重要修正：查单能力是复用；**查无订单号/重试用尽/查单失败自动触发回滚的语义须在两链路修正或完成最终性证明**，不把旧资料“只修老链路”的说法当现状结论。

## GE-28-4 全状态与现金分支

当前两仓状态完整常量区均为：1兑换中、2兑换成功、3兑换失败、4失败已回滚、5取消中、6已取消、7待支付、8核销过期（遗留）、9已发货。

老 `ExchangeCheckMixPayExtStandardHorzService.java:69–79`：ERP非零元在落库前置待支付；主编排359先混付校验、371后落库。消息成功仅证明京东成单，不能置现金未支付单为兑换成功。

新 `ERPOrderHandlerImpl.java:84–100` 通下入口要求ERP活动+SKU+ERP兑换单；`ExchangeOrderUpdateService.java:55–80` 成功更新含订单号、支付、日志、限购和物流集合，并非只改一个状态字段。新仓成功/失败更新的持久化互斥及支付状态具体投影还须 repository 级复核，不在本轮预判它已支持条件更新。

建议复用兑换中/待支付，加“提单待确认”业务标记，不新增状态枚举。同步返回、查单、成功消息竞争同一次确认；已确认成功后不能被旧异常倒退。既有完成/取消/两类出库/退款/对账需纳入并发及乱序回归。

## GE-28-5 伊藤与范围

完整商品枚举已查；两仓 isSku仅SKU，新通下入口明确要求SKU。伊藤GIFT不在该新链路分支，老超时策略完整常量区不含GIFT。老租户扩展调用覆盖尚需补完；不凭商品为“实物”扩大到伊藤/VOP/ECLP。

本需求不增加现金退款或京东内单取消能力。不把旧设计的外部取消建议视为现有接口。迟到成功×已退积分/释放资源必须保留资损冲突处理，自动冲正与人工闭环取舍尚未经过本轮独立审核。

## GE-28-6 实际影响面与缺口

实际 codegraph query/status/impact已经执行，原始图结果引用027/process下两份trade-impact JSON：老47节点46边、新41节点40边，depth=3。覆盖通下构造与权益发放入口的候选传播。图索引行号已落后 release，不当当前源码事实。

未完成：消息消费/状态更新/补偿的额外根 impact、所有既有生命周期handler的状态互斥、数据库按guid可见性、新创建对象完整落库时序、老租户扩展和新 repository 级复核。**不能据目前两个通下根的impact宣称028全影响面已查全。**

## 读取清单

主流程实际读取：两仓提单构造、两仓商品与订单状态完整常量区、老主兑换编排344–451、老混付69–113、老超时策略84–155、老超时handler及策略/任务枚举命中、ExchangeServiceImpl插任务段、新ERPOrderHandlerImpl76–197、新ExchangeOrderUpdateService55–80、两份注册XML全部listener元素、新jmq配置、旧gap-evidence-v1（仅线索）。知识内容与未完成下钻见同目录加载记录。

本轮失败代理只返回执行计划，没有形成独立取证或审核结论。
