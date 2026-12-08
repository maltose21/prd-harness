# 京豆域来源提炼规则

本文件汇总 jdbean 域评估规则的来源依据，供 owner 复核与后续维护。规则按主题归纳，每条可追溯到真实文件锚点。rubric/ 三件套是这些规则的结构化落地。

## 一、发放与扣减（资损核心）

- **预返计算链路**：购物车/商详预返先算大盘返豆，再并行 PLUS/品牌/多倍返扩展点；降级时返 0 豆和空明细。来源：`applications/admin.shoppingbeans.jd.local/system_facts/business-rules.md#L28`（R014）。
- **多倍返预返**：受开关控制，命中大盘商品标黑名单不计算，按当前时间查有效活动规则乘购买数量。来源：`business-rules.md#L29`（R015）。
- **236 调价资产扣减**：POP 改价后返豆实付金额必须扣减 236-调价优惠（负向资产），拆到商品行。来源：`business-rules.md#L45`（R031）。

## 二、预返实返分层

- **支付完成页 vs 订单前预返**：支付完成页预返扣减 236，订单前预返（商详/购物车/结算页）不扣。来源：`business-rules.md#L46`（R032）。
- **只屏蔽实返漏预返是典型坑**：屏蔽必须预返实返同口径，否则前台展示可返但实际不发。来源：`product-prd-framework/03_domain_packs/shoppingbeans/09_common_mistakes.md#L6`。

## 三、台账与逆向

- **发豆写双台账**：订单发豆写订单台账 + ACF 台账；退款逆向也必须写台账，不是只扣回。来源：`business-rules.md#L11`（R005）。

## 四、业务线拆分

- **返豆先拆业务线**：Plus、大盘、黔货出山分开计算，青绿/酒类走积分。返豆屏蔽拆分不得漏黔货出山、购物送豆。来源：`product-prd-framework/03_domain_packs/shoppingbeans/05_decision_trees.md#L5`；`09_common_mistakes.md#L13`。

## 五、评审维度（来自 jdbean-prd-reviewer）

- D0-D8 独立反向验证；D7 按需求类型（决策/状态流转/消费写/展示聚合）动态调整严重度；含"退/回滚/退豆"必做 CN5 逆向语义辨别。来源：`~/.claude/skills/jdbean-prd-reviewer/SKILL.md`。

> 注：本文件由 AI 从项目真实资产提炼归纳，非逐条人工撰写；owner 确认见 `owner-confirmation.md`。builder 初版为逐行机械复制，已重写为主题化摘要。
