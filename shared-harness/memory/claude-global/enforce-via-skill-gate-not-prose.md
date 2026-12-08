---
name: enforce-via-skill-gate-not-prose
description: "用户要\"从 skill 层面杜绝\"某类问题时，加机器门禁/准入脚本，不是改模板文字提醒执行者"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c710fd48-3191-46a7-a54d-a82f6816a889
  modified: 2026-12-07T06:41:27.439Z
---

用户反复遇到"PRD 评估报告内容太少/简略"，根因是执行者照精简模板写 + 主观判断"需求简单就可以短"，把逐条判定、证据备查、待确认、过程失误这些明细折叠成了三行账本汇总。

用户纠正的核心诉求：**要从 skill 层面杜绝，不是靠执行者自觉、也不是只改模板文字。**

**Why:** 光改 merge-template 的句子没用——执行者还是能"机械照抄"把明细折叠。真正杜绝要靠**准入脚本硬拦**：报告里每个改造点（含细规则）必须逐条出现在「逐条判定」章节，缺一个就拒绝 finalize。机器门禁比任何文字提醒都可靠。

**How to apply:** 用户说"从 skill 层面杜绝 / 别再让我遇到 X 问题"时，默认动作是：(1) 找到这个 skill 的准入脚本（check_*、finalize、selfcheck 这类），加一道确定性检查拦掉坏产物；(2) 补一个负向测试证明"坏产物会被拒、好产物能过"；(3) 最后才考虑改模板骨架，让执行者照抄也对。只改 prose 不门禁 = 没修。参见 [[clarify-single-vs-process-fix]]。

本次已落地的具体门禁：`prd-eval/scripts/check_eval_bundle.py` 的 `check_per_item_verdicts`——报告缺「逐条判定」节、或某改造点标题没逐条出现，finalize 准入直接拒绝。
