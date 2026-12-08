# 05 决策树

| 决策点 | 判断问题 | 分支 | 输出影响 | 来源 |
|---|---|---|---|---|
| 抵扣树-1：需求是否改变用豆资格 | 是订单结算用豆、SKU 维度规则、站点渠道规则还是仅文案展示？ | 用豆资格/SKU 规则/站点渠道 → 进入抵扣规则树；仅文案 → 不改账本和规则。 | 决定是否召回抵扣规则、核心账本和训练 PRD #09。 | `applications/bean-deduction-rule/system_facts/responsibilities.md`；`docs/training/raw-prds/09-SKU维度抵扣.md` |
| 抵扣树-2：整单还是部分商品可用 | 订单中是否存在部分商品可用、部分商品不可用？ | 全部可用 → 按整单规则校验；部分可用 → 必须按 SKU 写可用范围和拆分；全部不可用 → 返回不可用原因。 | 防止把 SKU 维度需求写成整单总额需求。 | `applications/jingbean-core/system_facts/business-rules.md`；`applications/bean-deduction-rule/system_facts/business-rules.md` |
| 抵扣树-3：费用项是否影响退货/对账 | 抵扣金额是否要参与退款、对账或费用分摊？ | 是 → PRD 必须保留费用项分摊明细；否 → 仍保留试算结果和不可用原因。 | 决定退款和对账字段是否可追溯。 | `applications/bean-deduction-rule/system_facts/business-rules.md`；`applications/bean-deduction-rule/system_facts/common-risks.md` |
| 抵扣树-4：用户余额和专属豆是否足够 | 用户普通京豆、公司/专属豆是否满足启用豆量？ | 足够 → 进入上限计算；不足 → 整体不可用并展示余额不足原因。 | 避免把余额不足误写成规则不可用。 | `applications/bean-deduction-rule/system_facts/business-rules.md` |
| 逆向树-1：是否有原订单/原交易 | 退款、退货、冲正是否能定位原订单、原交易和用户？ | 有 → 查询可退京豆量；无 → 不允许无原单回滚。 | 防重复退豆和退错订单。 | `applications/jifen-soa/system_facts/business-rules.md`；`applications/jifen-soa/system_facts/common-risks.md`；`docs/training/raw-prds/10-逆向退款内容改造.md` |
| 逆向树-2：退的是普通京豆还是营销豆 | 原交易属于普通京豆、营销豆还是混合？ | 普通京豆 → 走通用回滚和账本；营销豆 → 走营销豆异步回滚；混合 → 分开写两条链路。 | 决定过期处理、任务状态和缓存清理方式。 | `applications/jifen-soa/system_facts/capabilities.md`；`applications/marketingbeans/system_facts/capabilities.md` |
| 逆向树-3：原豆是否已过期 | 退款完成时原抵扣京豆仍有效吗？ | 有效 → 可按有效期规则退回；已过期 → 不能简单恢复为可用余额。 | 避免退货绕过过期规则造成资损。 | `applications/marketingbeans/system_facts/business-rules.md`；`docs/training/raw-prds/10-逆向退款内容改造.md`；`docs/training/raw-prds/00-京豆大盘规则-0401.txt` |
| 逆向树-4：消息是否重复或失败 | 回滚消息是否已经处理过，处理结果是否失败？ | 重复 → 幂等跳过；失败 → 进入失败补偿和可见失败状态；成功 → 同步缓存和流水。 | 防重复回滚、防失败误展示。 | `applications/jingbean-binlake/system_facts/business-rules.md`；`applications/jingbean-binlake/system_facts/common-risks.md` |
| POP 树-1：是否为商家京豆接入 | 需求是否涉及 POP 商家账户、计划、发豆、消费、回收或授权？ | 是 → 进入商家京豆链路；否 → 回到普通京豆能力树。 | 防止把 POP 商家后台和普通京豆后台混写。 | `applications/pop-bean/system_facts/responsibilities.md`；`applications/pop-bean-man/system_facts/responsibilities.md` |
| POP 树-2：是否已完成接口授权 | 新接入方是否已有接口申请、授权、调用限制和后台权限？ | 已有 → 可写计划/消费；没有 → 先写授权申请和权限。 | 防止未授权业务直接发豆或扣豆。 | `applications/pop-bean-man/system_facts/business-rules.md` |

## 改动点三档定性闸门（extract 收敛后、design 前强制）

> 每个"要改动"的需求点强制落一档。目的：防过度设计——大量"看起来要开发"的需求，深查代码后发现现状已有能力，配置即可。判"复用/配置"直接跳过 /design 进 /draft；判"要改底层"才走 /design 五段证据链。

| 档位 | 含义 | 后续动作 | 强制附带 |
|------|------|---------|---------|
| **复用** | 现状已有能力直接满足 | 跳过 design，直接进 draft | 指出复用哪个具体能力（ClassName.method + 所在仓） |
| **配置/展示** | 配置项/字段级可解决，无需改逻辑 | 跳过 design，直接进 draft | 指出配置项/字段在哪 |
| **要改底层** | 数据模型/接口/新服务 gap 真实存在 | 走 /design（五段证据链出方案） | 说清 gap 差哪个维度/字段/能力 |

**★深查铁律**：判"要改底层"前，必须查全该枚举/接口/能力的完整清单，不能查到一个不匹配就停。反问：有没有现成的、名字不一样但正好能干这事的能力？京豆是 7 域 24 仓，跨应用常有现成能力（离开单仓视角就漏）。

真实教训锚点：
- **逆向退豆**：浅查到 `rollback`（回滚）→ 判"无退款补偿能力要新建"= 错。京豆有三套逆向语义（回滚=还原原账 / 逆向退豆 reverseChargeback=按有效期补偿新发 / 过期=失效），`reverseChargeback` 正好干"退款退货补偿新发"，正确档位是**复用**。查到 rollback 就停 = 浅判一寸方案全错。
- **三豆池别名**：sep 三豆池别名曾给反过——执行 agent 修正过的真实案例，判档前先核对象方向。
