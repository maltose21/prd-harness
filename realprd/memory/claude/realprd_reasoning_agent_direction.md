---
name: realprd-reasoning-agent-direction
description: "RealPRD 的产品方向——从\"忠实翻译官\"升级成\"会质疑的需求分析师\"，判合理性+要不要改+自主出方案"
metadata: 
  node_type: memory
  type: project
  originSessionId: af5d28d1-b57d-4411-8309-e5e95b5e3925
---

RealPRD 的核心方向（2026-07-21 PM 确立）：把 AI 从"BRD→PRD 的忠实翻译官"升级成"会质疑的需求分析师"。

**目标链路**：输入 BRD/业务描述 → ①判合理吗（不合理怼回去）→ ②判要不要改（现成的不改）→ ③合理且需改则自主出方案往后走。

**Why**：这才是做 AI agent 的初衷——不是照模板填字，是先查证据再下判断。灵感来自积分商城(sepknowledge)的同类升级(docs/migration/AI-AUTONOMOUS-DESIGN-UPGRADE.md，PM 桌面有副本)，但 RealPRD 的"方案"是**产品方案**（拆功能点/入出参/分流/边界），不出技术方案（改哪张表归研发）。

**合理性只判两层，不判第三层**（PM 明确"3先不碰"）：逻辑合理(自洽)✓、事实合理(对代码/前提)✓、业务价值(值不值得做)✗——业务价值是 PM/业务方拍板，AI 越界。

**How to apply**：涉及 RealPRD 改进时，锚定这条链路。已落地的机制见 [[realprd-reality-grounding-mechanism]]。北极星仍是 [[project_requirement_analysis_pivot]]（前移到需求澄清、压缩发现链路）。
