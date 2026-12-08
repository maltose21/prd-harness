# 流程还原

## 理想链（pipeline-templates/points-prd-flow-v1）

extract → design(按需) → draft(Writer-Reviewer loop) → prototype(按需) → deliver

## 实际执行链

| 步 | 阶段 | 执行形态 | 用了什么 | 成败 | 产出 |
|----|------|---------|---------|------|------|
| 1 | 输入采集 | Skill 真调用 | joyclaw（临时 session+--reset-after） | ✅ | 慧记内容+大商超原稿 |
| 2 | 知识加载 | Skill 真调用 | sep-knowledge-loader + 11 次 Read | ✅ | 域知识上下文 |
| 3 | **gap 判定** | **主对话手写**（未走 /extract） | 29 条 git/grep 代码取证命令 | ✅ | process/gap-evidence-v1.md（GE-1~GE-5） |
| 4 | draft | Skill 真调用 | sep-draft-pipeline → 3 个子代理（Writer v1→Reviewer→Writer round2） | ✅ | v1+review-report+v2 |
| 5 | prototype | 豁免 | 纯后端无 UI | — | 无（2维验证确认豁免成立） |
| 6 | deliver | Skill 真调用 | sep-deliver-pipeline → 2 个子代理（语言合规+结构完整性） | ✅ | final.md 103 行 |
| 7 | 交付版精简 | **主对话手写**（三轮） | Write×3 | ✅（第 3 次才达标） | 65→50→33 行 |
| 8 | Word 双版 | 手写 | pandoc | ✅ | final.docx（随每版重转） |

## 与理想链的偏差

1. **extract 阶段跳过**：未走 /extract skill（无 extract-pipeline 调用、无 extract-reviewer 审查），gap 判定在主对话内联完成。缓解：gap-evidence-v1.md 存档完整（29 条命令可复算），且会议材料+代码双重验证。风险：extract-reviewer 的五维独立审查（准确/完整/反作弊/取舍/越界）没跑
2. **deliver 后多了"三轮 PM 手动精简"**：deliver-pipeline 的 2 维验证全 PASS 但仍被 PM 连打三枪——验证器管结构/风险幸存，管不了"PM 觉得啰嗦"（形态偏好不在任何闸门里）
3. v2 修复后未跑第二轮 Reviewer 复审（主对话独立核验替代）——L2 达标状态是自报未复核

## loop/失败恢复

- L643 一次工具调用被 PM 拒绝 → 改道重跑成功（摩擦 1 次）
- L739 评估指令首次处理失败（上下文超限+压缩连接拒绝）→ PM 重发
- 无 skill/agent 调用失败（4 Skill+5 Agent 全成功）

## ASCII 流程图

```
慧记URL ──joyclaw──> 会议纪要+原稿
   │
   ├─ sep-knowledge-loader（域知识）
   │
   ▼
[extract 缺位 → 主对话内联 gap 判定]
   └─ 29条代码取证 → gap-evidence-v1.md
   │
   ▼
sep-draft-pipeline
   ├─ Writer v1 ──> v1.md+reasoning
   ├─ Reviewer ──> review-report-v1（L1过/L2未达）
   └─ Writer round2 ──> v2.md（3一般全修）✅无复审
   │
   ▼
sep-deliver-pipeline（prototype 豁免）
   ├─ 语言合规 ✅ + 结构完整性 ✅ ──> final.md(103行)
   │
   ▼
PM 纠错 ×3：太啰嗦→还是啰嗦→给核心框架
   └─ 103 → 65 → 50 → 33 行 ✅
```
