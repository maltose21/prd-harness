# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 混合支付取消只看支付状态。 | 积分状态、商品类型或补偿对象漏判，导致可取消结果错误。 | 取消规则里只有支付成功/失败，没有积分操作状态。 | 增加用户授权、商品类型、积分状态、支付状态和补偿结果。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
| 通兑兑换写成立即成功。 | 异步延迟订单没有查询和补偿，用户无法确认结果。 | PRD 没有“处理中/延迟/补偿查询”。 | 增加异步状态、查询入口、补偿和失败提示。 | `applications/point-shop-sep/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 回滚方向写错。 | 消费回滚和收入回滚混淆，可能多退或错扣积分。 | 需求只写“积分回滚”，无原操作类型和计划名。 | 拆消费回滚、收入回滚、计划名回滚，并写操作类型。 | `applications/point-shop-sep-score/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 发放缺幂等。 | 重复请求会重复发积分。 | 发放需求没有去重凭据和重复请求结果。 | 补幂等语义、重复请求处理和对账。 | `applications/point-shop-sep-score/system_facts/common-risks.md` |
| 外部手机号查用户没有授权脱敏。 | 触发隐私风险和外部误查。 | 需求写“通过手机号查用户”，没有授权来源、脱敏和失败提示。 | 增加授权条件、脱敏展示和查询失败处理。 | `applications/point-shop-sep/system_facts/common-risks.md` |
| 新旧活动商品同步不区分来源。 | 同步错误会让新订单域使用错限制。 | 文档只写“同步活动商品”，没有老活动/新限制来源。 | 拆活动同步、活动商品同步、同步范围和失败补偿。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
