# 03-analyze/flow-analysis.md — 真实生成流程重建

## 真实流程（对照项目理想链 extract→design→draft→deliver）

```
extract（09-20 09:40–10:05，25分钟）
 ├─ card-extract-pipeline ✅（真 invoke）
 ├─ Agent:Explore 代码深查 ✅（1次，57万ms/13万token）
 ├─ card-brd-logic-critic ✅（闸门1）
 ├─ card-reality-gap-checker ✅（闸门2，第一轮）
 ├─ card-question-router ✅
 └─ card-scope-filter ×2 ✅
 → PM 四连答+算法纠正（09-20 白天）→ extract v2 收敛

design（09-21 02:32–05:48 前后）
 ├─ card-solution-design ✅ → feature-list-v1
 ├─ card-solution-reviewer ✅ → review-v1（0严重）
 ├─ PM 第2轮（点名关联机制 / "看不懂"降级 / "不推"）→ feature-list-v2
 → 注：card-knowledge-loader 未在 design/draft 阶段重新 invoke（extract 已加载，主流程直接用上下文——省了调用，代价是独立 skill 留痕缺失）

draft（09-21 05:48–09:33）
 ├─ card-draft-pipeline ✅
 ├─ card-prd-writer ✅ → v1
 ├─ card-prd-reviewer ⚠️ 3 次调用收敛为 1 次审查（L604 假成功/L704 模型错误/L720 成功=Round1）
 ├─ card-prd-writer ✅ → v2（吸收 R1 findings）
 ├─ card-prd-reviewer ✅ → Round2（L1 稳固）
 ├─ card-reality-gap-checker ✅ → 对抗闸（3一般+2提醒，F1 复用矩阵改判）
 ├─ card-prd-writer ✅ → v3
 └─ card-prd-reviewer ✅ → Round3（0 findings）
 → loop 收敛：v1→R1→v2→R2→对抗闸→v3→R3，共 3 writer + 3.5 reviewer

deliver（09-21 09:47–10:13）
 ├─ card-deliver-pipeline ✅ → final.md 199 行
 ├─ card-language-compliance ✅（5 处软性技术词）
 ├─ card-completeness-checker ✅（pass）
 └─ card-language-compliance ✅（复检 clean）
 → skill-observer trace 采集（draft 事件曾被并行会话错路由到 011，重新 init 补记）

手改+定稿（09-22 09:53–10:10）
 └─ PM 手写 final.md（84 行）→ AI diff 分析 → PM 三问确认 → trace modify/accept/complete + compute-adoption（19.55%）
```

## 与理想链的偏差

| 偏差 | 性质 | 影响 |
|------|------|------|
| knowledge-loader 只在 extract 调了 1 次，design/draft 复用上下文 | 省调用 | 无质量影响（同会话知识在上下文里）；采集侧少 2 次记录 |
| reviewer 3 次调用=1 次审查（模型故障） | 环境摩擦 | 耗时 +2 分钟，无质量影响 |
| 对抗闸（reality-gap-checker 第二次调用）在 loop 收敛后插入 | **流程增强**（超出理想链） | 抓到 loop 共享盲区 F1——本次最大质量贡献者 |
| trace draft 事件被并行会话切走 | 环境摩擦 | 已补记，数据完整 |
| PM 手改不走 pipeline | **本质形态**：deliver 后 PM 线下手改，AI 只做事后 diff 分析 | 交付终版=人工版；采纳率 19.55% |

## skill 成功率

23/24 步成功（1 步模型故障重试成功）。无 Unknown skill、无走错流程。全阶段都是真 invoke Skill 工具（非手写执行）——本 session 是 pipeline 执行最规范的一次。
