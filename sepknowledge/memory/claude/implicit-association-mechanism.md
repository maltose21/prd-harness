---
name: implicit-association-mechanism
description: 隐式关联触发规则机制 — 通过/learn沉淀A→B关联，PRD Phase3 completeness-checker自动warning提醒
metadata: 
  node_type: memory
  type: project
  originSessionId: 77e5bc7a-65fe-459b-a87c-4976dc61913b
---

2026-06-10 实现了隐式关联触发规则机制，三项目(sepknowledge/jdknowledge/realprd)同步部署。

**核心能力**：当 /learn 沉淀了"涉及 A 必须考虑 B"的关联规则后，PRD Phase 3 的 completeness-checker 会自动扫描——如果 PRD 提到了 A 但没提到 B，生成 ⚠️ warning 提醒。

**数据格式**：`类型：关联触发` 存储在 learned-rules.md 中，包含触发概念、必须关联、原因三个关键字段。

**触发点**：
- 积累：/learn 命令中新增"关联信号"检测（"每次提到...都要..."、"凡是涉及...必须..."）
- 检查：completeness-checker agent Section E（Phase 3 并行验证）
- 健康：ground-check 新增第 8 维度（循环/矛盾/过期检测）

**设计决策**：
- 不新建文件，复用 learned-rules.md
- 不新增 agent，扩展 completeness-checker
- 非阻断，仅 warning
- 参与规则晋升生命周期（graduation）

**Why:** 解决"赠金查询必须过风控"这类约定俗成规则在 BRD→PRD→TRD→代码全链路遗漏的问题。

**How to apply:** 当用户在对话中提到"A 必须配合 B"、"别忘了 X"这类隐式关联时，/learn 应识别为关联触发规则类型。
