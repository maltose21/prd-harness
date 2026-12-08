# 已归档的 agent

本目录留档两批已归档的 agent。归档不删，需要时可取回；正常流程不再引用它们。

## 第一批（2026-07-09）：早期"5 个 linter 并行验证"架构遗留

早期"写完 PRD → 多 linter agent 并行验证"架构的遗留。后来流程收敛为 **card-prd-writer + card-prd-reviewer loop**，这 4 个不再被引用，归档。

| agent | 原职责 | 现在谁接了 |
|---|---|---|
| constitution-checker | 查是否违反卡平台 constitution | `card-prd-reviewer` 的准确性轴内联 |
| contradiction-detector | 查 PRD 内部/与知识库矛盾 | `card-prd-reviewer` + `card-extract-pipeline` 阶段 |
| source-annotator | 加 `[from:]` 溯源标注 | 已内化到 `card-prd-writer` 的产出逻辑 |
| terminology-verifier | 校验术语系统归属 | 已下沉为 `card-extract-pipeline` 阶段内联步骤 |

## 第二批（2026-08-10）：agent → skill 全量迁移

项目从"agent + skill 混合"全量转为 **skill 驱动**。这 11 个 agent 的正文原样迁移到 `skills/card-{name}/SKILL.md` 对应能力中，agent 归档留档。命令/hooks/测试的引用已同步改指向 skill。

| agent | → 由哪个 skill 取代 | skill 类型 |
|---|---|---|
| knowledge-loader | skill `card-knowledge-loader`（`skills/card-knowledge-loader/`） | 纯加载（user-invocable: false） |
| chat-parser | skill `card-chat-parser`（`skills/card-chat-parser/`） | 纯解析（user-invocable: false） |
| distill-extractor | skill `card-distill-extractor`（`skills/card-distill-extractor/`） | 纯提取（user-invocable: false） |
| question-router | skill `card-question-router`（`skills/card-question-router/`） | 纯路由（user-invocable: false） |
| completeness-checker | skill `card-completeness-checker`（`skills/card-completeness-checker/`） | fork 审查（context: fork） |
| language-compliance | skill `card-language-compliance`（`skills/card-language-compliance/`） | fork 审查（context: fork） |
| scope-filter | skill `card-scope-filter`（`skills/card-scope-filter/`） | fork 审查（context: fork） |
| brd-logic-critic | skill `card-brd-logic-critic`（`skills/card-brd-logic-critic/`） | fork 审查（context: fork） |
| reality-gap-checker | skill `card-reality-gap-checker`（`skills/card-reality-gap-checker/`） | fork 审查（context: fork） |
| prd-writer | skill `card-prd-writer`（`skills/card-prd-writer/`） | fork 写作（context: fork） |
| prd-reviewer | skill `card-prd-reviewer`（`skills/card-prd-reviewer/`） | fork 审查（context: fork） |

> 迁移后 `agents/` 目录不再有活跃 agent，全部能力由 skill 承载。结束前语义复核使用的是 hook 机制内联能力（非本目录 agent），不受影响。
