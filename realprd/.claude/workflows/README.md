# Workflows 边界说明

`.claude/workflows/` 存放 Claude Code 的可选研究/评估 workflow，用于历史样本挖掘、PRD 自进化回放和 Core 语义审计；它们不是 RealPRD 的主 pipeline，也不是知识库写入入口。

## 使用边界

- **只读 advisory**：workflow 只能输出候选发现、评估报告或审计线索；不得直接编辑 `knowledge/`、`rules/`、`skills/`、`commands/` 或 PRD 产物。
- **事实源边界**：嵌入式 KB 或历史 PRD 样本只能作为回放/研究材料，不得作为当前业务事实源；当前事实必须回到 `knowledge/core/`、`knowledge/modules/`、`knowledge/domain/`、`knowledge/judgment-cards/` 或源码快照核验。
- **落地路由**：任何可沉淀改进必须经用户确认后，按证据来源走 `/sync-core`、`/ground-check`、`/distill`、`/learn` 或 `/intake`；只有终版 PRD 已评审通过且上线落地才走 `/harvest`。
- **路径要求**：workflow 必须从 `process.cwd()` 推导仓库路径，不得写死个人本机路径、过期 commit、过期文件数或旧 `agents/` 执行入口。

## 当前 workflow

- `nonfunc-mining.js`：只读挖掘历史 PRD 样本里的非功能/非决策维度，输出候选方法论改进。
- `prd-self-eval.js`：使用历史冻结 KB 快照做 PRD 生成/评审回放，验证追问质量和过度设计问题。
