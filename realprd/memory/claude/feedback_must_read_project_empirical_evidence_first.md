---
name: must-read-project-empirical-evidence-first
description: "设计RealPRD改进方案前,必须先读项目自己的实证文件(SYNTHESIS-cross-prd/PHASE-C-diff-proposal),别用手挑小样本覆盖大样本实证"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e2d8da94-82da-48d4-8a66-3d1423da185e
---

# 设计改进前必读项目自己的实证文件

为 RealPRD 设计方法论改进时,必须先穷尽项目内已有的"实证分析文件",再动手设计。不能只凭对话+少数手挑案例就立种子清单/价值排序。

**Why**:2026-06-25 为"需求分析引擎"写 design doc 时,我用了对话 + 7份样本 + 2个手挑金样本(越界依赖/数据源空想)立种子清单,并钦定"隐含假设族"为最高价值族。红队对抗验证发现:项目自己有 `docs/prd-sources/SYNTHESIS-cross-prd.md`(20份样本横向实证,我样本的3倍)和 `docs/prd-sources/PHASE-C-diff-proposal.md`,结论直接冲突——头号系统性盲区是 **IDEM幂等(13/15缺)**,其次 SM4失败非对称路由/M-IMPACT早退/CN5逆向辨别/CN1定义视角。我手挑的2个金样本恰好落在 type-spines 自己警告的"决策类过拟合盆地"。用 N=2 手挑覆盖 N=20 实证,是方向性错误。

**How to apply**:
- 改 RealPRD 方法论前,先 grep/读 `docs/prd-sources/` 下的 SYNTHESIS-*、PHASE-*、checkpoint-*、thinking-prd-* 汇总文件。
- 价值排序/种子清单必须以项目最大样本量的实证为准,手挑案例只能补充不能覆盖。
- 警惕"过拟合盆地":type-spines §五已明示"7份样本6份决策类=过拟合来源",任何新设计若证据集中在决策类/推卡,先自问是否欠采样状态流转/消费写/展示。
- 关联 [[requirement-analysis-pivot]]。SYNTHESIS 核心论断"不是框架缺模式,是Reviewer强制力不够"对"需求澄清前移"只对一半:它治PRD写作期盲区,PM转向治的是BRD输入期,是新链路,但播种必须复用SYNTHESIS的实证排名。
