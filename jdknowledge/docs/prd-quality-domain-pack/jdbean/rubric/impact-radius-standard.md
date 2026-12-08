# 京豆域语义影响半径覆盖

本文件声明京豆（jdbean）域的影响半径覆盖规则；未命中的问题继承 `_fallback/impact-radius-standard.md` 通用标准。

判定依据：京豆是人民币计价的平台营销资产，发出去即真实成本，误发/多发不可逆（用户已消费无法追回）。因此京豆域的影响半径判定比通用标准更严：凡触及发放、扣减、幂等、资损的问题一律上抬。

```yaml
impact_overrides:
  force_critical:
    keywords: [京豆发放, 京豆扣减, 资损, SN幂等, 营销豆分桶, 退豆回滚, 重复发放, 双重扣减]
    reason: 京豆真金白银，误发/多发/重复扣不可逆，任何遗漏或逻辑错都是致命影响
  force_major:
    keywords: [发豆台账, ACF台账, 预返实返一致, 黔货出山, 结算币种, 有效期, 豆池验资, 逆向扣回]
    reason: 影响对账一致、跨业务线口径或核心数据，至少重要影响
```

## 本域影响半径判定口径

| 级别 | 本域判定口径 | 来源锚点 |
|---|---|---|
| critical | 命中京豆发放或扣减逻辑错误时，必须判致命：发豆金额、比例、京豆人民币比率算错会全局多发或少发。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L28` |
| critical | 缺 SN 幂等键或重复消息去重缺失时，必须判致命：订单完成/退款 MQ 重复消费会重复发豆或重复扣回。 | `product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6` |
| critical | 预返展示可返但实返不发（或反之）时，必须判致命：屏蔽只做一侧会让用户预期与实际发放不一致，直接引发投诉与资损争议。 | `product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6` |
| major | 发豆写账缺发豆台账或 ACF 台账时，判重要：发豆不可追溯、财务无法对账。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L11` |
| major | POP 改价后返豆实付金额未扣减 236 调价资产时，判重要：会按原实付多返京豆造成资损。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L45` |
| major | 返豆业务线拆分漏线（如漏黔货出山、购物送豆）时，判重要：命中屏蔽的线照发，跨业务线口径不一致。 | `product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L13` |
| normal | 支付完成页预返与订单前预返的实付口径差异未说明时，判一般：影响支付完成页这一支线的展示准确性。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L46` |
