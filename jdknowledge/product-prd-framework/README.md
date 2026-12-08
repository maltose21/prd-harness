# 产品 PRD 生成框架

> P0+P1 仅建立骨架和执行协议，不沉淀业务规则正文。域内容必须在 P3 基于 `~/jd-repos` 代码事实与训练 PRD 重新蒸馏，禁止复制 `legacy/` 旧业务规则。

## 北极星

让 PM 输入一个真实需求后，新库能稳定给出：涉及模块与主辅关系、业务域规则和边界、可复用决策树、可对照 Golden Case，并减少漏项、幻觉和返工。

## 目录层级

| 层级 | 路径 | 本阶段状态 | 后续输入 |
|---|---|---|---|
| PM 入口 | `PM_AGENT.md` | 已建 | P2/P3/P4 持续补强 |
| 输入提纯 | `01_input_intake/` | 已建协议 | 真实 BRD/会议材料 |
| 需求分类 | `02_requirement_taxonomy/` | 已建通用分类 | 京豆实证校准 |
| 域知识包 | `03_domain_packs/` | 仅建模板和空壳 | P3 填内容本体 |
| 决策树 | `04_decision_trees/` | 已建骨架 | P3/P4 按域填充 |
| Golden Case | `05_golden_cases/` | 已建标准 | P4 形成样例 |
| PRD 模板 | `06_prd_templates/` | 现行正文使用 `prd-by-type.md`，证据留在 `process/` | P3 域化增强 |
| Reviewer | `07_reviewers/` | 已建契约 | P4 填审查规则 |
| 回归测试 | `08_regression_tests/` | 已建骨架 | P4 接样例与坏例 |
| 反馈回写 | `09_feedback_loop/` | 已建表头 | 评审后持续维护 |

## 边界

- `capability-map/` 只做能力到模块的索引，不承载业务规则本体。
- `applications/<仓>/system_facts/` 只放 P2 从源码重提的系统事实，PM 默认不直接阅读。
- `docs/training/` 是训练输入料，保留不归档。
- `legacy/` 只保留历史，不作为新库事实来源。
