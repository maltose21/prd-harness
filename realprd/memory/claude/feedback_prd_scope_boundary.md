---
name: feedback-prd-scope-boundary
description: prd-structurizer 只覆盖产品侧交付物，不碰研发侧问题，追问只生成产品能回答的问题
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72f41584-c023-4918-b88d-8f6079b07b1e
---

prd-structurizer 的输出边界：只产出产品级 PRD，不衔接 writing-plans 等研发侧工具。

**Why:** 用户是产品经理，核心诉求是需求的完整性和准确性。技术实现问题（架构选型、接口设计、性能指标量化）不是产品侧的职责，不应出现在产品交付物或追问清单中。

**How to apply:** 
- 追问问题只生成产品能回答的：业务规则、用户场景、优先级、边界条件、验收标准的业务定义
- 不生成需要研发回复的：技术方案、性能指标精确值、数据库设计、接口协议
- **例外**：当技术问题会反向影响产品方案时（流量瓶颈、性能约束、循环调用风险等），标记为「🔧 待产研讨论」抛出，不追问也不略过——供产研评审环节针对性讨论
- Phase 3 输出的验收标准用业务语言而非技术断言
- Graphify 等代码知识仅作为理解影响范围的参考，不驱动技术方案
- 不设计与 writing-plans / executing-plans 的自动衔接
