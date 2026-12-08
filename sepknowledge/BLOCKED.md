# BLOCKED

## AI 生成 PRD 每轮即时打分体系设计（2026-09-02）

1. **全库 `git diff` 验收口径受既有脏改影响**：本任务开始前，仓库已存在大量非本任务改动（含 `common/`、`docs/prd/`、`docs/prototypes/`、`tests/` 等）。因此无法用“全库 `git diff` 只有 3 个文件”证明本任务边界；本任务将只修改允许的 `docs/prd-score-design.md`、`PROGRESS.md`、`BLOCKED.md`，并用路径限定 diff/参照文件 diff 证明未触碰现有 rubric/scripts/tests。
2. **实现接入待裁决**：如需把本设计接入 `sep-prd-metrics`、改 `quality-judge-rubric.md`、新增脚本或测试，任务书明确“不许碰”，本次只交设计文档，不实施。
3. **参照文件当前存在非本任务 diff**：最终校验时 `git diff --name-only -- common/skills/sep-prd-metrics/references/quality-judge-rubric.md common/skills/sep-prd-metrics/references/metrics-spec.md common/skills/sep-prd-metrics/SKILL.md` 输出了 `common/skills/sep-prd-metrics/SKILL.md`、`common/skills/sep-prd-metrics/references/metrics-spec.md`。本任务只读这些文件、未编辑；但当前仓库状态无法满足“参照文件 diff 为空”的全库验收口径，需由仓库负责人决定是否保留/回滚既有改动。
4. **2026-09-02 复核仍未解除**：当前 `git status --short -- PROGRESS.md BLOCKED.md docs/prd-score-design.md` 只显示本任务 3 个允许文件；但全库仍有 `other_dirty_lines=348`，且 `git diff --name-only -- common/skills/sep-prd-metrics/references/quality-judge-rubric.md common/skills/sep-prd-metrics/references/metrics-spec.md common/skills/sep-prd-metrics/SKILL.md common/skills/sep-prd-metrics/scripts tests` 仍输出 `SKILL.md`、`metrics-spec.md`、`common/skills/sep-prd-metrics/scripts/*`、`tests/*` 等非本任务差异。本任务规则禁止我修改/回滚这些文件。

任务0 三条核对全对上预期，五个文件全在允许地界内，三处机制均落地、红→绿反向验证均通过、回归持平基线。无跳过项、无需新增 skill/hook/依赖、无越界。
