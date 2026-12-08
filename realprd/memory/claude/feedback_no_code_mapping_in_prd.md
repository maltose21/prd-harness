---
name: feedback-no-code-mapping-in-prd
description: PRD输出中不包含代码对应部分，只关心产品能确认的内容
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72f41584-c023-4918-b88d-8f6079b07b1e
---

PRD 输出中不应包含"代码对应"、"复用xxx模型"、"走xxx RPC通道"等技术实现映射。

**Why:** 产品经理只关心业务逻辑和产品方案，代码怎么实现是研发的事。在 PRD 中写代码对应会模糊产品和研发的职责边界，也会让产品交付物变得不纯粹。

**How to apply:**
- Phase 3 输出的功能需求章节不包含"代码对应"字段
- 代码知识索引的作用限于：Phase 2 识别技术风险（进入🔧待产研讨论），不进入 PRD 正文
- PRD 正文只包含：场景描述、业务规则、边界条件、异常场景、验收标准——全部用业务语言
- 若代码分析发现"已有模型可复用"等信息，放在🔧待产研讨论作为参考，不混入需求描述
