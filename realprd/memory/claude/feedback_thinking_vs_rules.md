---
name: thinking-vs-rules
description: prd-thinking-extractor 提取的是产品思维模式（如何思考需求），不是具体业务规则
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 244996f2-eedc-4d67-b5bc-88c0ca8eeed5
---

prd-thinking-extractor 的产出是**产品思维模式**，不是具体业务规则。

**Why:** PM 明确指出"规则维度是 PRD 内容，不应该加入知识库"。具体规则已经通过代码实现并沉淀在 Core 层知识库中。skill 要做的是提取 PM 的思考方式——遇到某类概念时会展开哪些维度、以什么颗粒度思考、考虑什么边界。

**How to apply:**
- ✅ 正确：`遇到"取整"场景 → PM会追问：方向(向上/向下/四舍五入)、在哪一步取整、精度多少`
- ❌ 错误：`本金向上取整为整数`（这是具体规则，属于PRD/知识库内容）
- ✅ 正确：`遇到"比较"场景 → PM会追问：比什么字段、向哪个方向、无匹配怎么办`
- ❌ 错误：`固定档位选取规则：本金>=当单金额取最小档`（这是具体规则）

提取的颗粒度是"思考框架"：触发概念 → 思考维度清单 → 需求颗粒度标准。
