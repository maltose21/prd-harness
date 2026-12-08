# 09 常见错误

| 错误 | 破坏后果 | 如何发现 | 如何修正 | 来源 |
|---|---|---|---|---|
| 把 sep 写成京豆账本持有方。 | PRD 会把余额、发扣退和账本流水规则写错系统。 | 文档出现“商城生成京豆账本”“商城决定京豆有效期”。 | 改成“sep 调用/适配京豆或积分能力”，账本规则转 finance。 | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jposMiddleware/system_facts/responsibilities.md` |
| 不写新老链路分流。 | 需求可能落到错误系统，新旧订单行为不一致。 | 兑换 PRD 只有“提交/取消”，没有老链路、新链路或协作说明。 | 增加分流条件、兜底、影响范围和验证样例。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/common-risks.md` |
| 取消兑换默认退库存。 | 特殊业务组取消不退库存会被错误归还，造成库存账不一致。 | PRD 写“取消成功后库存恢复”，没有业务组例外。 | 按业务组写库存归还/不归还，并写用户可见结果。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/common-risks.md` |
| 非京豆积分按京豆规则回滚。 | 非京豆积分链路可能走不同会员积分系统，直接套京豆会退错。 | PRD 只写“退京豆/积分”，没有积分类型。 | 先写积分类型和下游能力，再写 sep 的消费方动作。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/business-rules.md` |
| 逆向可退量查询缺订单、用户或商品维度。 | 查不出正确可退数量，退款或展示结果错误。 | PRD 只有订单号，没有用户和商品维度。 | 补齐订单、用户、商品和查询失败提示。 | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` |
| 迁移修复不写字段映射和比对。 | 迁移后流水无法对账，动态更新范围错误会放大影响。 | PRD 只写“修复历史数据”，没有映射、范围、比对和回滚。 | 增加字段映射、数据范围、重试、比对阈值和异常处理。 | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` |
| 忽略伊藤独立迁移链路。 | 伊藤迁移或兑换相关需求可能漏掉单独处理路径。 | PRD 写“全部业务线统一迁移/统一处理”。 | 增加伊藤自查结论，影响时单独写链路和验收。 | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` |
