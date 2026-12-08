---
name: safety-mechanisms-wave123
description: 知识库安全机制四波（硬拦截+矛盾检测+并行验证+Writer-Reviewer loop），2026-06-09~06-16 渐进实施
metadata: 
  node_type: memory
  type: project
  originSessionId: 21417dc7-c77f-4ea3-84fc-359bafb675dc
---

知识库安全 & PRD 准确性保障机制，四波渐进实施。

**Wave 1（2026-06-09）— 硬拦截 + 反馈注入**
- validate-prd-write.sh: 8 项检查（Java类名/DO/HTTP码/表名/API路径/HTTP方法/领域禁止类名/Java类型声明）
- PostToolUse/Write: 溯源覆盖率反馈
- Stop: agent 验证（宪法+语言+溯源）
- SessionStart: 新鲜度告警

**Wave 2（2026-06-09）— 知识库安全**
- contradiction-detector: 写入前矛盾检测（4类）
- source-annotator: 内容级验证（Match/Weak/No Match）
- ground-check: 8 维健康检查（含图谱一致性）

**Wave 3（2026-06-09）— 并行验证 + 自演化**
- 5 个独立验证 agent（constitution/source/terminology/completeness/language）
- rule-graduation: 4 级晋升（memory→learned-rules→rules/→CLAUDE.md）

**Wave 4（2026-06-16）— Writer-Reviewer loop**
- prd-writer + prd-reviewer 双 agent 替代旧 5 维并行验证
- L0/L1/L2 三层质量标准（14 条机器可验证规则 + 降级总表）
- 旧 5 agent 保留给 Phase 3 deliver 简化验证

**Why:** 每波解决不同层面问题：W1 防技术泄露，W2 防知识污染，W3 防结构缺陷，W4 防业务准确性问题。

**How to apply:** 新增知识写入须经 contradiction-detector hook。PRD 输出须经 Writer-Reviewer loop 达到 L1+。
