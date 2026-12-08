---
name: workflow-explore-agent-no-write
description: "Workflow agent 用 agentType:'Explore' 会丢失 Write 工具，需要写文件的分析 agent 不能用 Explore"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 01d7f9de-93b6-4d92-8c38-ae2e27c9c7d5
---

# Workflow 分析 agent 需要写文件时，不要用 agentType: 'Explore'

**规则**：在 Workflow 脚本里，如果 agent 需要把产出写入磁盘文件（Write 工具），**不要**给它 `agentType: 'Explore'`。Explore 是只读搜索 agent，工具集排除了 Edit/Write/NotebookEdit。用默认 workflow agent（省略 agentType）才有 Write。

**Why**：2026-06-26 京豆知识库重组 Phase 1，我给 24 个分析 agent 设了 `agentType:'Explore'` 想加速只读分析，结果 23/24 个 agent 完成了 codegraph+源码分析、返回了结构化摘要，但**无法写出详细分析文件**（只有 1 个用 Bash 旁路写成）。3.6M token 的分析产出没落盘，被迫重跑。结构化 schema 摘要通过 workflow result 保住了，但 file:line 详细表丢了。

**How to apply**：
- 需要 Write → 省略 agentType（默认 workflow agent，有全工具）
- 纯只读搜索/定位、结果只通过 return 返回 → 才用 Explore
- 判断标准：agent 提示词里有"用 Write 写入文件 X"就绝不能配 Explore
- 兜底：即使用了只读 agent，也可让它用 Bash heredoc 写文件（但不如直接给 Write 干净）

相关：[[jdbean-repo-inventory-architecture]]
