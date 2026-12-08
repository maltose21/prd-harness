# 京豆域复杂度与需求类型覆盖

本文件辅助主 judge 判定京豆（jdbean）域需求的复杂度画像与需求类型；未命中时继承 `_fallback/complexity-rules.md`。本文件只做画像，不从 PRD 正文反推生成过程。

判定依据：京豆涉及资产发放、扣减、有效期、跨业务线口径，任一都牵动资金安全与对账，默认不应被判为简单需求。

```yaml
domain_overrides:
  force_complex:
    - keywords: [京豆发放, 京豆扣减, 退豆回滚, 有效期变更, 营销豆分桶]
      reason: 触及资产读写与生命周期，必须按复杂需求评估三流与幂等
    - keywords: [预返实返分层, 多倍返, 跨会员等级, 结算币种屏蔽]
      reason: 跨链路或跨业务线口径，计算与展示需分层，按复杂评估
  force_medium:
    - keywords: [返豆黑名单, 场景屏蔽, 站点白名单]
      reason: 后台配置治理类，涉及生效与停用，至少中等复杂度
```

## 本域复杂度判定口径

| 判定 | 本域口径 | 来源锚点 |
|---|---|---|
| complex | 需求涉及京豆发放或扣减写入时，必须按复杂评估：需覆盖幂等、台账、补偿。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L28` |
| complex | 需求涉及预返与实返两条链路时，必须按复杂评估：两侧口径要求一致且需分层说明。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L46` |
| medium | 需求只做返豆黑名单或场景屏蔽后台配置时，判中等：需说明生效、停用与来源并集。 | `product-prd-framework/03_domain_packs/shoppingbeans/05_decision_trees.md#L5` |

## 本域需求类型判定口径

| 类型 | 本域口径 | 来源锚点 |
|---|---|---|
| decision | 返豆屏蔽、发放准入、多倍返命中判定属决策型：重点校验判断分支与保守默认。 | `product-prd-framework/03_domain_packs/shoppingbeans/05_decision_trees.md#L5` |
| state-machine | 退豆、逆向扣回、订单完成发豆属状态流转型：重点校验状态枚举与补偿终态。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L11` |
| data | 返豆预返展示、余额台账查询属展示聚合型：重点校验字段来源与降级兜底。 | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L28` |
