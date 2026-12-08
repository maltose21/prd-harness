---
name: sepknowledge-fake-gates-doc-vs-impl
description: "sepknowledge 假闸漂移复盘：两道闸早被 commit 删、文档滞后仍宣称有；2026-08-04 已同步文档+补齐三阶段登记"
metadata: 
  node_type: memory
  type: project
  originSessionId: 46ada4ca-18b2-493e-8ebe-b18bc100669e
  modified: 2026-08-04T14:20:40.299Z
---

2026-08-04 读《Graph Engineering》PDF 评估项目对抗性质量，亲自核对 hook 脚本，发现"文档声称有闸、脚本里没实现"的漂移。**追查后真相：闸不是没建，是早被 commit 57b5f65（8-3）删了，文档滞后没跟上**：

1. **原型真实渲染硬闸（el-* 检测）** — CLAUDE.md/prototype-generate SKILL/prototype.yaml 多处写「hook 查 html el-*=0→block」。实际 `validate-prd-write.sh` 无此检测（Check9 只查 png 存在，第117行自认拦不了真伪）。el-* 是"查AI质量判断"型闸，被 PRD-013 vendor 真组件库到虚构页绕过，已按 `_meta/gate-design-principles.md` 定为反面样板删除。
2. **提问执法 Step4.5** — CLAUDE.md 列为第6类 hook「Stop 数 AskUserQuestion=0 告警」。hooks.json Stop agent 只有 Step1-5、无计数；且 agent 仅 Read/Grep/Bash，技术上回溯不了调用次数。同属"查质量判断"型，已删。

**Why:** 正是 PDF 核心警告——"节点互相引用'我们有闸'，没人碰现实核实"=自嗨机器。CLAUDE.md 甚至自相矛盾：行173 说"已删"、行182 又列为现役 hook。

**2026-08-04 已修（PM 说"动手"）：**
- 文档同步现实：CLAUDE.md:182 + prototype-generate SKILL 3处 + prototype.yaml 3处，把"会被硬闸block"改为诚实表述（保留"不许手写"PM硬规则+"留html存证"，执行力改为 completeness-checker+PM 人工核）。全局 grep 无残留虚假硬闸声称。
- 顺带治两个 reviewer 的"三阶段隔离"名不副实（原只有阶段1/2）：**不是改名而是补齐真实第三阶段**——prd-reviewer 阶段3=D8(读上游design做风险闭环，本就存在只是没登记)；extract-reviewer 阶段3=上游材料闭环(把D2里"回原始材料查漏没漏需求点"提升登记，对称D8)。两者现各有阶段1/2/3执行段+三张报告表。全项目测试 9 suites 0 failed。

**How to apply:** ① 依赖某 hook 硬拦截前先 grep 脚本确认真存在，别信 CLAUDE.md 描述。② 加任何硬闸前过 `_meta/gate-design-principles.md`：查"客观结构部件"可硬block，查"AI质量判断"必被Goodhart绕、只能WARN/交人。③ el-*/Step4.5 已定性反面样板，**不要重建**。

关联 [[sepknowledge-flow-gate-gaps-2026-07]]、[[sepknowledge-adversarial-quality-status]]。
