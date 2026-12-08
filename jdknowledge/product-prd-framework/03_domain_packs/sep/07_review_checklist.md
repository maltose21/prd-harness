# 07 Review Checklist

| 检查项 | 阻塞级别 | 通过标准 | 来源 |
|---|---|---|---|
| 账本边界 | Blocker | PRD 没有把 sep 写成京豆 SoT；涉及余额、发扣退、账本流水时已路由 finance 核实。 | `applications/jd-sep/system_facts/responsibilities.md`；`applications/jposMiddleware/system_facts/responsibilities.md` |
| 新老链路 | Blocker | 兑换、限制、取消需求写清老链路、新链路、两者协作和兜底条件。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/capabilities.md` |
| 取消后果 | Blocker | 取消条件、库存归还/不归还、积分/优惠券/物流后续处理和用户可见结果完整。 | `applications/jd-sep/system_facts/business-rules.md`；`applications/jd-sep/system_facts/common-risks.md` |
| 中间层查询条件 | Major | 渠道、积分类型、规则表达式、普通豆过期、订单+用户+商品维度均按需求补齐。 | `applications/jposMiddleware/system_facts/business-rules.md`；`applications/jposMiddleware/system_facts/common-risks.md` |
| 迁移调度 | Major | 迁移消息、定时任务、重试、字段映射、比对结果和异常码有清晰说明。 | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/data-model.md` |
| 伊藤自查 | Major | 涉及兑换、库存、迁移或消费豆业务线时，明确是否影响伊藤；影响则单独写链路。 | `applications/dispatchsvc/system_facts/business-rules.md`；`applications/dispatchsvc/system_facts/common-risks.md` |
| 训练样例对照 | Major | 商城/京豆能力上收口对照 #04，明确哪些是 sep 消费方，哪些应进入 finance。 | `docs/training/raw-prds/04-京豆能力向上收口.md` |
