---
name: must-ask-usage-logic-for-new-inputs
description: BRD引入新数据输入(标签/字段)但未写使用逻辑时，必须追问具体使用方式和判断规则
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42dcb3e7-58fe-4716-9657-9c77e5b0dac5
---

当BRD引入一个新的数据输入（如标签、字段、参数）但只说了"用来做X"却没写具体使用逻辑时，必须追问：标签值含义是什么？怎么映射到业务判断？取值范围？无值时怎么处理？

**Why:** BRD说"根据购买频次/第几单设置多档上浮比例"，引入了频次标签，但没写：标签值代表什么（累计次数？时间窗口内次数？）、值怎么映射到"第几单"、标签无值时怎么处理。这些不追问就无法写出可执行的PRD。

**How to apply:** Phase 1提取时，对BRD中每个新引入的外部数据源/标签/参数，检查是否写明了：(1)值的含义 (2)值到业务判断的映射规则 (3)缺值/异常值处理。任一缺失即生成[产品]追问。

关联：[[feedback_must_ask_selection_logic]] [[feedback_boundary_exception_must_ask]]
