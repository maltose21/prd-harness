# 证据与置信度规则

## 来源优先级

1. 源码事实：P2 从 `~/jd-repos/<仓>` 重提的 `system_facts`。
2. PM 已确认事实：评审纪要、终版 PRD、明确反馈。
3. 训练 PRD 原文：只能作为样例和候选事实，需标注来源。
4. 历史类比：只能辅助写作策略，不能当业务结论。
5. AI 推断：必须标注可修改，不得冒充事实。

## 标注规则

- 能证明来源才写确定性结论。
- 缺源码、缺 PM 确认、缺训练原文时，只能写 `[需确认]`。
- 涉及 `asset` 或 `asset-shop` 且源码未到时，写 `BLOCKED`。
- 编码、公式、字段、状态、枚举必须有源码事实或 PM 明确材料。

## Claim Ledger 与 process/ 证据契约

- 现行正文以 `product-prd-framework/06_prd_templates/prd-by-type.md` 为准，不强制在 `draft/` 或 `deliver/` 正文设置 `Claim Ledger`、`claim_id` 或来源标注。需要 Claim Ledger 的项目事实留在本需求 `process/` 的来源与决策记录中。
- 哪些要留证：影响方案设计、技术实现、风险判断或验收口径的关键结论都要能在 `process/` 溯源，尤其是 feeCode、接口、字段、主体、账户、金额、计费、退款、结算、对账、发票、上下游职责/依赖、正向/逆向/异常/补偿规则，以及需要人工确认或存在推导的结论。
- 怎么留证：通过现行流程的查找记录、逐字摘录、真人问答和决策记录绑定需求编号、来源与正文落点。项目确需 Claim Ledger 时，每条至少写清 `claim_id`、结论原文、类型、来源、置信度和是否需人工确认；`derived_claim` 必须补 `reasoning_note` 和 `counterexample_check`，无可信来源不得写成事实。
- 评审怎么用：`skills/jdbean-prd-reviewer/SKILL.md` 是现行评审契约，按 `process/` 证据逐项核对 `input_quote`、`basis`、正文落点和开放项；不得仅因正文缺少 Claim Ledger 或 `claim_id` 退回。
- `06_prd_templates/main_prd_template.md` 中的 Ledger 仅保留为历史格式示例。`hooks/validate-prd-source-coverage.sh` 是旧正文 Ledger 专项校验，未接入现行 `verify-all.sh`，不能作为现行正文的必备章节门禁。

## 不可信来源

- `legacy/` 中的旧业务规则正文不能作为新库事实。
- 卡中台示例不能作为京豆业务事实。
- 旧 README、旧 CLAUDE、旧 pack 索引只能作为历史迁移参考。

## 稳定ID与新鲜度机制

- ID格式：业务规则使用 `[应用-R<NNN>]`，同一应用从 R001 递增；枚举值使用 `[E<NNN>]`，ID 不复用，删除规则时标 `[已废弃]`。
- freshness格式：源码或资料复核日期统一写 `last_verified:YYYY-MM-DD`，当前试点统一为 `last_verified:2026-09-06`。
- 跨文档引用：引用稳定业务规则或枚举值时写稳定ID，不写易腐行号；必要时保留代码锚点作为辅助定位。
- 过期复查：规则超过3个月未复核时执行 `/tmp/check_freshness.sh`，按输出逐条回源验证后更新 `last_verified`。
- 机制边界：稳定ID和新鲜度是代码锚点的补充，不替代 `ClassName.method`、字段名、枚举名等现有来源锚点。

## 训练集/测试集隔离

- `docs/training/DATASET-SPLIT.md` 是训练集/测试集的唯一划分入口，两个集合必须互斥，同一 PRD 不得同时出现在两边。
- 训练集只用于建 knowledge，包括 domain pack、decision tree、Golden Case、写作规则、Reviewer 对照和知识补料。
- 测试集只用于评测，永不进入 knowledge，不得作为规则来源、Golden Case 输入、候选样例或“走通样本”。
- 新建或更新 Golden Case 前，必须先确认输入 PRD 位于 `DATASET-SPLIT.md` 的训练集清单内；不在训练集时必须换样本或标记待重做。
- 回归评测、泛化验证和 Golden Case 外部测试只能使用测试集 PRD；发现测试集 PRD 已被 knowledge 引用时，先清理引用再评测。
