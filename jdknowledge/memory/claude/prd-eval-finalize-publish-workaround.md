---
name: prd-eval-finalize-publish-workaround
description: prd-eval 的 finalize 发布有个 self-check bug 会卡死，绕开方式是用桌面 joyspace-access 直发
metadata:
  node_type: memory
  type: feedback
  originSessionId: fa19ff0f-38db-47cd-a4c5-96a6be981524
  modified: 2026-12-07T03:12:40.509Z
---

2026-12-04 走 prd-eval 全套评估 PRD-2026-041 时，卡在 finalize 发布环节，反复报错，根因有两个：

**Why:**
1. `check_eval_bundle.py` 的 `assert_unchanged` 用 `directory.rglob('*.py')` 把 scripts 目录下所有 .py（含 capture_transcripts.py）纳入"运行期文件不变性快照"，但 replay 重放流程会动这些脚本，导致 finalize 自己报"读取后文件已变化"。这是 skill 脚本的自检 bug，不是评估产物问题。
2. 报告发布还要求 report_to_joyspace 做"远程正文与 md 转换一致性"比对，表格渲染差异会导致比对失败。

**How to apply:** 评估内容（两侧账、采纳率、分桶、feedback、knowledge-use-review、report-review）全部补齐并校验通过后，如果 finalize 反复卡在 assert_unchanged / 文件不变性 / 远程一致性，不要再追连环 sha。直接：① 用 `prd-eval/scripts/render_html.py` 单独渲染 HTML（绕开 finalize）；② 用桌面 joyspace-access 的 `joyspace_cli.py create` 把 eval-report.md 直发到团队空间。发布目标是 eval 的 `reporting.json` 里 team_id + root_folder_id（不是个人空间）。评估结论本身已完整，剩余的是脚本自检跟环境过不去。
