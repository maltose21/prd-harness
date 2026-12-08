---
name: validation-needs-raw-env0-input-not-pipeline-output
description: "验证需求分析引擎的召回,必须用环0原始BRD输入,不能用extract已加工的v1产物——后者是高水位成品,测召回是畸形标尺"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e2d8da94-82da-48d4-8a66-3d1423da185e
---

# 验证召回要用环0原始输入,不是pipeline产物

为 RealPRD 需求分析引擎做"时序留出验证"(测失效模式库能否在环0 发现后置才暴露的问题)时,**喂给盲跑的必须是环0 原始 BRD 输入,不能是 extract pipeline 已经加工过的 v1.md**。

**Why**:2026-06-26 跑时序留出验证,我用 docs/prd/PRD-2026-007/extract/v1.md 当"环0输入"喂盲跑。但 v1.md 本身已经是现有 extract-pipeline(含 Step2.5 类型路由/CN5逆向闸/scope-filter/Q1-Q4追问)跑出的**高质量成品**——它已经判了决策类、过了CN5、生成了4条追问。拿它当"环0原始输入"去测"能否重新发现缺失",标尺是畸形的:测的不是"环0能否发现问题",而是"能否超越一份已经很完整的v1"。盲跑agent因此纠结到产出null(连续两轮run_valid=false)。真值(v2/v3才补出的)是v1高水位之上的增量,本就极难只靠环0信息发现。

**How to apply**:
- 验证召回,真正的环0输入 = BRD 原文/原始需求材料(v1.md 顶部"源:【BRD】..."指向的那份),不是 extract/v1.md。
- 若拿不到BRD原文,诚实承认"现有语料的v1已是加工产物,无干净环0输入",验证降级为"增量发现能力"测试并显式标注,不冒充召回。
- 连续多次workflow agent失败时,先怀疑验证设计本身(标尺/输入选错),而非反复修agent或重跑——根因常在设计层。
- 关联 [[requirement-analysis-engine-corrected-direction]] [[validation-over-architecture-purity]]。终验探针6早警告过"藏正文不干净/14份是成熟PRD非环0产物",我当时记了却没在执行时落实。
