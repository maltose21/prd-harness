# Deliverables 目录说明

本目录保存历史交付物、子 PRD skill 生成器/评审器原型和迁移交接材料，不是 RealPRD plugin 的运行入口。

- RealPRD 当前运行入口以仓库根目录的 `commands/`、`skills/`、`hooks/`、`knowledge/` 和 plugin manifest 为准。
- `sub-prd-writer-framework/` 与 `sub-prd-reviewer-framework/` 是可复用方法论原型；目录内的 `_deprecated-*`、`_regression-output/` 仅用于留档或回归对照。
- `card-prd-allinone-package/` 是历史便携式单包实验交付物，不作为当前 active skill 暴露；其中内嵌知识库是快照，不能替代当前 `knowledge/`。
- `HANDOFF-card-assets-import.md` 是一次历史迁移任务的交接记录，其中提到的分支、提交、PR 和外部仓库状态不代表当前项目状态。
- 若需要把本目录内容重新产品化，必须先按当前 RealPRD 的 skill-first、知识写入确认、产品级 PRD 边界重新校准。
