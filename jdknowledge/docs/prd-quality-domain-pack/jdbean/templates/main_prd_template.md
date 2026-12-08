# PRD 模板

> 生成 PRD 时，正文中的关键结论必须能在 `Claim Ledger` 中找到对应 `claim_id`；待确认项只承接 `Claim Ledger` 中需要人工确认的子集。

## 1. 背景与目标

## 2. 需求范围与不做范围

## 3. 业务场景

## 4. 规则设计

## 5. 正向/逆向流程

## 6. 上下游影响

## 7. 数据/配置/状态

## 8. 风险与异常

## 9. Claim Ledger(可溯源结论表)

> 本表是 v0.5 `claim_ledger` 契约在 PRD 正文中的落地，记录所有关键结论的来源、类型、置信度和确认状态，供评审人快速定位依据和推理链。不是所有句子都要入表，只记录影响方案设计、技术实现、风险判断或验收口径的关键结论。

必须入表内容：feeCode、接口、字段、主体、账户；金额、计费、退款、结算、对账、发票规则；上下游系统职责和依赖；正向、逆向、异常、补偿关键规则；需要人工确认或存在推导的结论。

| claim_id | prd_section | claim_text | claim_type | source | source_access_status | source_quote | confidence | risk_tag | human_confirm_required | reasoning_note | counterexample_check | review_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 需求范围 | [示例]购物实返与购物预返均支持 Plus 与大盘分开配置。 | fact | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md#L13` | local_verified | “购物实返与购物预返支持plus与大盘分开配置” | high | 购物返豆/黑名单 | false | - | - | pass |
| C002 | 需求范围 | [示例]分开配置由研发配置，不向业务开放后台配置界面。 | fact | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md#L13` | local_verified | “研发配置即可，不给业务开放界面可配置” | high | 配置治理 | false | - | - | pass |
| C003 | 规则设计 | [示例]黑名单 PRD 需要同时拆开 Plus、大盘、预返和实返影响。 | derived_claim | 推导自 C001 + `product-prd-framework/03_domain_packs/shoppingbeans/06_prd_writing_rules.md#L7` | local_verified | “黑名单必须写清 Plus/大盘范围、来源、预返/实返影响、生效和停用。” | medium | 购物返豆/跨场景 | true | C001 确认 Plus/大盘可分开配置，域包写作铁律要求同时说明来源、预返/实返、生效和停用，因此 PRD 不能只写一条笼统黑名单规则。 | 若本次只改研发内部静态配置且不影响预返或实返展示/发放，需要 PM 确认适用范围。 | needs_confirmation |

**填表规则**：
1. `claim_id` 从 `C001` 递增，在整个 PRD 内保持唯一；正文引用关键结论时写“详见 Claim Ledger C001”。
2. `claim_type` 使用 `fact`、`derived_claim`、`assumption`、`recommendation`：直接引用 `system_facts`、训练原文或 PM 确认材料的用 `fact`；从多条规则推理出的用 `derived_claim`；未确认前提用 `assumption`；方案建议用 `recommendation`。
3. `source` 必须精确到文件和行号；PM 口头确认写 `[PM确认,会议纪要YYYY-MM-DD]`；无可访问来源时不得写成事实。
4. `source_access_status` 使用 `local_verified`、`remote_snapshot`、`manual_summary`、`inaccessible`，用于说明来源可校验程度。
5. `confidence` 使用 `high`、`medium`、`low`、`to_confirm`；`to_confirm` 与 v0.5 原文的 `needs_confirmation` 等价。
6. `human_confirm_required` 使用 `true`/`false`；凡 `derived_claim` 且涉及资损、数据一致性、跨系统等高风险，或 `confidence=to_confirm`，必须为 `true`。
7. `reasoning_note` 和 `counterexample_check` 仅 `derived_claim` 必填：前者说明“从哪几条规则推出这个结论”，后者说明“什么情况下这个推理不成立”。
8. `review_status` 使用 `pass`、`unsupported`、`contradicted`、`needs_confirmation`；`unsupported` 或 `contradicted` 不允许放行。

## 10. 待确认项

> 本节只列 `Claim Ledger` 中 `confidence=to_confirm`、`review_status=needs_confirmation` 或 `human_confirm_required=true` 的子集；每条必须关联 `claim_id`，避免游离问题。

| claim_id | 待确认问题 | 影响 | 建议确认人/材料 | 截止时间 |
|---|---|---|---|---|
| C003 | [示例]本次是否只改研发内部配置，还是同步影响预返/实返展示与发放？ | 决定黑名单范围、验收口径和是否需要跨系统确认。 | PM/研发评审会纪要 | TBD |

## 11. 验收标准

## 12. 引用依据

> 本节只汇总来源清单，不替代 `Claim Ledger`。所有关键结论仍必须在 `Claim Ledger` 中逐条记录来源、置信度和确认状态。
