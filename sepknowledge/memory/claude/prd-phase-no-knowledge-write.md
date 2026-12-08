---
name: prd-phase-no-knowledge-write
description: PRD/BRD阶段产物不写入知识库，终版后用独立skill做知识采集沉淀。PM明确要求。
metadata: 
  node_type: memory
  type: feedback
  originSessionId: a0c04892-78c1-4e38-934c-8a507138d93e
---

PRD/BRD 阶段（/checklist、/prd）的产物不写入知识库，因为评审过程会反复修改。这个阶段只负责输出文档、发现需求点和问题点。

等最终终版 PRD 确定后，用单独的 skill 做知识采集和沉淀。

**Why:** 中间产物不稳定，写入知识库后如果评审推翻会产生脏数据，还需要回头清理。
**How to apply:** /checklist 和 /prd 命令中不触发知识沉淀提议；Stop hook 在 PRD session 中不建议 /learn；新建 knowledge-harvest skill 用于终版后采集。
