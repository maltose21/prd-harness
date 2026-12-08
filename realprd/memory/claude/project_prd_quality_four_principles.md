---
name: prd-quality-four-principles
description: PRD质量标准的四原则设计决策：可机器验证、边界条件同步定义、失败降级、目标分层
metadata: 
  node_type: memory
  type: project
  originSessionId: 95574c90-a691-4ccb-b685-2343d14d6a91
---

PRD 质量标准遵循四原则（2026-06-15 设计确认）：

1. **完成标准可机器验证** — 每条规则是 pass/fail/not-applicable，不依赖主观判断
2. **边界条件跟完成标准一起定义** — 每条规则同时说"什么情况下不适用"和"无法满足时怎么标"
3. **失败有降级方案** — 任何标准不满足时有明确处理路径（标⚠️/标🔧/降级层级）
4. **目标分层 L0/L1/L2** — L0可交付、L1标准质量（默认）、L2卓越质量

**Why:** 原有质量检查靠 agent 主观判断"严重/一般"，reviewer 容易被 game。分层+可枚举规则让 loop 有确定性退出条件。

**How to apply:** 所有涉及 PRD 质量评估的地方（reviewer 审查、pipeline 终止判断、迭代状态输出）统一引用 `knowledge/process/prd-quality-standard.md`。
