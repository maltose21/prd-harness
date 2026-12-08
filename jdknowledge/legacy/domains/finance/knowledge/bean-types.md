# 豆种区分：普通豆 vs 营销豆（核心京豆领域知识）

> **京豆双体系硬规则**：普通豆与营销豆是**两套不同的产品规则体系**，有效期/分桶/过期/退款口径完全不同，涉及余额/发放/消费/退豆时**禁止混写**（CLAUDE.md 规则#4）。
> **关键事实**：二者在**代码层同库记账**（marketingbeans 统一台账），但**产品规则上必须分别对待**——同库 ≠ 同规则。
> 来源：迁移自原 core 层 global.md（系统定位/历史事实已并入 applications/_overview.md）+ 原 modules 层 global.md（产品验证已并入 applications/jifen-soa/knowledge/product-cognition.md）。代码真相以 applications/<repo> 为准。

## 一句话区分

- **普通豆**：发放时不配自定义有效期、但 end_time 被设为发放次年底（getNextYear，次年 12-31 过期）的京豆；2026-01-01 前发放的存量。**已停止新发放，只有存量在消耗**。[from:applications/jifen-soa/knowledge/product-cognition.md｜PM口述 2026-06-05 + 代码验证]
- **营销豆（MarketingBeans）**：有自定义有效期的京豆，有效期=发放日+豆池配置天数。**2026-01-01 后所有新发放都是营销豆**（当前唯一新发类型）。[from:applications/_overview.md｜PM口述 2026-06-05]
- **POP京豆**：POP 商家出资购买后发放给用户的京豆（商家需先充值账户，从账户余额扣减发放）。台账在 pop-bean，区别于上面两类。[from:applications/_overview.md]

## 差异矩阵（产品规则层）

| 环节 | 普通豆 | 营销豆 |
|------|--------|--------|
| **新发放** | 已停发（仅存量消耗） | 当前唯一新发类型 |
| **有效期** | 发放即定 end_time=次年底（getNextYear），次年 12-31 过期 | 发放日 + 豆池配置天数（精确到当天最后一秒），不同批次有效期可能不同 |
| **过期机制** | 年度 **FIFO 聚合**（上年结余 − 当年消费 = 今年应过期），非“豆固有 12/31 过期” | 按到期日分桶，分桶余额单向清零 |
| **分桶** | 不分桶（聚合余额） | 按过期年份分 5 桶（marketingBalance0-4，calcYearIndex = 过期年份 % 5） |
| **退款补发口径** | 退款时**转营销豆**按原有效期（2026 起；旧规则 90 天已废） | 按原有效期发回（不重算；降级/找不到原流水时发 180 天） |

> [from:domains/finance/knowledge/cross-app-rules.md §五 豆种差异路径｜对照核对]

## 有效期与过期的精确事实（代码真相，来自 core）

- **普通豆有效期**：发放即定 end_time = 次年底（getNextYear）；年底过期走 FIFO 聚合（上年结余 − 当年消费 = 今年应过期）。[from:applications/marketingbeans/knowledge/business-rules.md BR-BAL-011｜代码验证 JposExpireCalculateServiceByAccountImpl:1070]
- **营销豆有效期**：发放日 + 豆池配置天数（精确到当天最后一秒）。[from:BR-INC-008｜代码验证 IncomeServiceImpl]
- **营销豆分桶**：余额按“过期年份 % 5”分 5 桶存储（marketingBalance0-4），避免每次查余额扫描批次表；当年营销豆 = calcYearIndex(当前年)桶，跨年 = (index+1)%5 桶。[from:BR-BAL-008/009｜代码验证 AbstractService.calcYearIndex]
- **用户可见余额** = 普通豆余额 + 当年营销豆余额 + 跨年营销豆余额（合计数）。[from:BR-BAL-001｜代码验证 BalanceServiceImpl]

## 同库统一台账（关键：代码层同库，产品层区分）

- marketingbeans 是**普通豆 + 营销豆同库的统一用户台账**（CustomerAccount = 普通豆余额，MarketingBean = 营销豆批次），承载两类豆的发放、消费扣减、过期、退款回补——**非“仅营销豆专项台账”**。[from:applications/marketingbeans/knowledge/business-rules.md｜代码验证 BR-BAL-004]
- jifen-soa 为对外 SOA 引擎，通过 JSF **直调**写账（非 MQ 同步）。[from:BR-BAL-004]
- **产品规则上必须分别对待**：两类豆的有效期/分桶/过期/退款口径不同，但不是物理隔离的两套库。去重/冲突比对须**同豆种**才算同条。[from:domains/finance/knowledge/cross-app-rules.md XM-4]

## 关键历史决策

- **普通豆停发（2026-01-01）**：2026-01-01 起普通京豆停止新发放，所有新发放均为营销豆。存量普通豆退款时转营销豆（**新规则按原有效期；旧规则=90天，已废**）。[from:applications/jifen-soa/knowledge/product-cognition.md 关键历史决策｜PM口述 2026-06-05]
- **代码层说明（不可证伪）**：代码层普通豆发放入口仍存在（普通豆豆池发豆 endTime=次年底；营销豆超条数上限切关联普通豆豆池；旧版退单达阈值发普通豆）。“2026 起普通豆停发”属**运行时业务策略**，代码静态层不可证伪。⚠️[需PM确认停发是配置开关还是流程约束]。[from:applications/_overview.md 关键历史决策｜代码验证]
- **统一台账动机**：marketingbeans 承载普通豆+营销豆同库记账，jifen-soa 通过 JSF 直调写账。⚠️[需PM补充:为什么两类豆同库]。[from:applications/_overview.md]

## 消费分摊中的豆种顺序（来自 core/consume）

> 消费扣减时两类豆有固定分摊优先级，写消费/退豆 PRD 必须对齐。

- **默认 3 层分摊** = 当年营销豆 → 明年营销豆 → 普通豆；仅当「年底过期停止开关为关 且 交易日命中年底特定日期列表」时，在“明年营销豆”之前插入一层“年底将过期普通豆”。[from:applications/marketingbeans/knowledge/business-rules.md BR-CSM-008｜代码验证 ConsumeCalcServiceImpl:42]
- **营销豆批次扣减排序**：endTime（到期日早先扣）→ balance → createTime。[from:BR-CSM-007｜代码验证 AbstractConsumeService:174-175]

## 使用提醒

涉及余额/发放/消费/退豆/过期的需求，先确认当前需求涉及哪类豆种，加载对应差异，**不能混写**。退款补发等逆向场景还需过 reverse-semantics.md 的 CN5 三条逆向语义辨别闸。
