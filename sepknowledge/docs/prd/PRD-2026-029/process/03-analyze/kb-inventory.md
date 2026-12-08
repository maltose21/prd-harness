# 知识检索明细

表内短路径：finance/ = domains/finance/knowledge/；common/ = common/knowledge/；
兑换/ = applications/exchange/knowledge/；商品/ = applications/ware-stock/knowledge/。
根目录均为本次sepknowledge项目。全文读取的规则文件实际均不足2000行，读取记录覆盖全文。
18行直接或定段读取未留检索词，如实写未留痕，不假称关键词搜索或已执行知识加载器。
能力图实际定段读865—935行，证据节点在892—912；不是全文读取。
云知识流程先看帮助，应用目录、空间目录、京豆应用检索均未取得本次可用业务知识。
主流程关键词搜索还包括“汪贝|人群包|人群限制|人群定投|不可兑标题”，随后转本地release取证。

| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 人群定投\|汪贝\|SEP | CLI查应用 | 应用目录 | 检索返回 | 无相关命中 | 未采用 | 云知识缺口 |
| 人群定投 | CLI查目录 | 空间目录 | 检索返回 | 无相关命中 | 未采用 | 云知识缺口 |
| 汪贝抵钱 人群定投 活动 京豆 | CLI检索 | app_000001 | 检索返回 | 无相关命中 | 未套用京豆 | 需本地证据 |
| 未留痕 | 直接读取 | _meta/kb-status.md | 全文状态 | 资料TTL到期 | 转release | 新鲜度不足 |
| 未留痕 | 直接读取 | finance/system-overview.md | 全文规则 | 现状与分工 | 参考 | 已过期 |
| 未留痕 | 直接读取 | finance/learned-rules.md | 全文规则 | 历史规则 | 参考 | 无专项命中证 |
| 未留痕 | 直接读取 | finance/product-scope.md | 全文范围 | 只做本方模块 | 应约束范围 | 执行未收窄 |
| 未留痕 | 直接读取 | finance/constitution.md | 全文原则 | 交易底线 | 不改交易 | 无新增资产 |
| 未留痕 | 直接读取 | finance/business-rules.md | 全文规则 | 既有业务规则 | 参考复用 | 过期补证 |
| 未留痕 | 直接读取 | finance/glossary.md | 全文术语 | 业务词义 | 参考 | 需看原图 |
| 未留痕 | 直接读取 | common/business-language-guide.md | 全文指导 | 入参出参举例 | 业务语言 | 未防冗长 |
| 未留痕 | 直接读取 | finance/requirement-type-spines.md | 全文骨架 | 按需求类型写 | 构建底稿 | 颗粒度过大 |
| 未留痕 | 直接读取 | finance/factor-index.md | 全文索引 | 检验因子索引 | 辅助构建 | 非业务实锤 |
| 未留痕 | 直接读取 | finance/requirement-analysis-spines.md | 全文失效模式 | 分析检查点 | 辅助查缺口 | 非业务实锤 |
| 未留痕 | 直接读取 | finance/gap-judgment.md | 全文判据 | 复用或新增 | 查现状gap | 需源码补证 |
| 未留痕 | 直接读取两次 | common/prd-standard.md | 全文标准 | 结构及精简原则 | 写作自检 | 可合并加载 |
| 未留痕 | 直接读取 | 兑换/common-risks.md | 全文风险 | 兑换历史风险 | 参考回归 | 未全量审查 |
| 未留痕 | 直接读取 | 商品/responsibilities.md | 全文职责 | 商品职责边界 | 限定本方 | 未拦角标扩写 |
| 未留痕 | 直接读取 | 商品/business-rules.md | 全文规则 | 商品配置规则 | 复用参考 | 过期补证 |
| 未留痕 | 直接读取 | 商品/common-risks.md | 全文风险 | 商品历史风险 | 参考 | 未全量审查 |
| 未留痕 | 定段读取 | finance/architecture/capability-graph.yaml | 892—912行 | 宽节点非契约 | 不当已下发 | 无实际入口 |

来源：原会话第41—56行CLI；第179—369行知识Read；第494/495行能力图与标准复读。
