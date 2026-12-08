# PRD Sources 边界说明

`docs/prd-sources/` 存放历史 PRD 样本、逐份思维提取报告、横向汇总、验证记录和原始抓取缓存。它用于方法论研究、框架回放和对抗性补样，不是当前业务事实源。

## 使用边界

- **事实来源**：当前业务事实只能以 `knowledge/core/`、`knowledge/modules/`、`knowledge/domain/` 和 `knowledge/judgment-cards/` 为准；本目录不得替代这些知识源。
- **流程来源**：当前可执行流程以 `commands/`、`skills/`、`hooks/`、`rules/` 和 `knowledge/process/` 为准；本目录的框架文档只作为背景解释或研究证据。
- **变更路由**：从历史样本发现可沉淀规则时，只输出候选和来源；落地必须经用户确认后按证据来源走 `/distill`、`/learn`、`/intake` 或 `/sync-core`，先由 `/ground-check` 汇总分流；只有终版 PRD 已评审通过且上线落地才走 `/harvest`。
- **Raw 缓存**：`raw/` 是 JoySpace 抓取缓存和一手材料留档，不是已清洗知识库；不得直接复制为当前 PRD 业务规则。

## 冲突处理

若本目录内容与当前知识库或执行规则冲突，以当前 `knowledge/`、`commands/`、`skills/`、`hooks/`、`rules/` 为准，并把差异作为待确认/待蒸馏事项报告。
