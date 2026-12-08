# PRD20 Claim Ledger 实例（可溯源验证）

> 本ledger用PRD20（POP改价返豆）的真实结论验证claim_ledger契约能落地。

## 背景

- **测试PRD**：`docs/training/raw-prds/20-POP提单改价返豆积分扣减.md`
- **核心需求**：POP提单改价后，购物返豆实付金额需扣减236-调价优惠资产
- **验证目标**：证明v0.5契约的13个字段能在真实PRD结论中完整填充

## Claim Ledger

| claim_id | prd_section | claim_text | claim_type | source | source_access_status | source_quote | confidence | risk_tag | human_confirm_required | reasoning_note | counterexample_check | review_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 规则设计 | 购物返豆实返需扣减236-调价优惠负向资产 | fact | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L[R031]` + `docs/training/raw-prds/20-POP提单改价返豆积分扣减.md#需求1` | local_verified | "计算购物返豆商品实返的时候，需要将商家改价扣减部分的资产向减掉；资产项：236-调价优惠（负向资产）" | high | 资损/计算口径 | false | - | - | pass |
| C002 | 规则设计 | 支付完成页预返扣减236，但订单前预返（商详/购物车/结算页）不扣减 | derived_claim | 推导自C001 + `docs/training/raw-prds/20-POP提单改价返豆积分扣减.md#需求2` | local_verified | "商详、购物车、结算页的京豆预返都是订单前预返，不涉及该资产项；订单支付完成的页面...这个环节的京豆预返对应的实付金额需要将236-调价优惠进行扣减计算" | medium | 计算口径/预返分层 | true | 从"实返扣减"规则+PRD明确的"订单前不扣、支付完成页扣"推导出预返分层边界；需PM确认边界准确性。 | 反例：若OCS调价数据计算中获取不到，支付完成页预返能否降级不扣？PRD提到"研发待办---可能存在OCS对应调价的数据正在计算中，担心获取不到"，需PM确认降级策略。 | needs_confirmation |
| C003 | 规则设计 | 青绿积分默认扣减236调价资产 | fact | `docs/training/raw-prds/20-POP提单改价返豆积分扣减.md#需求4` + 业务@刘咏仪确认 | local_verified | "青绿返积分计算的用户实付金额默认将这部分商家调价资产进行扣减；已经和业务@刘咏仪确认" | high | 计算口径/青绿积分 | false | - | - | pass |
| C004 | 规则设计 | 茅台/酒类积分扩展到POP时默认扣减236调价资产 | fact | `docs/training/raw-prds/20-POP提单改价返豆积分扣减.md#需求3` | local_verified | "茅台和酒品类积分的购物返目前还仅限于自营商品...后续如果拓展到了POP商品的话 也默认将这部分商家调价资产进行扣减" | medium | 计算口径/条件生效 | false | - | - | pass |
| C005 | 技术实现 | 236调价资产通过OcsServiceImpl.PRICE_ADJUST常量定义，配置化扣减 | fact | `applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L[R029]` + 代码验证 `OcsServiceImpl.java#L102` | code_verified | "private static final int PRICE_ADJUST = 236;" + checkSubTractOcsType配置化扣减方法 | high | 技术实现 | false | - | - | pass |
| C006 | 上下游影响 | PLUS侧购物2倍/3倍返豆使用大盘基础值，不涉及改造 | fact | `docs/training/raw-prds/20-POP提单改价返豆积分扣减.md#需求1` + 业务@郑云栩@刘钰确认 | local_verified | "PLUS侧购物2倍或3倍返豆的逻辑使用大盘计算的基础值，会有数值影响，但是不涉及改造。已经告知PLUS侧业务@郑云栩和产品@刘钰" | high | 跨域影响 | false | - | - | pass |

## 验证结论

**契约完整性**：6个claim全部填充13个字段，证明v0.5 claim_ledger契约可落地
- **fact型claim**（C001/C003/C004/C005/C006）：source追溯到system_facts/PRD/代码，reasoning_note/counterexample_check留空（符合契约）
- **derived_claim型claim**（C002）：有完整推理链（"从...推导出..."）+ 反例检查（"若OCS获取不到数据，降级策略？"）
- **需人工确认项**：C002标记human_confirm_required=true，对应PRD原文"研发待办"未决问题

**可溯源验证**：
- ✓ C001追溯到business-rules.md#R031 + PRD20需求1
- ✓ C002推理链清晰：C001（实返扣减）+ PRD2需求2（预返分层）→ 预返边界规则
- ✓ C005代码锚点精确：OcsServiceImpl.java#L102 PRICE_ADJUST常量定义
- ✓ C006跨域影响有业务方确认记录（@郑云栩@刘钰）

**风险标签覆盖**：资损、计算口径、预返分层、技术实现、跨域影响、条件生效
