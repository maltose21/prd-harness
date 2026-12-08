---
name: sep-prd-metrics
description: |
  给"AI 生成 PRD"流水线做质量/采纳/效率监控，产出精美离线 HTML 报告。
  数每篇 PRD 被 Reviewer 纠错几次（按 🔴🟡🟢 严重度）、最终质量层级 L0/L1/L2、Writer-Reviewer 收敛几轮、是否被采纳、烧了多少 token/时间/成本，重放当前交付版硬闸，并把每条纠错归到 6 类成因（输入不准/skill弱/知识库缺/规划弱/PM偏好/闸门未覆盖）。
  当用户说"PRD 质量监控"、"纠错率"、"采纳率"、"token 耗时"、"生成监控报告"、"PRD 流水线烧了多少钱"、"哪类错最多"、"PRD 质量趋势"、"复盘 PRD 生成质量"，或想量化评估 AI 产出 PRD 的质量/成本时触发。即使没明说"监控"二字，只要是想统计/复盘/归因 PRD 生成流水线的质量或开销，就用本 skill。
  未来跨产品线复用（不写死单一业务线，项目根参数化）。不生成 PRD 正文（那是 /draft、/deliver）、不做需求提取（那是 /extract）、不写知识库（那是 /harvest）。
when_to_use: |
  - 用户想量化监控 AI 生成 PRD 的质量：纠错次数、严重度分布、质量层级、Writer-Reviewer 轮数
  - 用户想看采纳情况：哪些 PRD 交付了、终版重跑了
  - 用户想算成本/效率：流水线烧了多少 token、多少钱、多长时间，按 PRD 归属
  - 用户想归因：纠错主要来自哪类成因（输入/skill/知识库/规划/PM偏好/闸门）
  - 用户要一份可视化监控报告（离线 HTML），给团队/领导看流水线健康度
effort: max
allowed-tools: ["Read", "Write", "Bash", "Grep", "Glob"]
---

# sep-prd-metrics — Codex Skill Bridge

本文件是 `.codex-plugin/plugin.json` 使用的根级 skill 入口桥接。

Canonical source: `common/skills/sep-prd-metrics/SKILL.md`

执行本 skill 前，先读取 canonical source，并以 canonical source 的完整流程、约束、工具边界和输出格式为准。本桥接文件不维护独立流程，避免 common/domains 双层 skill 在 Codex 官方 `skills/` 入口下漏发现。
