# 06 PRD 写作铁律

| 规则 | 为什么重要 | 错误示例类型 | 来源 |
|---|---|---|---|
| 写兑换取消必须同时写用户可取消、授权、混合支付和补偿对象。 | 新订单取消不只看订单状态，混合支付还涉及积分、支付、商品类型等条件。 | “用户可取消订单”但不写授权、积分状态、支付状态和库存/优惠券补偿。 | `applications/fin-point-mall/system_facts/business-rules.md`；`applications/fin-point-mall/system_facts/common-risks.md` |
| 写外部积分接入必须把查询、发放/消费、交易记录、兑换四类能力拆开。 | 联调登记中外部积分体系需要成套能力，不是单个接口。 | “接入积分体系”但没有余额、流水、兑换记录和操作结果。 | `docs/training/raw-prds/02-联调需求登记ET.md`；`applications/point-shop-sep/system_facts/capabilities.md` |
| 写积分回滚必须区分消费回滚、收入回滚和计划名回滚。 | 回滚方向和关键维度不同，写错会资损。 | “回滚积分”但不写原操作类型、计划名和业务类型。 | `applications/point-shop-sep-score/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 写发放或收入类需求必须提供幂等语义。 | 发放缺幂等键会重复发积分。 | “发放积分成功即可”但没有去重口径。 | `applications/point-shop-sep-score/system_facts/business-rules.md`；`applications/point-shop-sep-score/system_facts/common-risks.md` |
| 写通兑兑换必须写异步延迟订单、查询和补偿。 | 通兑兑换存在异步操作和延迟订单处理。 | “兑换后立即成功”但没有处理中、延迟和补偿。 | `applications/point-shop-sep/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 写手机号查用户必须写授权、脱敏和失败提示。 | 外部手机号查询涉及隐私授权。 | “按手机号查用户”但没有授权来源和展示脱敏。 | `applications/point-shop-sep/system_facts/business-rules.md`；`applications/point-shop-sep/system_facts/common-risks.md` |
| 写兑换高峰必须写限流、降级和用户提示。 | 新兑换链路有限流检查，高峰需求若不写会造成体验和客诉风险。 | “大促兑换正常支持”但没有限流提示和重试建议。 | `applications/fin-point-mall/system_facts/common-risks.md` |
| 写 PRD 时必须参考本域 Golden Case，先学习其需求分析深度、影响面完整性和风险识别充分性。 | Golden Case 是让 AI 输出稳定收敛的对照锚点；只读规则容易漏掉真实 PRD 的链路、异常和待确认写法。 | 只写“支持联调接入”，但没有对照案例拆调用方、接口/方法、QPS、联调/上线时间、责任人和跨域边界。 | `product-prd-framework/03_domain_packs/mall/08_golden_cases_index.md`；`product-prd-framework/05_golden_cases/GC-MALL-001/` |
