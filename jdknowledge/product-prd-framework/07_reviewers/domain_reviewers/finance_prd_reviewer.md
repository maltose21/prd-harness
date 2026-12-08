# finance 域 PRD Reviewer

本 Reviewer 用于审查京豆核心账户、发扣退查、营销豆、POP 商家京豆、抵扣规则、运营后台和余额同步类 PRD。规则来源为 P3 finance 域包和训练 PRD，不引用 `legacy/`。

## 必读来源

- `product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md`
- `product-prd-framework/03_domain_packs/finance/05_decision_trees.md`
- `product-prd-framework/03_domain_packs/finance/06_prd_writing_rules.md`
- `product-prd-framework/03_domain_packs/finance/07_review_checklist.md`
- `product-prd-framework/03_domain_packs/finance/09_common_mistakes.md`
- `product-prd-framework/03_domain_packs/finance/10_system_fact_links.md`
- `capability-map/capability-index.yaml`
- `docs/training/raw-prds/09-SKU维度抵扣.md`
- `docs/training/raw-prds/10-逆向退款内容改造.md`
- `docs/training/raw-prds/15-用豆SKU维度黑名单.md`
- `docs/training/raw-prds/20-POP提单改价返豆积分扣减.md`

## 先判是否属于 finance

属于 finance：

- 普通京豆账户、余额、流水、发放、扣减、强扣、回滚、查询。
- 营销豆消费、退款/退货回滚、过期、异步任务和余额缓存。
- 京豆抵扣规则、试算、SKU 和费用项拆分。
- POP 商家京豆发放、消费、回收、授权和计划任务。
- 京豆运营后台活动、规则、过期配置、权限和操作记录。

不属于 finance 主域：

- 积分商城兑换订单、库存、物流、优惠券补偿：转 mall 或 sep。
- 豆池预算、财务同步、业务账户预算：转 budget。
- 纯任务回刷、过期调度、统计回跑：jobs 为主，finance 只审账本影响。
- `asset`、`asset-shop` plus 回滚流水：源头标 `BLOCKED`，只审京豆侧可证影响。

## 阻塞问题

出现任一项，结论为“不可进入评审”：

- 域归属错误：把兑换订单、豆池预算、任务回刷主责误写成 finance 主域。
- 动作未拆：发放、扣减、强扣、回滚、查询、展示、配置保存没有逐项列出。
- 写账字段不足：用户、业务、活动或计划、原交易、豆量、原因、幂等语义、对账口径缺任一关键项。
- 回滚无原交易：退款、退货、冲正、回滚没有原订单、原交易、可回滚数量和回滚原因。
- 普通京豆和营销豆混写：没有区分普通京豆、营销豆、混合交易和过期处理。
- 抵扣不拆 SKU 和费用项：只写整单可用豆、总抵扣额或总退款额。
- 异步写成同步：营销豆回滚、任务、消息、缓存同步被写成提交后立即生效。
- plus 资产侧编造：涉及 `asset`、`asset-shop`，却把任务入口、字段、页面或调用链写成已确认。

## 重要问题

- 后台配置缺权限、审核/确认、操作留痕、生效范围和历史活动影响。
- 余额或流水展示缺数据源、刷新时效、空态、可查周期和异常提示。
- 逆向需求缺过期判断：未说明原豆仍有效、已过期、部分过期时怎么处理。
- 任务链路缺处理中、失败、重复消息、重试、最终一致性和人工补偿。
- 跨模块链路缺主辅：没有把 `jifen-soa`、`jingbean-core`、`marketingbeans`、`jingbean-binlake` 的职责拆清。
- POP 商家京豆缺授权、商家账户、计划、调用限制和逻辑停用规则。

## 一般建议

- 逆向类 PRD 先写“原交易 → 可回滚范围 → 回滚动作 → 余额/流水结果 → 补偿和对账”。
- 抵扣类 PRD 先写“站点/渠道 → 用户 → SKU → 费用项 → 上限 → 不可用原因 → 分摊明细”。
- 后台配置类 PRD 先写“谁能改 → 改什么 → 何时生效 → 谁能看 → 如何追溯”。
- 展示类 PRD 先写“展示对象 → 数据源 → 刷新时效 → 空态 → 异常态 → 导出范围”。

## 训练 PRD 对照

- 抵扣和 SKU 拆分：对照 `09-SKU维度抵扣.md`、`15-用豆SKU维度黑名单.md`。
- 逆向退款和过期：对照 `10-逆向退款内容改造.md`。
- POP 改价影响返豆和积分扣减：对照 `20-POP提单改价返豆积分扣减.md`。
- plus 黑名单类配置只能作为需求形态参考，不能替代 `asset`、`asset-shop` 源码事实。

## 可能被打回的问题

- 这次回滚对应的原交易是什么，是否能查到可回滚数量？
- 普通京豆、营销豆、混合交易是否分开处理？
- 回滚后的豆已过期怎么办，是否会恢复成可用余额？
- 重复任务、部分失败、重跑成功、重跑失败如何处理？
- 余额、流水、缓存、统计展示的时效是否一致？不一致时给用户什么口径？
- 涉及 plus 资产侧时，哪些结论只是阻塞记录，哪些是京豆侧已确认影响？

## 输出格式

```markdown
## 阻塞问题
- [F-B1] <finance 规则缺口>｜影响：<资损/越界/不可开工>｜修正：<必须补什么>｜来源：<域包或 system facts>

## 重要问题
- [F-M1] <问题>｜影响：<风险>｜修正：<建议>

## 一般建议
- [F-S1] <建议>｜收益：<提升点>

## 可能被打回的问题
- <评审会上最可能追问的一句话>

## 是否可进入评审
- 结论：可进入 / 改后进入 / 不可进入
- 理由：<一句话>
```

## 进入评审门槛

- finance 主域或辅助域选择正确。
- 每个写账动作都能定位原交易、用户、业务、豆量、原因、幂等和对账。
- 逆向、过期、异步任务、缓存同步均有失败和补偿口径。
- `asset`、`asset-shop` 源码缺口没有被包装成事实。
