---
name: workflow-fix-agent-verify-suggestion
description: 多agent执行修正时,给agent喂suggestedFix也要求它回源码核实再改,别盲信——本会话agent因此纠正了多处错建议
metadata:
  node_type: memory
  type: feedback
  originSessionId: 02dc587c-d2f7-428f-9924-a982cf2df6f8
---

# 给执行 agent 喂 suggestedFix，也要它回源码核实再改

**规则**：用 Workflow 派 agent 去改文件时，即使你已经从上一轮（如摸排 agent）拿到了具体的"建议改法/suggestedFix"，也要在 prompt 里明确要求执行 agent **先回源码亲自核实建议是否正确，再改**，并允许它"若发现建议本身有误，按真实源码改并说明"。不要让它盲照建议改。

**Why**：2026-07-10 京豆 KB 精修，我把摸排 agent 的 suggestedFix 直接喂给 13 个修正 agent。加了"回源码核实再改"约束后，多个 agent 纠正了我给的错建议——jd-sep 发现实际是"三路径三文案"非我以为的两分；6 域 glossary 里 sep agent 逮到"三豆池 JSF 别名种子给反了"（ztcs≠七鲜），照抄种子就会把知识库写错。上一轮 agent 的产出（摘要/建议）是二手信息，可能有误读；执行层再核一次源码是最后一道闸。

**How to apply**：
- 修正类 agent prompt 必带一句："不要盲信下面的建议，先 grep+Read 源码亲自确认，若建议有误按真实源码改并说明判断"。
- 种子数据（术语表/枚举/别名）同理：要求 agent"回源码逐条确认字段名/枚举值，确认不了的标待确认或丢弃，不照抄"。
- 这是"信任但验证"在多 agent 编排里的落地：上一轮 agent summary 描述的是它的意图，不等于它做对了/看对了。
- 配套纪律见 [[workflow-explore-agent-no-write]]（Write 工具）；库可信基线见 [[jdbean-code-as-truth-rebuild]]。
