---
name: leader-skill-and-adversarial-acceptance
description: "leader skill(全局)用法 + \"造缺陷样本盲审\"验收法——规划改造/验收方法论产出时复用"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 3d0529dd-a787-402a-87a1-5ca1c9977405
  modified: 2026-07-27T06:48:02.671Z
---

**leader skill** 装在全局 `~/.claude/skills/leader/`(SKILL.md + references/anatomy.md + style.md,源 github.com/KKKKhazix/khazix-skills)。用途:把模糊想法拆成"目标任务书"。核心心法=**目标七问**(①Why②Done③Proof④反作弊⑤Bounds⑥Trade⑦Unknown),灵魂是④反作弊(堵死达标最偷懒的解法)和⑥取舍(冲突保谁)——作者花最久想明白的两条,也是"Harness 比 Goal 本身更重要"。

**它为谁设计**:代码执行 agent 撒手长跑(几小时无人盯),验收全是机器可判命令(明卷+暗卷+反向验证)。**载体(独立任务书节点)是为撒手长跑而生**——搬到"每节点人评审"的流程里会水土不服。**结论:偷心法(尤其④⑥),别偷载体。**

**分型**:能写机器验收命令=执行型(全套);改方法论文档/文风/体验类=**半托型**(验收退化成抽查点+人亲验,别硬凑命令)。

## "造缺陷样本盲审"验收法(本项目最有效的方法论产出验收法)

验一个"审核者/检查器"到底是不是橡皮图章,机器测试(测字符串在不在)证不了,靠这套:

1. **造两份样本**:一份埋 N 类已知缺陷(每类对应审核者一个维度)、一份对齐真实结论的干净版。
2. **起干净上下文的独立 agent 盲审**(不是知道答案的人批卷,leader 铁律"执行者不能自己批卷")——用被验审核者的指令当审核逻辑,context:fork。
3. **判据**:缺陷侧报得出 + 干净侧不误杀 = 成立。
4. **最强信号**:审核者**纠正出题人的错误假设**(如出题人拍脑袋以为 release 有某能力、审核者 grep 代码证明没有)——证明它独立查证、不信一面之词,橡皮图章绝做不到。

真实用例(2026-07-27 验 extract-reviewer):埋 4 缺陷报出 3 真,第 4 个是我自己拍脑袋埋错的、被审核者用代码纠正。见 [[sepknowledge-extract-reviewer-added]]。

**Why**: leader 的"只说做了不算,要贴实际输出"——审核类产出的真质量是语义判断,只有实跑缺陷样本能证伪。
**How to apply**: 以后做/验任何"独立审查者"(reviewer/checker/闸门)时,先造缺陷+干净两样本盲审再算完成;规划改造任务本身可用 leader 出半托型任务书。
