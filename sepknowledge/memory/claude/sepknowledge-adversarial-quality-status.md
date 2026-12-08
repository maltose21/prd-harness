---
name: sepknowledge-adversarial-quality-status
description: sepknowledge 对抗性质量机制现状盘点（2026-08-04）与三种验证打法的缺口
metadata: 
  node_type: memory
  type: project
  originSessionId: 46ada4ca-18b2-493e-8ebe-b18bc100669e
  modified: 2026-08-04T08:41:34.343Z
---

2026-08-04 用《Graph Engineering》PDF 的验证器理论评估项目对抗机制现状。

**已有（方向对，比"臃肿 Loop"高一档）：**
- Writer/Reviewer 判断与验证分离；prd-reviewer/extract-reviewer/terminology-verifier/completeness-checker/language-compliance 都标 `context:fork`+Explore 独立上下文（对齐"验证器用全新干净眼睛"）。
- Writer-Reviewer loop：MAX_ROUNDS=3，>=L1 break，不收敛降级落盘（draft-pipeline / solution-design / extract-reviewer 三处一致）。
- 接地机制：codegraph 实锤（solution-design 五段证据链）、原型 png 存在性硬闸、术语表交叉验证。
- solution-design **无 fork**（自认"假独立"边界），是同上下文自审的已知点。

**三种打法缺口（PDF 的对抗式/多视角/评委制）：**
- 对抗式（多个独立怀疑者分头驳同一高风险结论）= **基本没有**。
- 多视角（换角度查）= **半个**（deliver 阶段 completeness + language 两 fork 并行，但查的是不同维度不是同一结论对查）。
- 评委制（多方案打分选优）= **无**。
- **Router 按破坏半径分流检查力度** = 无，目前所有 PRD 一刀切同样审查强度。

**Why:** PDF 核心洞见——图的价值是确定性不是多智能体；验证器要独立+接地；别为图而图（简单需求别套重型对抗）。

**How to apply:** 若 PM 要提升对抗性，候选方向按性价比：① 假闸补漏（见 [[sepknowledge-fake-gates-doc-vs-impl]]，最实）② 高破坏半径结论上对抗式多验证者 ③ Router 分流。注意 PDF 反复强调"别为图而图"，只在资损/越界/架构推倒处加码，简单需求不加。2026-08-04 PM 选"只要分析暂不动手"，均未落地。
