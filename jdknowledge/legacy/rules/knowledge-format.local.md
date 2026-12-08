---
name: knowledge-format
enabled: true
event: file
pattern: applications/.*/knowledge/product-cognition\.md
---

产品认知层知识库文件应保持可检索、可溯源、可判成熟度：优先使用模块概述、业务规则、业务流程、上下游依赖、历史坑与已排除方案、待定事项等标准段落；历史文件可使用定位/规则 PM 认知/上下游关系/待沉淀等语义等价标题。若暂无 PM 一手输入，必须明确标注“待 PM 沉淀/待确认/骨架/代码实证候选”，不得冒充 [已确认]。每条确认知识附 provenance（来源 / 提取方式 / 确认人+时间 / 置信度）。禁止在产品认知层包含代码实现细节（Java 类名、接口签名、完整代码片段、性能精确值）——这些属 `applications/<repo>/knowledge/` 代码真相层（responsibilities/api/events/data-model/common-risks/business-rules）。

> 适配层薄规则 · 完整标准见 `common/knowledge/standards/knowledge-format.md`
