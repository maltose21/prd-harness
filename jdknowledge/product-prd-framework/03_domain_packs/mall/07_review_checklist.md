# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 域归属 | Blocker | 新兑换订单、通兑、外部积分、积分操作和统计留在 mall；普通京豆账本、老后台或库存本体转出。 | `applications/fin-point-mall/system_facts/responsibilities.md`；`applications/point-shop-sep/system_facts/responsibilities.md`；`applications/point-shop-sep-score/system_facts/responsibilities.md` |
| 兑换取消 | Blocker | 有可取消校验、授权校验、混合支付条件、补偿对象和订单日志。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
| 积分写入 | Blocker | 发放、消费、消费回滚、收入回滚、计划名回滚逐项拆开，并写幂等和风控。 | `applications/point-shop-sep-score/system_facts/business-rules.md` |
| 外部接入 | Blocker | 写清外部接入方、查询、发放/消费、交易记录、兑换、隐私授权和供应商结果。 | `docs/training/raw-prds/02-联调需求登记ET.md`；`applications/point-shop-sep/system_facts/capabilities.md` |
| 异步补偿 | Major | 通兑延迟订单、兑换处理中、失败补偿和查询入口完整。 | `applications/point-shop-sep/system_facts/common-risks.md` |
| 新旧同步 | Major | 老活动、活动商品同步到新域时，明确同步来源、范围、失败重试和限制数据校验。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
| 统计展示 | Major | 积分变化统计写明用户/计划/商品维度、数据源、刷新时效和空态。 | `applications/point-shop-sep-score/system_facts/capabilities.md`；`applications/point-shop-sep-score/system_facts/data-model.md` |
| 训练样例对照 | Major | 外部接入对照 #02，兑换权益边界对照 #00；测试集 PRD 不作为训练对照。 | `docs/training/raw-prds/02-联调需求登记ET.md`；`docs/training/raw-prds/00-京豆大盘规则-0401.txt` |
