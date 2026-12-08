---
name: must-clarify-computation-order-and-display-precision
description: 多步计算公式必须追问中间步骤取整顺序，所有展示字段必须逐一确认精度
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42dcb3e7-58fe-4716-9657-9c77e5b0dac5
---

BRD/需求中包含多步计算公式（如先算A再用A算B）时，必须追问每一步的取整/精度规则和计算顺序。所有向用户展示的数值字段必须逐一确认精度。

**Why:** PRD-2026-005中，本金=当单金额×(1+上浮比例)再算赠金=本金×赠金比例。PM修订版明确"本金先向上取整，再用取整后本金算赠金"。我只写了公式但没追问取整顺序，也只确认了赠金精度漏了本金精度。计算顺序不同结果不同（如100.5×0.01=1.005 vs 101×0.01=1.01），研发实现会和产品预期不一致。

**How to apply:** 
1. 遇到多步公式时，追问："中间步骤是先取整再进入下一步计算，还是全部算完统一取整？"
2. 遇到向用户展示的数值字段时，逐字段确认精度，不要只问其中一个。
3. 附带一个完整计算举例（从输入到每步中间值到最终展示值），验证理解一致。

已同步写入 harness：
- extract-guide.md 新增"计算公式不完整"+"展示精度未逐字段确认"模糊检测规则
- draft-template.md 新增"计算规则写法要求"
- modules/recommendation.md 新增 RD9(计算精度)+RD10(展示精度) 维度

关联：[[feedback_must_ask_selection_logic]] [[feedback_must_ask_selection_detail_logic]]
