# PRD-2026-016 流程指标

## Phase 1 (/extract)
- 轮次：v1 → v2（clist审核修F1严重）→ v3（PM答Q2重定义M4）
- 需求点：1（bplus 三方促销成本分摊）
- gap 判定：要改底层（对抗+清单审核已过）
- [产品]问题：2（Q1 只做现金 / Q2 京东价可手改公式不变，均PM当场答）
- extract-reviewer：v1 有1严重(F1同闸耦合)+2一般+2提醒，全修入

## Phase 2.5 (/design)
- 五段证据链 + reasoning + adversary
- 对抗Round1：1致命洞(D1加价购平行入口不过校验)+3中洞+2小洞 → 步内loop修复(未翻判定)
- 真代码改动 M1/M2/M2b/M3/M4；纯配置/现成 C1/C2/C3

## Phase 2 (/draft)
- Writer-Reviewer：1轮收敛
- Reviewer判定：**L1，严重findings 0，D8上游风险9条全闭环，D7双A**
- 应用F1(字段级取值范围)+F3(金额校验举例)微调

## Phase 2.7 (/prototype)
- 渲染路径：A/B 真实渲染（fed.shop-brand + playwright，非手写）
- 6帧全状态：入口/自营三方/POP三方/校验失败/空态/成功反馈
- 真图存证：每帧 png+html（含真实 el-* 组件）

## Phase 3 (/deliver)
- 裁剪：draft v1 → final.md（去分析/溯源，风险硬保留）
- 双版：final.md + final.docx（pandoc，7张原型图嵌入）
- 2维验证：
  - language-compliance：初查7处软技术术语(后端/透传/落库等)，已全部修正 → 通过
  - completeness-checker：**通过，F/G/H 三维严重findings 0**；G维资损风险7条+salePrice副作用全闭环、缓解一起留、0泄漏
- 状态：✅ 交付版就绪，待PM终审 + /harvest 建档
