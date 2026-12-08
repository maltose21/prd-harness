# fin-point-mall 事件契约（events / MQ）

> 单应用 MQ/事件事实层。来源：arch-analysis §7 + 源码 file:line 核验（app/exchange/listener/）。
> 本仓 MQ 角色以**消费方**为主（监听 ERP 实物订单与权益过期消息驱动兑换单状态流转）。

## MQ 消费（作为消费方，app/exchange/listener/）

| Listener | 触发时机（上游事件） | 本仓处理 | 关联规则 |
|----------|--------------------|---------|---------|
| ErpOrderCancelListener | ERP 实物订单取消 | 触发兑换单取消链路（仅 MQ 可取消 ERP 单） | BR-FPM-20/41 |
| ErpOrderCompleteListener | ERP 实物订单完成 | 兑换单状态推进 | BR-FPM-41 |
| ErpOrderRefundListener | ERP 实物订单退款 | 仅处理"退款成功"(refundStatus=13)，回滚积分（ERP 特殊链路） | BR-FPM-14/42 |
| ErpOrderPopOutStorageListener | POP 实物出库 | 兑换单状态→已发货 | — |
| ErpOrderSelfMarketOutStorageListener | 自营实物出库 | 兑换单状态→已发货 | — |
| ErpOrderReconciliationListener | ERP 对账 | 对账处理 | — |
| RightExpireListener | 权益过期 | 按 兑换 id+pin 调过期网关，状态→核销过期(WRITE_OFF_EXPIRE=8) | BR-FPM-43 |
| FinExchangeEsSyncListener | 兑换单变更 | 同步兑换单到 Elasticsearch（供查询） | — |
| SepDataSyncListener | SEP 数据同步 | 老 SEP 数据迁移同步（印证 SEP 同源） | — |

**消费通用前置过滤（渠道判定）**：ERP 类订单消息先按 sendPay 调 `checkSep` 判定是否积分商城渠道，非本渠道直接跳过（ErpOrderRefundListener.java:64-70；ErpOrderCancelListener / ErpOrderCompleteListener 同模式）。[BR-FPM-41]

**ERP 退款过滤**：仅 refundStatus=13（退款成功）才处理，其余忽略（ErpOrderRefundListener.java:30,76-78）。[BR-FPM-42]

## MQ 生产（作为生产方）

- **无独立对外业务 MQ 主题**：本仓未发现自定义对外京豆/兑换业务 MQ 生产（库存落库走定时 Job + 内部 Saga，非 MQ；权益发放走 JSF Gateway 同步调用）。
- 京豆扣减/回滚不经 MQ，走 PointGateway → JingBeanJsfFacade JSF 同步调用（见 api.md）。
- ES 同步为消费内部变更后写 ES，非对外业务事件。

> 注：京豆侧的财务台账 MQ / 即将过期提醒 MQ / 退豆风控监控 MQ 等均落在京豆主域（jifen-soa / marketingbeans），与本仓无关。本仓只在「消费京豆」接缝同步调用京豆 JSF。
