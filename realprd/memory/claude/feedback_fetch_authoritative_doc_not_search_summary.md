---
name: fetch-authoritative-doc-not-search-summary
description: "断言\"某字段/功能是不是官方的\"时必须WebFetch官方页面本身,不能拿WebSearch摘要或本地缓存文档当准"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 9847946a-93dd-433c-b18a-d14e3a824ebc
---

断言"X 是不是官方规范的一部分"这类事实性判断时,必须 WebFetch 官方文档页面本身来核实,不能用 WebSearch 返回的摘要片段、也不能用本地插件缓存里的旧文档当依据。

**Why:** 2026-07-14 用户问 Claude Code skill 的 `effort` frontmatter 字段。我先凭本地缓存的 skill-development 文档、又凭 WebSearch 摘要,两轮都断言"effort 不是官方字段"。用户直接贴出官方页面 https://code.claude.com/docs/zh-CN/skills 的截图,`effort` 白纸黑字在列(默认"继承自会话",可选 low/medium/high/xhigh/max)。搜索摘要给的字段列表是不完整/过时的,本地缓存文档也是旧版本,两个来源都把我带偏,连续错两次。

**How to apply:** 只要结论形如"这是/不是官方的""官方支持/不支持X""标准字段有哪些",且用户可能据此做判断——先 WebFetch 权威页面原文再下结论。WebSearch 摘要只用来找到页面 URL,不用来当事实依据。本地 ~/.claude/plugins/cache 里的文档可能是旧版本,同样不可当最新官方规范。宁可说"我去翻官方页面确认"也不要凭二手摘要下死结论。关联 [[speak-plainly-concise-accurate]]。
