# PRD-2026-032 产物清单

| 阶段 | 产物 | 内容 | 留痕质量 |
|------|------|------|---------|
| 环0 | extract/env0-raw-brd.md | BRD 原文（飞书一句话需求） | ✅ 原文留存 |
| extract | extract/v1.md | 首版提取（Q1/Q2/Q4 追问） | ✅ |
| extract | extract/v2.md | 收敛版（Q1/Q2/Q-new/Q4 全锁）+ 对抗性自检举例 | ✅ |
| extract | extract/answers.md | PM Round1+2 回答原文 | ✅ 逐字留痕 |
| design | design/feature-list-v1.md | 功能点清单（F1 选档规则/F2 生效范围）+ @reasoning | ✅ |
| design | design/review-v1.md | feature list 独立审核（1 一般 3 提醒） | ✅ |
| draft | draft/v1.md | 产品版 PRD v1（含 @reasoning + 溯源 + 读取清单） | ✅ |
| draft | draft/v2.md | 守门规则并入版（Round4 纠错） | ✅ |
| draft | draft/review-log.md | Reviewer Round1（F-1 假等式发现）+ Round2（守门复验）+ 各轮读取清单 | ✅ 双轮留痕 |
| draft | draft/corrections.md | PM Round4 纠错录入（守门规则解析+深查定性） | ✅ |
| deliver | deliver/final.md | 交付版（含守门规则，资损块已按 PM 反馈裁掉） | ✅ |
| 过程 | process/metrics.md | 四阶段指标台账 | ✅ 逐阶段更新 |

## 留痕机制评估

- 读取清单：draft v1/v2 正文尾部有 [读取清单]（Writer），review-log 有 Reviewer 两轮读取清单 → ✅ 已落地（本会话生产）
- answers/corrections 双账：PM 逐字原话均留存 → 复盘时「用户说了什么」不靠 transcript 也能对
- 缺口：S1 会话的 draft→deliver 环节 PM 反馈「去资损块」未录入 corrections.md（当时会话死亡，S2 重裁时直接落实在 deliver 里，corrections.md 无此条）——metrics.md 也未记该反馈
