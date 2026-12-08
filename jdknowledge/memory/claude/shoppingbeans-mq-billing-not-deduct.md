---
name: shoppingbeans-mq-billing-not-deduct
description: "购物返豆退款完成MQ在京豆侧只负责推计费,不触发扣豆;扣豆由退款侧(聚宝盆)调用驱动——代码里的MQ→任务→扣豆链不是需求主链"
metadata: 
  node_type: memory
  type: project
  originSessionId: d5568e14-4a6c-45bb-8c44-d561b33bfd2d
  modified: 2026-09-22T03:11:02.414Z
---

# 购物返豆：退款 MQ 只推计费，扣豆是退款侧调用驱动

**事实**（PRD-2026-011 v4，PM 2026-09-22 定正 + 源码核实）：

- 退款完成消息（MQ）在京豆侧的用途 = **推计费**（POP 商家推 jingbean_billing 计费消息供财务对账），**不触发扣豆**。
- **扣豆由退款侧（聚宝盆）调用驱动**：聚宝盆调 `queryTotalAwardJingBeans(pin,orderId,type)`（type=1 SKU维度/2 订单维度）拿应退豆数后执行真正退豆。该接口不感知退款来源类型。
- 代码里确实存在 MQ→RefundMqTask→RefundTaskWorkService（按件公式生成扣豆任务）→台账→计费的链路，但这条是京豆侧**内部记账链**，不是"MQ 触发扣豆"的需求主链。早期 PRD-011 v1-v3 三次都把这条链当成扣豆主链写反了（相关教训见 [[prd-confirm-system-role-before-scope]]）。
- 本期（退款不退货）scope：MQ 新增识别 `fromSource=31`，按实际退款数量 n（沿用 skuNum 字段，不新增）推计费；扣豆与查应退豆接口不改。

**关键源码锚点**（~/jd-repos/admin.shoppingbeans.jd.local）：
- OrderRefundMqListenerImpl：入口落 RefundMqTask，只解析 backId/orderId/skuId/skuNum，无 fromSource 字段，按 businessType 过滤（现状消费 1、2、18、19）。
- RefundTaskWorkServiceImpl:522 按件公式（发放豆数÷发放件数×退货件数）生成扣豆任务——内部记账链。
- RefundAccountTaskWorkServiceImpl.handleTask：写台账 + POP 商家推 jingbean_billing（productType=POP 才推）。
- RefundJingBeanJsfFacadeServiceImpl.queryTotalAwardJingBeans：聚宝盆查应退豆入口。

**How to apply**：写购物返豆退款相关 PRD 时，先分清两条路——MQ 计费旁路 vs 退款侧调用的扣豆链路；别把内部记账链当扣豆主链。
