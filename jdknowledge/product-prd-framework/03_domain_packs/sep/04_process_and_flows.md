# 04 流程与链路

## 正向流程

- 兑换提交：C 端、商家端或外部调用方发起兑换 → 老商城判断业务规则和活动商品 → 按分流口径进入老链路或新积分商城链路 → 下游处理库存、优惠券、物流和积分服务 → 返回兑换结果；来源：`applications/jd-sep/system_facts/capabilities.md`、`applications/jd-sep/system_facts/business-rules.md`。
- 兑换查询：调用方查询兑换订单列表或详情 → 老商城返回兑换商品、活动商品、订单列表/详情等结果 → 页面或外部系统展示；来源：`applications/jd-sep/system_facts/responsibilities.md`、`applications/jd-sep/system_facts/data-model.md`。
- 中间层适配：积分商城或老 JPOS 调用中间层 → 中间层查询渠道、规则表达式、普通豆过期数或逆向可退量 → 转发到抵扣规则、过期查询或京豆基础能力 → 返回统一处理结果；来源：`applications/jposMiddleware/system_facts/capabilities.md`、`applications/jposMiddleware/system_facts/events.md`。
- 调度迁移：迁移消息或定时任务触发 → 调度任务处理收入/消费豆迁移、活动状态或冻结字段修复 → 写目标流水、账户或比对结果；来源：`applications/dispatchsvc/system_facts/capabilities.md`、`applications/dispatchsvc/system_facts/events.md`。

## 逆向流程

- 商家侧取消：商家侧发起取消兑换 → 老商城判断订单状态、业务组和库存归还口径 → 执行取消、积分/库存后续处理 → 返回取消结果；来源：`applications/jd-sep/system_facts/business-rules.md`、`applications/jd-sep/system_facts/data-model.md`。
- 积分消费回滚：涉及积分消费回滚时，sep 只写积分操作服务的消费方动作和后续补偿，不能写成京豆账本规则；来源：`applications/jd-sep/system_facts/business-rules.md`、`applications/jd-sep/system_facts/responsibilities.md`。
- 逆向可退量查询：中间层按订单、用户和商品维度查询可退发放数量 → 返回给上层决定退款/回滚展示或后续处理；来源：`applications/jposMiddleware/system_facts/business-rules.md`、`applications/jposMiddleware/system_facts/common-risks.md`。
- 迁移修复：调度任务按修复范围更新冻结原交易码或构造目标流水 → 写入后做比对或异常处理；来源：`applications/dispatchsvc/system_facts/business-rules.md`、`applications/dispatchsvc/system_facts/common-risks.md`。

## 异常与补偿

- 新老链路分流错误会导致同一兑换需求落错系统，PRD 要写分流条件、兜底和验证样例；来源：`applications/jd-sep/system_facts/common-risks.md`。
- 取消不退库存是业务组能力，取消 PRD 必须写归还/不归还库存，否则会造成库存错回；来源：`applications/jd-sep/system_facts/business-rules.md`、`applications/jd-sep/system_facts/common-risks.md`。
- 活动特殊过期配置格式错误会被拦截，配置类 PRD 必须写格式约束和错误提示；来源：`applications/jposMiddleware/system_facts/business-rules.md`、`applications/jposMiddleware/system_facts/common-risks.md`。
- 迁移消息和活动状态任务需要重试、重复处理和异常结果，不能承诺同步完成；来源：`applications/dispatchsvc/system_facts/business-rules.md`、`applications/dispatchsvc/system_facts/events.md`。
- 伊藤有独立消费豆迁移链路，涉及伊藤、兑换或库存迁移时必须单独自查影响；来源：`applications/dispatchsvc/system_facts/business-rules.md`、`applications/dispatchsvc/system_facts/common-risks.md`。
