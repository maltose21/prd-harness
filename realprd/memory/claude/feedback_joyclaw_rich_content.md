---
name: feedback-joyclaw-rich-content
description: JoyClaw 获取 JoySpace 文档时必须主动补全富内容（图片/颜色/评论/合并单元格/嵌入对象），已写入 skill
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 292f119c-c240-42a4-8407-d40dc3ffc717
---

JoyClaw 返回的 markdown 会丢失图片、颜色标注、评论/批注、合并单元格、Board 布局等富内容。获取 JoySpace 文档时必须使用完整消息模板要求返回所有富内容，并按补全流程逐项检查。

**Why:** 2026-06-10 获取 BRD 时发现 JoyClaw 首次返回纯文本无图片，丢失了关键的交互示意图和配置界面截图。

**How to apply:** 已更新 `~/.claude/skills/joyclaw/SKILL.md` 的 1.1/1.2/1.3 章节。每次通过 joyclaw 获取 JoySpace 文档时自动生效。相关 skill: [[joyspace-api-kit]]
