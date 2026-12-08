---
name: aprd-no-unverified-tech-mapping
description: APRD不能写入PM无法验证的技术映射（类名/接口名/调用链路），这些归研发TRD
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 42dcb3e7-58fe-4716-9657-9c77e5b0dac5
---

APRD/产品文档中不能写入PM无法亲自验证的技术映射信息（策略类名、RPC接口名、代码调用链路、字段名），即使这些信息来自知识库。

**Why:** 知识库中的代码映射可能过期或不准确，PM无法验证对不对。如果写进APRD，研发会当成"产品确认的技术方案"直接引用到TRD，错了也不质疑——用产品文档的权威性背书了未经验证的技术假设。

**How to apply:** 
- APRD只写PM能确认的内容：业务规格（计算步骤、精度、边界）、数据来源（业务语言描述"从礼品卡系统查"）、验收用例
- 代码级映射（改哪个类、调哪个接口、字段怎么对）归研发TRD
- 如果需要在技术评审中讨论，放在"待产研讨论"section，明确标注"以下来自代码分析，需研发确认"

关联：[[feedback_no_code_mapping_in_prd]]
