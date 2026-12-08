---
name: sep-architecture-mapper
description: 判定积分商城/京豆生态需求落在哪个仓/部署单元——识别能力分布、跨仓调用链、迁移状态、重叠能力冲突。覆盖 jd-sep（22模块→7部署WAR）、fin-point-mall、point-shop/sep、point-shop/sep-score、京豆余额底座（门面 jifen-soa→账本 jingbean-core）等 23 仓生态。/extract、/draft 确定仓库边界、或问"这功能在哪个仓/积分余额落在哪/新老系统怎么交互"时用。只判架构归属，不做能力加载（那是 knowledge-loader）、不出技术方案（那是 solution-design）。
when_to_use: |
  - 架构查询："这功能在哪个仓/部署单元""新老系统怎么交互""积分余额/京豆落在哪"
  - /extract、/draft 架构接地：需求落哪个仓/部署单元、跨仓调用方向、接口边界
  - 迁移状态查询："哪些能力已迁移""灰度切换进度"（兑换单 jd-sep→fin-pm 灰度白名单）
  - /distill 遇到架构相关信息需结构化归属
user-invocable: false
effort: max
allowed-tools: ["Read", "Grep", "Bash"]
---

# sep-architecture-mapper — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `domains/finance/skills/sep-architecture-mapper/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
