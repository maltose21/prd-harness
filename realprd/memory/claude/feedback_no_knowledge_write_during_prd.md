---
name: no-knowledge-write-during-prd
description: 需求/PRD不沉淀知识库，知识库只记录系统现有事实（"是什么"），不记录需求计划（"要变成什么"）
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 3e7b1901-8de9-4b72-86b1-8058f00eea0e
---

核心原则：**知识库只记录系统现有事实，不记录需求/PRD中的计划变更。**

- ✅ 可以写入：系统现状事实（卡类型体系、代码路由逻辑、接口参数映射）、已上线功能的产品规则、PM确认的业务规则
- ❌ 不可以写入：某个PRD的需求点、未上线的策略变更、BRD中的目标/方案

**Why:** 需求在BRD/PRD阶段会经过多次评审反复，中间产物不稳定。知识库应该是"真相系统"，只反映当前已落地的事实。需求上线落地变为系统事实后，再通过 /harvest 沉淀。

**How to apply:** 
- prd-structurizer 的第9节"知识库变更提议"只做标注说明，不实际写入
- knowledge-interview 沉淀时只写系统现状事实，不写需求/计划
- 知识沉淀在终版PRD确认后，用 /harvest 做知识采集和沉淀
- 已确认的流程规则和PM纠正的通用反馈仍可记录到 memory/learned-rules，因为这些不会因需求变化而失效
- 对应 learned-rules: [[LR-006]]
