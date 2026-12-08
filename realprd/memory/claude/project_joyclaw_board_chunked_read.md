---
name: joyclaw-board-doc-chunked-read
description: JoyClaw 读大型 JoySpace 文档（pageType=13）机制——bridge 120s 超时已修复，现用 --timeout 一次性读全文，全文落 /tmp 可直读
metadata: 
  node_type: memory
  type: project
  originSessionId: 69df02ee-8847-4f88-90b3-8cb22224ee16
---

JoyClaw 读大型 JoySpace 文档（pageType=13）的正确姿势（2026-06-23 更新，旧的"分章节读"已被根治）。

**机制（两个关键事实）**：
1. **bridge 已支持 `--timeout`**：`~/.claude/skills/joyclaw/joyclaw-bridge.mjs` 的 `send` 命令原硬超时 120 秒（`RESPONSE_TIMEOUT_MS`），大文档必失败返回空。2026-06-23 已加 `--timeout <ms>` 参数（默认仍 120s，向后兼容；改动点：send case 解析 `--timeout` → 透传给 sendMessage → _request 的 opts.timeout）。读大文档传 `--timeout 540000`（9分钟）一次性读全文，不再需要分章节。
2. **全文落本机 /tmp 可直读**：joyclaw agent 读文档后会把完整一手全文写到 `/tmp/joyspace_doc_<pageId>.md`，该 /tmp 与本机**同一文件系统**，主会话可直接 Read。所以 joyclaw 回复 JSON 即使因 context 上限截断只回摘要，全文仍在 /tmp 完整可取——回复 JSON 只用来确认成功，正文从 /tmp 读。

**How to apply（批量抓取标准流程）**：
1. 每份用临时 session key + `--reset-after`（避免堆进主会话拖慢），加 `--timeout 540000`。
2. 调用后从 `/tmp/joyspace_doc_<pageId>.md` 复制全文到项目目录。
3. 批量时写循环脚本后台跑（macOS 无 `timeout`/`gtimeout`，靠 Bash 工具自身超时或脚本逐份串行），用 Monitor 盯日志关键行（✅/⚠️/ALLDONE）。joyclaw 单 gateway，串行抓不要并发抢单 agent。
4. 失败件（0字节/无 /tmp）单独重试；脚本断点续传："已有非空 .full.md 则跳过"，可安全重跑。

**实测**：2026-06-23 一次抓 20 份核心 PRD/BRD（E卡/礼品卡/超市卡/健康卡/购物卡/POS），540s 超时下 20/20 成功，最大一份 44KB（之前 120s 默认下大文档约 120 秒整必失败）。

相关记忆：[[joyclaw-rich-content]]、[[daily-joyclaw-unified]]
