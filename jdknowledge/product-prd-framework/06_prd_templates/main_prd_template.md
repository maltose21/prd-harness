# PRD 模板

> 本文件保留历史模板与 Claim Ledger 格式示例，不是现行正文必填契约。现行正文遵循 `product-prd-framework/06_prd_templates/prd-by-type.md`；需要 Claim Ledger 的项目事实留在本需求 `process/` 的来源与决策记录中，不强制写入 `draft/` 或 `deliver/` 正文。

## 正文写作契约

遵循 `product-prd-framework/prd-writing-contract.md`。下列功能点集中承载场景、规则、状态与异常，不再分章节复述同一事实。类型/因子检查用于发现遗漏，不直接变为正文目录。

## 1. 背景与本期改动
一段交代问题、改动目标、涉及对象；只有确有误解风险才补不做范围。
## 2. 需求背景与目标
一段交代业务现状与问题、本次要达成的目标与收益；与第 1 节"改动"互补，本节回答"为什么做"。
## 3. 功能需求
   ### 3.N {独立业务动作/目标}
   一句说明谁在什么条件下完成什么、得到什么，不复述下表。
   | 条件/动作 | 业务处理与结果 |
   |---|---|
   | 正常分支 | 核心规则 |
   | 命中的边界/失败/兼容分支 | 与正常分支有区别的完整规则 |
   > 状态流转用状态表、计算用公式与必要示例、展示用信息规则表替代上表，不重复叠表。
## 4. 验收标准（业务语言；测试条件→可观察结果）
## 5. 非功能需求
仅写业务可感知的非功能约束（性能/可用性/一致性预期）；无明确业务约束则本节省略，不写技术指标。
## 6. 上下游依赖（真实存在时才写；未决统一见第10节）

## 7. 风险与应对
业务风险（资损、合规、跨系统一致性）与对应缓解；研发实现风险不进正文，确有影响产品方案的放入第 10 节待确认。
## 8. 上线计划
灰度/分批/回滚安排与影响面；无特殊安排可省略或写"随版本发布"。

## 9. 历史示例：Claim Ledger(可溯源结论表；不进入现行正文)

> 以下仅演示旧版内部证据附录的格式。现行流程将需要的 Ledger 放在 `process/`，正文不引用 `claim_id`，不重复推理经过。

> 本表是旧版 `claim_ledger` 契约的格式示例，记录关键结论的来源、类型、置信度和确认状态，供历史材料追溯。现行评审按 `process/` 证据和正文落点核对，不要求生成此节。

必须入表内容：feeCode、接口、字段、主体、账户；金额、计费、退款、结算、对账、发票规则；上下游系统职责和依赖；正向、逆向、异常、补偿关键规则；需要人工确认或存在推导的结论。

| claim_id | prd_section | claim_text | claim_type | source | source_access_status | source_quote | confidence | risk_tag | human_confirm_required | reasoning_note | counterexample_check | review_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C001 | 需求范围 | [示例]购物实返与购物预返均支持 Plus 与大盘分开配置。 | fact | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md#L13` | local_verified | “购物实返与购物预返支持plus与大盘分开配置” | high | 购物返豆/黑名单 | false | - | - | pass |
| C002 | 需求范围 | [示例]分开配置由研发配置，不向业务开放后台配置界面。 | fact | `docs/training/raw-prds/11-返豆黑名单plus与大盘分别配置.md#L13` | local_verified | “研发配置即可，不给业务开放界面可配置” | high | 配置治理 | false | - | - | pass |
| C003 | 规则设计 | [示例]黑名单 PRD 需要同时拆开 Plus、大盘、预返和实返影响。 | derived_claim | 推导自 C001 + `product-prd-framework/03_domain_packs/shoppingbeans/06_prd_writing_rules.md#L7` | local_verified | “黑名单必须写清 Plus/大盘范围、来源、预返/实返影响、生效和停用。” | medium | 购物返豆/跨场景 | true | C001 确认 Plus/大盘可分开配置，域包写作铁律要求同时说明来源、预返/实返、生效和停用，因此 PRD 不能只写一条笼统黑名单规则。 | 若本次只改研发内部静态配置且不影响预返或实返展示/发放，需要 PM 确认适用范围。 | needs_confirmation |

**填表规则**：
1. 历史示例中 `claim_id` 从 `C001` 递增，在 Ledger 内保持唯一；现行正文不添加“详见 Claim Ledger C001”等引用。
2. `claim_type` 使用 `fact`、`derived_claim`、`assumption`、`recommendation`：直接引用 `system_facts`、训练原文或 PM 确认材料的用 `fact`；从多条规则推理出的用 `derived_claim`；未确认前提用 `assumption`；方案建议用 `recommendation`。
3. `source` 必须精确到文件和行号；PM 口头确认写 `[PM确认,会议纪要YYYY-MM-DD]`；无可访问来源时不得写成事实。
4. `source_access_status` 使用 `local_verified`、`remote_snapshot`、`manual_summary`、`inaccessible`，用于说明来源可校验程度。
5. `confidence` 使用 `high`、`medium`、`low`、`to_confirm`；`to_confirm` 与 v0.5 原文的 `needs_confirmation` 等价。
6. `human_confirm_required` 使用 `true`/`false`；凡 `derived_claim` 且涉及资损、数据一致性、跨系统等高风险，或 `confidence=to_confirm`，必须为 `true`。
7. `reasoning_note` 和 `counterexample_check` 仅 `derived_claim` 必填：前者说明“从哪几条规则推出这个结论”，后者说明“什么情况下这个推理不成立”。
8. `review_status` 使用 `pass`、`unsupported`、`contradicted`、`needs_confirmation`；`unsupported` 或 `contradicted` 不允许放行。

## 10. 待确认项

> 历史示例的待确认项只列 Ledger 中 `confidence=to_confirm`、`review_status=needs_confirmation` 或 `human_confirm_required=true` 的子集。现行流程在 `process/` 保留完整决策记录，正文只暴露真实开放项，不强制关联 `claim_id`。

| claim_id | 待确认问题 | 影响 | 建议确认人/材料 | 截止时间 |
|---|---|---|---|---|
| C003 | [示例]本次是否只改研发内部配置，还是同步影响预返/实返展示与发放？ | 决定黑名单范围、验收口径和是否需要跨系统确认。 | PM/研发评审会纪要 | TBD |

## 11. 验收补充（仅有第4节未覆盖的独立测试时；不要重抄规则）

## 12. 引用依据

> 本节仅为历史来源清单示例，不替代 `process/` 的来源与决策记录。现行正文不强制设置本节或 Claim Ledger。
