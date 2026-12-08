---
name: three-project-unification
description: 2026-06-09 完成三项目(sepknowledge/jdknowledge/realprd)统一优化，以jdknowledge知识元数据为标准拉齐
metadata: 
  node_type: memory
  type: project
  originSessionId: a0c04892-78c1-4e38-934c-8a507138d93e
---

## 三项目统一优化（2026-06-09 完成）

三个知识库+PRD生成的 Claude Code plugin 项目已完成交叉优化，全部拉齐到最优水平。

### 统一标准
- **知识元数据**：基于 jdknowledge 的 7 文件标准（graph.md/conflicts.md/freshness.yaml/source-registry.yaml/relation-types.yaml/evolution-log.md/gaps.md）
- **通用组件基线**：7 commands / 6+ agents / 5 skills / 4 hooks / 4 rules

### 各项目定位
- **sepknowledge**（积分商城）：双仓库架构层最强（jd-sep+fin-point-mall），7 agents（含 architecture-mapper）
- **jdknowledge**（京豆）：知识元数据原始标准，4仓库 MCP codegraph
- **realprd**（卡平台）：实战最成熟（已输出真实PRD），独有 ground-check + rule-learning 技能起源地

### 关键改进
- 所有项目都有完整 `knowledge/_meta/` 7文件
- 所有 agent 都有 When-to-invoke 段
- 所有 knowledge-loader 都加载 learned-rules.md
- 所有 prd-pipeline 都有增量处理 + 知识应用规则 + 过程记录
- 所有项目都有 PreWrite hook 拦截 PRD 中的代码术语
- 所有项目都有 `knowledge/process/prd-rules-detail.md` 操作规则

**Why:** 三项目各自演化导致能力参差，统一后避免重复造轮子。
**How to apply:** 新建类似项目时参考此标准；修改任一项目的通用组件时同步到另外两个。
