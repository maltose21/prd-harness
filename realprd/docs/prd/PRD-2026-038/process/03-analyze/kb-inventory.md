# 知识与代码查询盘点 — PRD-2026-038

根据原始Read/Bash、scan.knowledge_accesses、draft/review-log.md及process/evidence.md恢复，不从流程规定推定已经读取。
19个不同知识文件有显式Read；另有索引查询。文件内定位沿用当时读取范围，不重新检索生产代码。
“未留痕”指没有针对该文件的关键词记录，直接Read本身已留痕；不能编造grep词。

## 知识文件

| 要回答什么问题 | 先查哪个入口/规则 | 检索词 | 文件全名 | 文件内定位 | 查到什么 | 对方案影响 | 缺口 |
|---|---|---|---|---|---|---|---|
| 如何快速定位月卡资料 | hooks/query-cards.sh，原始118行 | 月卡 | knowledge/_index/cards.json | 索引·按月卡查询 | 先定位月卡相关资料 | 引导下一步读取 | 渠道专项判断未覆盖 |
| 本方和外部系统分工 | knowledge-loader接地；原始115行Read | 未留痕 | knowledge/core/global.md | 全文件通读·全局边界 | 卡中台与外部职责 | 不自做SOA资格判断 | 不证明現网覆盖 |
| 产品范围如何约束 | knowledge-loader接地；原始116行Read | 未留痕 | knowledge/product-prd-framework/PM_AGENT.md | 全文件通读·产品规则 | 产品层范围框架 | 分开本方与依赖 | 不给来源生产值 |
| 已有历史纠偏规则 | 原始117行Read；主流程自报 | 未留痕 | knowledge/domain/learned-rules.md | 全文件通读·匹配规则 | 历史写作/边界规则 | 分析参考 | 没有逐条采用映射 |
| 月卡查询和返回是否已有 | knowledge-loader按索引；原始181行Read | 未留痕 | knowledge/core/meal-card.md | §3—§6；读取186起182行 | 已有月卡查询/结果通道 | 复用链路，不造返回字段 | 原始来源端到端未覆盖 |
| 如何判断真新增或复用 | extract接地；原始182行Read | 未留痕 | knowledge/process/reality-grounding.md | 全文件通读·现状核验 | 需查完整链路，不只字段 | 下钻转换和旧快照 | 现网状态仍未核实 |
| 是否有渠道专项判断卡 | 原始183行Read | 未留痕 | knowledge/judgment-cards/README.md | 全文件通读·覆盖说明 | 无本次渠道专项依据 | 转Core与源码 | 缺专项证据卡 |
| 各系统业务术语归属 | 提取交叉验证；原始201行Read | 未留痕 | knowledge/domain/glossary.md | 全文件通读·归属核对 | 业务术语和系统归属 | 职责复核参考 | 无生产参数答案 |
| 饭卡本方边界 | Product域包；原始202行Read | 未留痕 | knowledge/product-prd-framework/03_domain_packs/meal-card/scope_boundary.md | 全文件通读·职责边界 | 饭卡/月卡职责边界 | 限定本方查询 | 不替SOA设计 |
| 推荐方承担什么 | Product域包；原始203行Read | 未留痕 | knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md | 全文件通读·职责边界 | 调用和展示边界 | 保留调用方依赖 | 无需展开前台 |
| 结算方承担什么 | Product域包；原始204行Read | 未留痕 | knowledge/product-prd-framework/03_domain_packs/settlement/scope_boundary.md | 全文件通读·职责边界 | 结算和提单边界 | 不造身份记录方案 | 直连依赖需再收缩 |
| 需求如何拆分 | design/draft骨架；原始232行Read | 未留痕 | knowledge/process/requirement-type-spines.md | 全文件通读·类型骨架 | 决策类非选取型 | 两入口拆功能点 | 阅读版不搬分析标签 |
| BRD输入是否足够 | extract充分性；原始255行Read | 未留痕 | knowledge/process/requirements-dimensions.md | 全文件通读·维度检查 | 通用输入检查维度 | 产品阻塞0 | 技术未知不要求PM确认 |
| 哪些失效模式适用 | extract扫描；原始256行Read | 未留痕 | knowledge/process/requirement-analysis-spines.md | 全文件通读·失效模式 | 分析用检查框架 | 不机械扩成资产写需求 | 初稿仍扩出异常规则 |
| 功能点检查用什么因子 | 原始257行Read | 未留痕 | knowledge/domain/thinking-factors.md | 全文件通读·完整性 | 功能分析因子 | 内部分析参考 | 未留逐因子落点 |
| 两个功能点怎么组织 | solution-design；原始328行Read | 未留痕 | knowledge/templates/feature-list-template.md | 全文件通读·清单模板 | 功能点清单结构 | 生成两项清单 | 独立设计审查失败 |
| 资损与职责红线 | draft接地；原始329行Read | 未留痕 | knowledge/domain/card-platform-constitution.md | 全文件通读·红线核对 | 不越界决定价格等 | 保持SOA判断责任 | 不证明来源生产可用 |
| 月卡请求和结果链路 | 顺Core聚合；原始375行Read | 未留痕 | knowledge/core/_aggregate/call-chains.md | 前90行·查询链路 | 已有外部调用链路 | 复用原查询路径 | 不是全文件读取 |
| 跨模块如何限定 | draft交叉验证；原始376行Read | 未留痕 | knowledge/domain/cross-module-rules.md | 全文件通读·联动边界 | 跨模块约束 | 只列他方依赖 | 依赖曾展开过多 |
| 内部底稿格式 | draft-pipeline；原始402行Read | 未留痕 | knowledge/templates/draft-template.md | 全文件通读·底稿结构 | 分析模板和推理留痕 | 生成底稿并补齐结构 | 阅读版不必重复框架 |

## 代码事实

代码根：knowledge/code-context/virtual-card-sdk/。原生成核验基于2026-07-01快照。
本次SDK HEAD为2026-11-02，三处关键月卡文件与生成时版本无差异；当前提交日期不代表这些来源字段或现网链路已支持。

| 查什么疑问 | 文件全名（代码根下） | 定位/检索词 | 查到什么 | 影响/缺口 |
|---|---|---|---|---|
| 请求能否接来源 | virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesReqDTO.java | 12—25；clientInfo、x_app_key、superMonthCardRechargeSource | 未见两项来源专用输入 | 通用扩展容器不能证明完整透传 |
| 来源如何构造到下游 | virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryMonthlyCardRechargeInfoStrategy.java | 55—81、162—189；同上 | 有查询通道，风控扩展不等于来源 | 复用查询；新增来源的现网支持待研发核验 |
| 转成最终SOA请求时是否复制 | virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java | 109—124；clientInfo等 | 未传来源，DTO扩展也不等于最终下游字段 | 不将DTO字段当端到端支持证据 |
| 返回商品价格是否已有 | virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java | 141—159；结果转换 | 已有商品/售价/身份转换 | 保留原返回，不新增结果协议 |

## 读取自报与健康度

独立scope-filter在extract/v1.md §6有实际自报清单；扫描器固定标签未识别（read_manifest_seen=0），不误写成完全无清单。
其他独立环节失败，没有可用自报清单。主流程实际Read可核对。
知识帮助确认“已有查询、只补来源、其他方负责资格价格”；未提供此渠道当前生产契约或新鲜现网事实。
知识文件20行中19行没有关键词检索记录，直接Read和定位都有证据；不回溯补编检索词。
建议待上线并获得知识写入授权后再补渠道对接卡，本次不写知识库。
