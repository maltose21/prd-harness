# 京豆域结果质量检查项矩阵

本文件声明京豆（jdbean）域各需求类型激活的必检项；未覆盖的检查项继承 `_fallback/quality-check-matrix.md`。规则提炼自本域 system_facts、决策树、常见坑与训练 PRD，经产品 owner 确认后生效。

## 京豆特有必检项（按需求类型激活）

| 检查项 | 本域通过标准 | 命中问题 | 适用类型 | 来源锚点 |
|---|---|---|---|---|
| 幂等键必检 | 消费写与发放必须声明 SN 幂等键，重复消息不得重复发豆或重复扣回 | 缺 SN 或未说明重复消息去重，会双重发放造成资损 | 消费写/状态流转 | `product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6` |
| 扣减分桶顺序 | 涉及扣减时必须明确普通豆与营销豆的扣减顺序，营销豆需按到期日分桶 | 未说明扣减顺序，会错扣豆种或错扣有效期 | 消费写 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L28` |
| 预返实返口径一致 | 返豆屏蔽必须预返与实返同口径，不得只屏蔽实返漏预返 | 只屏蔽实返，前台展示可返但实际不发，用户预期不一致 | 决策/展示聚合 | `product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6` |
| 发豆台账必记 | 订单发豆必须写订单台账与 ACF 台账，退款逆向也必须写台账 | 漏台账则发豆不可追溯、财务无法对账 | 状态流转 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L11` |
| 资损保守默认 | 决策屏蔽遇取空或不确定时必须保守不发，误发不可逆 | 取空按放行处理会误发京豆造成资损 | 决策 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L46` |
| 业务线拆分不漏 | 返豆屏蔽必须拆全业务线，不得遗漏黔货出山与购物送豆 | 漏业务线则命中屏蔽的线照发，跨线口径不一致 | 决策 | `product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L13` |

```yaml
quality_checks_override:
  force_required:
    - check: 三流/风控
      for_types: [state-machine, decision]
      reason: 京豆涉及资产发放与扣减，资损场景必须有兜底
    - check: 决策逻辑
      for_types: [decision]
      reason: 返豆屏蔽与发放准入必须校验判断分支与保守默认
    - check: 流程图
      for_types: [state-machine, decision]
      reason: 发放与退豆状态流转必须有流程图说明分支
    - check: 范围准确、无遗漏
      for_types: [config, data, state-machine, interaction, decision]
      reason: 通用必检，返豆业务线拆分不得漏线
    - check: 来源标注
      for_types: [data, decision]
      reason: 京豆规则必须可追溯到 system_facts 或代码锚点
active_rules:
  - rule_text: 返豆屏蔽必须预返实返同口径，不得只屏蔽实返漏预返
    check: 预返实返口径一致
    for_types: [decision, data]
    impact_keywords: [预返实返一致, 京豆发放]
    source_anchor: product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6
    approved_by: cuizhaoming1
    status: approved
  - rule_text: 消费写与发放必须声明 SN 幂等键，重复消息不得重复发豆或重复扣回
    check: 幂等键必检
    for_types: [state-machine, decision]
    impact_keywords: [SN幂等, 重复发放, 双重扣减]
    source_anchor: product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6
    approved_by: cuizhaoming1
    status: approved
  - rule_text: 订单发豆与退款逆向必须写发豆台账与 ACF 台账，保证可追溯与对账
    check: 发豆台账必记
    for_types: [state-machine]
    impact_keywords: [发豆台账, ACF台账, 逆向扣回]
    source_anchor: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L11
    approved_by: cuizhaoming1
    status: approved
  - rule_text: 决策屏蔽遇取空或不确定时必须保守不发，防止误发不可逆资损
    check: 资损保守默认
    for_types: [decision]
    impact_keywords: [资损, 京豆发放, 京豆扣减]
    source_anchor: applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L46
    approved_by: cuizhaoming1
    status: approved
```
