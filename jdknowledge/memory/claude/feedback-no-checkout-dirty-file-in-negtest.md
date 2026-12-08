---
name: feedback-no-checkout-dirty-file-in-negtest
description: 负向测试/临时改文件后，绝不用 git checkout 还原有未提交改动的文件——会连带删掉别人的工作
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 7e9d0ac0-f466-4887-8a17-052d9aa1fe5f
  modified: 2026-08-16T07:52:32.628Z
---

做负向测试（临时往文件插内容验证测试能抓到）后，**绝不能用 `git checkout <file>` 还原**，如果该文件本身带未提交改动，checkout 会把那些改动一起还原掉。

**Why:** 2026-08-16 /fuck-goal 会话中，为验证一致性测试的新坏链扫描规则，往 commands/ask.md 追加了一行坏链，然后 `git checkout commands/ask.md` 还原——而 ask.md 当时有上一轮会话的未提交改动（jdbean- 前缀 + Skill 工具）。这次侥幸被某机制救回（M 标记恢复了），但差一点丢掉别人的工作。CLAUDE.md 硬纪律也明确要求"运行 git checkout/restore/reset 等可能丢未提交改动的命令前先 git status"。

**How to apply:** 负向测试要还原自己加的内容时，用以下任一安全方式，而不是 git checkout：
1. 只删自己加的那一行：`sed -i '' '$d' file`（删最后一行）或精确 Edit 删掉；
2. 先 `cp file /tmp/bak && ...测试... && cp /tmp/bak file` 备份恢复；
3. 干脆在 /tmp 造一个临时文件做负向测试，不碰真实文件。
运行任何 checkout/restore/reset/clean 前，先 `git status --short <file>` 确认它没有未提交改动。
