---
name: prd-reasoning-annotations-design
description: draft PRD 增加 §0.6 蓝图 + @reasoning 决策注释的设计意图——把结果数据升级为带推理链的可训练中间产物
metadata: 
  node_type: memory
  type: project
  originSessionId: 9226e937-b13b-4225-91d4-28941c3db24d
---

RealPRD 自身工作流改造（2026-07-09，PM 主动发起）：给 draft PRD 增加两样东西。

- **§0.6 功能点蓝图**：Writer 展开正文前先产出的骨架表（功能点/需求类型/主拆分轴/in/out），让结构性错误（漏功能点/拆错轴/判错类型）在"只写了一张表"时暴露。
- **@reasoning 决策注释**：决策点上方的 HTML 注释块，4 固定字段（decision/why/alt-rejected/confidence）。只注决策点不逐条注。

**Why（代码里看不到的核心动机）：** PM 的洞察——PRD 是"直接结果数据"，只有结论没有推导过程。代码质量高是因为注释让"为什么"可见、可优化；PRD 缺这层，导致后续训练/优化时只看得到答案看不到怎么推出来的。@reasoning **主要服务生成质量**（写 why 倒逼推理走完整，像 CoT），顺带产出可训练数据。`alt-rejected`（为什么没做 X）是结果数据里最缺、训练价值最高的信号。

**How to apply:**
- 这是 draft **专用中间产物**，deliver 简洁版全部剥离（裁剪规则删 + L0 全文扫描兜底双保险）。
- 两个 hook（validate-prd-write.sh / validate-prd-l0.sh）对 draft 先 strip @reasoning 块再查技术术语——因为 alt-rejected 合法含类名；deliver 不 strip（泄漏兜底）。
- 想扩展这个机制时：注/不注的判据是"这条推导删掉，读者/训练能否自己还原？能→不注"，别退化成逐字段全注（撞"拒绝车轱辘话"铁律）。

关联：[[writer-reviewer-loop-design]]（此机制落在 prd-writer 的 Rule 0）、[[feedback-prd-three-stages]]（extract→draft→deliver 三阶段，@reasoning 只在 draft）、[[speak-plainly-concise-accurate]]（只注决策点的克制来自说人话铁律）
