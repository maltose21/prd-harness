---
name: core-sync-lag-risk
description: Core层同步会滞后于代码——文件时间戳新≠内容覆盖到最新代码;判断新鲜度看freshness.yaml的code_ref快照而非文件mtime
metadata: 
  node_type: memory
  type: project
  originSessionId: 18979541-6a43-40cd-b0f6-b9c3b7dbc2bf
  modified: 2026-08-16T07:02:14.432Z
---

# Core 层同步滞后风险（2026-07-13 全面重蒸馏中确认）

**Core 层知识可能滞后于代码，且这个滞后从文件时间戳上看不出来。**

**Why:** 2026-07-13 做全面重蒸馏时发现：现有 core 文件 mtime 是"最近"，但内容其实停在上一轮 `/sync-core` 的旧代码快照。freshness.yaml 显示上轮同步基于 `c31bdc97f (2026-05-28)`，之后代码演进到 `43de5317c (2026-07-01)` 但 core 没跟上——meal-card 因此漏了 6 月下旬"推荐月卡增加校验项"的多个 commit（含"本金+赠金双余额才可扣减月卡"业务门禁）。文件被 harvest/手工编辑碰过会刷新 mtime，但那不代表重新对齐过代码。

**How to apply:**
- 判断某模块 core 新不新鲜，**看 `knowledge/_meta/freshness.yaml` 里该模块的 `code_ref` 快照 vs 代码库当前 HEAD**，不是看文件 mtime。两者 commit 不一致 = core 可能滞后。
- PRD 撰写要引用 core 里某条"代码事实"且该模块 code_ref 落后于 HEAD 时，先对着 core 的 `[core:...]` 指针回源码核一眼，别直接信。
- 全面重蒸馏的有效做法（已验证）：每域派独立 agent **只读代码**重建草稿 → 落盘后才与现有 core diff → 汇总 PM 审 → 合并。独立重建能暴露"拿现有库去代码找茬"发现不了的系统性遗漏（如枚举只列部分值、同步滞后的整批 commit）。
- diff 合并铁律：`[库独有]` 默认保留不删（分"重建漏挖"和"人工知识"两类），行数只增不减兜底人工知识不被冲掉。
- **日历到期≠内容过时（2026-08-16 体检确认）**：freshness ttl 是 `30d or commit_change`。若某模块 `last_sync` 超 30 天但代码库 HEAD 仍等于 `code_ref`（git 证实工作树干净、无新 commit），这是纯日历到期，**不是内容滞后**——走状态机 `stale_to_fresh` 的"PM 确认仍有效"续期即可，不必重跑 `/sync-core`。操作：保留 `last_sync`（上次真实提取日）不变，另加 `last_confirmed: "<今天>"` 字段——直接把 last_sync 改成今天会伪装成"重新提取过"，不诚实。只有 HEAD ≠ code_ref 时才是真滞后，才重跑 sync-core。

关联 [[dual-layer-knowledge-architecture]]。
