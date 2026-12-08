# 收敛后的可信信号

| 信号 | 值 | 口径 |
|---|---|---|
| 真人互动回合（028） | 13 | 纠偏 4 + 澄清 0 + 其他 9，见 dialogue-summary.md |
| 剔除回合 | 22 | 首条需求 2、非真人 14、跨任务 1、自动重试「继续」9 中含 5 条重叠计数已按 excluded 逐条列明 |
| AI 向用户提问 | 0 | AskUserQuestion=0；249 条文字追问候选全为 API 报文误命中 |
| 活跃时长 | 9.02h（18 个工作块） | 其中 2.97h 与 027 共享；日历跨度不连续，分段见 scan.json segments |
| Skill 工具真实调用 | 4 次 | sep-knowledge-loader×2、sep-extract-pipeline×1、sep-solution-design×1，全部 ok（均在 10-22/10-23 早期会话） |
| Agent 调用 | 20 次（general-purpose 18、Explore 2） | 脚本记 17 ok / 3 fail；其中 seg2 的 3 次为后台 agent，仅启动成功、无完整产出 |
| 独立审核完整报告 | 0 份 | Writer/Reviewer/源事实三节点均 API 错误终止 |
| 文本采纳率 | 4.3%（3/70） | 初版 v1.0 → 终版 v1.3 |
| 语义采纳率 | 88.6%（62/70） | 同上，7 改写 1 删除 |
