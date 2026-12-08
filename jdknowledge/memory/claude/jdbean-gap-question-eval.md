---
name: jdbean-gap-question-eval
description: "京豆项目\"需求缺口检测+追问准确性\"的 eval 资产与优化结论——判断模糊需求缺口并问准问题的能力已验证可用"
metadata: 
  node_type: memory
  type: project
  originSessionId: 1016fd01-30eb-4d7a-87d6-7b32a86d4b05
---

# 京豆 PRD 需求澄清能力（eval 验证）

**事实**：2026-06-22 以外卖SKU返豆(京me群10227492202)为锚定 case，建了 eval 优化 extract-pipeline 的"判断需求是否有缺失 + 问出准确问题"能力。base→R3 三轮：anchor 0.595→**0.96**，held-out(直播发豆)0.25→0.955，过期提醒 0.87→0.96。precision 全程 1.0、零过度追问。

**Why**：PM 想验证"业务给模糊BRD时，AI 能否像 PM 一样判断缺口、问准问题，保证 PRD 准确"。结论=能，AI 增强PM(吃掉缺口识别+问准+查KB)，但替不了决策(成本谁担/要不要做)。

**How to apply**：
- eval 资产在 `docs/training/eval-gap-questions/`（brd/ gold/ sut-prompt grader-prompt eval-workflow.mjs RESULTS.md SUMMARY.md）。新需求来时丢进 brd/、写 gold、跑 workflow 即可量化澄清能力、防过拟合。
- 优化全落在真实文件(对 /extract 直接生效)：extract-pipeline SKILL(交付契约+因子落地律+发放四必问)、requirement-type-spines(Step7失败双路由+F2[产品]+中台接入参数归属矩阵+发放/返豆四必问)、requirements-dimensions(D2关键词触发)、CLAUDE.md(双归属拆facet)。
- 三个最高杠杆修复模式（可复用到同类优化）：①**交付契约**(空输出/旁白即终态=头号杀手，强制"写盘=唯一成功标准"+"越模糊越多问")②**因子落地律**(识别的因子必须落成追问，不准只在分析段打勾)③**路由参数归属矩阵**(中台接入需求别把产品决策一刀切下放[业务])。
- harness 教训：grader 不要 inline 携带变长 SUT 产出(会 stall)，让 SUT 写文件、grader 读文件+限长输出。
- **2026-06-23 与 Core 审计交叉验证**：Core 修正后用同 harness 实跑(anchor + 退款有效期 holdout-4-refund)，anchor 0.975 无回归、4 跑零 stale echo、KB-fidelity 0.95-1.0——证明 extract 读修正后 KB 不复述旧说法(90天/无有效期/独立台账)。见 [[jdbean-core-extraction-audit]] 三遍验证。

相关：[[jdbean-prd-framework-trained]]、[[knowledge-no-prd-content]]、[[jdbean-core-extraction-audit]]
