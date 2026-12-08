# 三项目非代码文档知识盘点与回采候选

> 已做全量文件清单、文本确认词扫描、真实用户消息过滤与 answers/corrections 核验。终版路径、AI 评审和 deliver 完成均不单独证明人工终版或已上线。

## 结论

- 本轮新增可确认文档事实：**0 条，未写入业务知识正文**。代码增量候选在各自 code-update-candidates 报告中单独处理。
- 下列候选保留供后续 /harvest；只有对应负责人确认评审/上线条件后，才能按项目流程回采。
- legacy、训练材料、草稿、测试代填答案只作线索或排除项，不升级为当前事实。

## realprd

- 文档总数 2102；answers/corrections 27 份；待确认回采记录 18 条；测试/缺终版排除 9 条；本轮确认写入 0 条。
- 分类统计：`{"other_noncode_doc": 704, "progress_review_governance": 15, "draft_or_draft_evidence": 147, "methodology_or_framework": 83, "training_eval": 62, "prd": 1051, "legacy": 40}`

| PRD | 证据 | 终版 | 处置 |
|---|---|---|---|
| PRD-2026-007 | `docs/prd/PRD-2026-007/draft/corrections.md` | `docs/prd/PRD-2026-007/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-007 | `docs/prd/PRD-2026-007/extract/answers.md` | `docs/prd/PRD-2026-007/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-031 | `docs/prd/PRD-2026-031/extract/answers.md` | `docs/prd/PRD-2026-031/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-008 | `docs/prd/PRD-2026-008/extract/answers.md` | `docs/prd/PRD-2026-008/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-037 | `docs/prd/PRD-2026-037/draft/corrections.md` | `docs/prd/PRD-2026-037/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-024 | `docs/prd/PRD-2026-024/extract/answers.md` | `docs/prd/PRD-2026-024/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-014 | `docs/prd/PRD-2026-014/extract/answers.md` | `docs/prd/PRD-2026-014/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-032 | `docs/prd/PRD-2026-032/draft/corrections.md` | `docs/prd/PRD-2026-032/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-032 | `docs/prd/PRD-2026-032/extract/answers.md` | `docs/prd/PRD-2026-032/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-033 | `docs/prd/PRD-2026-033/extract/answers.md` | `docs/prd/PRD-2026-033/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-005 | `docs/prd/PRD-2026-005/extract/answers.md` | `docs/prd/PRD-2026-005/deliver/final.md`<br>`docs/prd/PRD-2026-005/output.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-027V | `docs/prd/PRD-2026-027V/extract/answers.md` | `docs/prd/PRD-2026-027V/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-027 | `docs/prd/PRD-2026-027/extract/answers.md` | `docs/prd/PRD-2026-027/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-018 | `docs/prd/PRD-2026-018/extract/answers.md` | `docs/prd/PRD-2026-018/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-011 | `docs/prd/PRD-2026-011/extract/answers.md` | `docs/prd/PRD-2026-011/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-010 | `docs/prd/PRD-2026-010/extract/answers.md` | `docs/prd/PRD-2026-010/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-026 | `docs/prd/PRD-2026-026/draft/corrections.md` | `docs/prd/PRD-2026-026/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-026 | `docs/prd/PRD-2026-026/extract/answers.md` | `docs/prd/PRD-2026-026/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-018V | `docs/prd/PRD-2026-018V/extract/answers.md` | `docs/prd/PRD-2026-018V/deliver/final.md` | 排除：引擎/端到端测试或明确代填，不是 PM 真实业务确认 |
| PRD-2026-038 | `docs/prd/PRD-2026-038/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |
| PRD-2026-036 | `docs/prd/PRD-2026-036/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |
| PRD-2026-039 | `docs/prd/PRD-2026-039/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |
| PRD-2026-023 | `docs/prd/PRD-2026-023/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |
| PRD-2026-022 | `docs/prd/PRD-2026-022/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |
| PRD-2026-016 | `docs/prd/PRD-2026-016/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |
| PRD-2026-023_manual-draft-deprecated | `docs/prd/PRD-2026-023_manual-draft-deprecated/extract/answers.md` | `docs/prd/PRD-2026-023_manual-draft-deprecated/deliver/final.md` | 排除：引擎/端到端测试或明确代填，不是 PM 真实业务确认 |
| PRD-2026-021 | `docs/prd/PRD-2026-021/extract/answers.md` | — | 排除：有答复/纠错，但未找到终版文件；不入库 |

## jdknowledge

- 文档总数 2543；answers/corrections 6 份；待确认回采记录 2 条；测试/缺终版排除 4 条；本轮确认写入 0 条。
- 分类统计：`{"other_noncode_doc": 1292, "draft_or_draft_evidence": 49, "progress_review_governance": 3, "training_eval": 294, "prd": 388, "legacy": 345, "methodology_or_framework": 172}`

| PRD | 证据 | 终版 | 处置 |
|---|---|---|---|
| PRD-2026-003 | `docs/prd/PRD-2026-003/extract/answers.md` | `docs/prd/PRD-2026-003/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-002 | `docs/prd/PRD-2026-002/extract/answers.md` | `docs/prd/PRD-2026-002/output.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-008-plus-shop-blacklist-e2e | `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/input_intake/answers.md` | `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/deliver/final.md` | 排除：引擎/端到端测试或明确代填，不是 PM 真实业务确认 |
| PRD-2026-008-plus-shop-blacklist-e2e | `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/review/answers.md` | `docs/prd/PRD-2026-008-plus-shop-blacklist-e2e/deliver/final.md` | 排除：引擎/端到端测试或明确代填，不是 PM 真实业务确认 |
| PRD-2026-007-plus-shop-blacklist-engine | `docs/prd/PRD-2026-007-plus-shop-blacklist-engine/input_intake/answers.md` | — | 排除：引擎/端到端测试或明确代填，不是 PM 真实业务确认 |
| PRD-2026-007-plus-shop-blacklist-engine | `docs/prd/PRD-2026-007-plus-shop-blacklist-engine/routing/answers.md` | — | 排除：引擎/端到端测试或明确代填，不是 PM 真实业务确认 |

## sepknowledge

- 文档总数 2251；answers/corrections 19 份；待确认回采记录 19 条；测试/缺终版排除 0 条；本轮确认写入 0 条。
- 分类统计：`{"other_noncode_doc": 373, "training_eval": 101, "progress_review_governance": 5, "draft_or_draft_evidence": 200, "prd": 1474, "legacy": 98}`

| PRD | 证据 | 终版 | 处置 |
|---|---|---|---|
| PRD-2026-035-kefu-point-query | `docs/prd/PRD-2026-035-kefu-point-query/draft/corrections.md` | `docs/prd/PRD-2026-035-kefu-point-query/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-035-kefu-point-query | `docs/prd/PRD-2026-035-kefu-point-query/extract/answers.md` | `docs/prd/PRD-2026-035-kefu-point-query/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-001 | `docs/prd/PRD-2026-001/draft/corrections.md` | `docs/prd/PRD-2026-001/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-001 | `docs/prd/PRD-2026-001/extract/answers.md` | `docs/prd/PRD-2026-001/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-024 | `docs/prd/PRD-2026-024/extract/answers.md` | `docs/prd/PRD-2026-024/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-023 | `docs/prd/PRD-2026-023/extract/answers.md` | `docs/prd/PRD-2026-023/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-003 | `docs/prd/PRD-2026-003/extract/answers.md` | `docs/prd/PRD-2026-003/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-004 | `docs/prd/PRD-2026-004/extract/answers.md` | `docs/prd/PRD-2026-004/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-032 | `docs/prd/PRD-2026-032/draft/corrections.md` | `docs/prd/PRD-2026-032/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-003-rerun | `docs/prd/PRD-2026-003-rerun/extract/answers.md` | `docs/prd/PRD-2026-003-rerun/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-005 | `docs/prd/PRD-2026-005/draft/corrections.md` | `docs/prd/PRD-2026-005/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-005 | `docs/prd/PRD-2026-005/extract/answers.md` | `docs/prd/PRD-2026-005/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-002 | `docs/prd/PRD-2026-002/extract/answers.md` | `docs/prd/PRD-2026-002/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-018 | `docs/prd/PRD-2026-018/extract/answers.md` | `docs/prd/PRD-2026-018/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-016 | `docs/prd/PRD-2026-016/extract/answers.md` | `docs/prd/PRD-2026-016/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-029 | `docs/prd/PRD-2026-029/draft/corrections.md` | `docs/prd/PRD-2026-029/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-017 | `docs/prd/PRD-2026-017/extract/answers.md` | `docs/prd/PRD-2026-017/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-039-pop-bean-validate-income | `docs/prd/PRD-2026-039-pop-bean-validate-income/extract/answers.md` | `docs/prd/PRD-2026-039-pop-bean-validate-income/deliver/final.md` | 待负责人确认评审/上线后回采 |
| PRD-2026-040-order-receiver-pin-masking | `docs/prd/PRD-2026-040-order-receiver-pin-masking/extract/answers.md` | `docs/prd/PRD-2026-040-order-receiver-pin-masking/deliver/final.md` | 待负责人确认评审/上线后回采 |

