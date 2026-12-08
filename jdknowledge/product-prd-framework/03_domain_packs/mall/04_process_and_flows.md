# 04 流程与链路

## 正向流程

- 新兑换订单：老入口或用户端进入新订单域 → 校验兑换限制和限流 → 创建或查询兑换订单 → 写订单日志 → 需要时联动积分、支付、库存、优惠券；来源：`applications/fin-point-mall/system_facts/capabilities.md`、`applications/fin-point-mall/system_facts/business-rules.md`、`applications/fin-point-mall/system_facts/events.md`。
- 通兑外部兑换：外部接入方发起积分兑换 → 通兑平台适配外部供应商和积分账户 → 异步处理兑换操作 → 可查询兑换记录；来源：`applications/point-shop-sep/system_facts/capabilities.md`、`applications/point-shop-sep/system_facts/business-rules.md`、`docs/training/raw-prds/02-联调需求登记ET.md`。
- 积分发放/消费：商城、通兑或外部调用方提交积分操作 → 积分中台校验业务类型、渠道风控和幂等 → 写积分账户/流水 → 进入统计链路；来源：`applications/point-shop-sep-score/system_facts/capabilities.md`、`applications/point-shop-sep-score/system_facts/business-rules.md`、`applications/point-shop-sep-score/system_facts/events.md`。
- 活动商品同步：同步任务或管理端发起 → 从老活动/活动商品同步兑换限制数据 → 新订单域使用限制结果；来源：`applications/fin-point-mall/system_facts/business-rules.md`、`applications/fin-point-mall/system_facts/capabilities.md`。

## 逆向流程

- 兑换订单取消：取消前校验用户是否可取消和是否有授权 → 混合支付场景同时检查商品、积分操作和支付状态 → 通过后进入积分、支付、库存等补偿 → 写取消日志；来源：`applications/fin-point-mall/system_facts/business-rules.md`、`applications/fin-point-mall/system_facts/common-risks.md`。
- 积分消费回滚：按原消费记录或计划名定位 → 校验积分渠道风控 → 校验是否重复回滚 → 构造回滚操作 → 写积分流水和统计；来源：`applications/point-shop-sep-score/system_facts/business-rules.md`。
- 通兑积分回滚：根据外部兑换记录和操作类型回滚积分 → 区分扣减和增加方向 → 保留外部供应商处理结果；来源：`applications/point-shop-sep/system_facts/business-rules.md`、`applications/point-shop-sep/system_facts/common-risks.md`。

## 异常与补偿

- 混合支付取消条件多，任一积分、支付或商品状态漏判都会错判可取消；来源：`applications/fin-point-mall/system_facts/common-risks.md`。
- 通兑兑换异步处理可能产生延迟订单，PRD 必须写查询、补偿和用户提示；来源：`applications/point-shop-sep/system_facts/common-risks.md`。
- 积分回滚漏幂等校验会重复回滚，风控不通过不能继续执行；来源：`applications/point-shop-sep-score/system_facts/common-risks.md`。
- 手机号查用户必须写授权与脱敏；来源：`applications/point-shop-sep/system_facts/common-risks.md`。
- 高峰兑换有限流检查，PRD 必须写降级提示和重试建议；来源：`applications/fin-point-mall/system_facts/common-risks.md`。
