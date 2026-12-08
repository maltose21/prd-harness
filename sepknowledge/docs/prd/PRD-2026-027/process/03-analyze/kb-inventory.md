# 知识库实际查询明细

只以native-audit.json的30个Read和548行索引命令为依据；不用模板、提取/交付产物的路径提及凑知识次数。
下表路径相对sepknowledge根，均为文件全名。事实/用途引用knowledge-context-20261027.md与log.md，不重新把旧摘要当release实证。
“首段”=Read从0偏移起、最多2000行；机制为直接Read，非确认完整下钻。图为941–1251行索引段。
未留痕指没有独立搜索词/入口跳转记录，不是没查文件；30行中的29行无独立关键词，图这一行有实际rg检索词。

| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 未留痕 | 直接读 | common/knowledge/prd-standard.md | 首段 | 交付标准 | 需核验 | 审核未过 |
| 未留痕 | 直接读 | domains/finance/knowledge/system-overview.md | 首段 | 两链路 | 范围护栏 | 过期 |
| 未留痕 | 直接读 | domains/finance/knowledge/product-scope.md | 首段 | 本方边界 | 不替外部设计 | 契约待核 |
| 未留痕 | 直接读 | domains/finance/knowledge/constitution.md | 首段 | 业务边界 | 留本方改动 | 表达仍越界 |
| 未留痕 | 直接读 | common/knowledge/business-language-guide.md | 首段 | 业务语言 | 应精简 | 两轮纠偏 |
| 未留痕 | 直接读 | applications/exchange/knowledge/responsibilities.md | 首段 | 兑换职责 | 两链路核验 | 过期 |
| 未留痕 | 直接读 | applications/exchange/knowledge/business-rules.md | 首段 | 兑换规则 | 共用核验 | 过期 |
| 未留痕 | 直接读 | applications/exchange/knowledge/common-risks.md | 首段 | 兑换风险 | 共用护栏 | 过期 |
| 未留痕 | 直接读 | applications/ware-stock/knowledge/responsibilities.md | 首段 | 库存边界 | 区分库存域 | 过期 |
| 未留痕 | 直接读 | applications/ware-stock/knowledge/business-rules.md | 首段 | 活动库存 | 不扩数量改造 | 过期 |
| 未留痕 | 直接读 | applications/ware-stock/knowledge/common-risks.md | 首段 | 库存风险 | 留联调 | 契约缺 |
| 未留痕 | 直接读 | common/knowledge/prd-process-rules.md | 首段 | 流程门禁 | 不冒充过审 | 流程未通 |
| 未留痕 | 直接读 | domains/finance/knowledge/requirement-type-spines.md | 首段 | 类型骨架 | 字段类路由 | 形态过重 |
| 未留痕 | 直接读 | applications/point-pay/knowledge/business-rules.md | 首段 | 积分支付 | 共用核验 | 非027新增 |
| 未留痕 | 直接读 | domains/finance/knowledge/glossary.md | 首段 | 订单术语 | 区分成单支付 | 外部契约 |
| 未留痕 | 直接读 | _meta/kb-status.md | 状态表 | 新鲜度 | 转release核 | TTL到期 |
| 未留痕 | 直接读 | domains/finance/knowledge/learned-rules.md | 首段 | 学习规则 | 仅作线索 | weak |
| 未留痕 | 直接读 | domains/finance/knowledge/gap-judgment.md | 首段 | 模型缺口闸 | 需独立审核 | 审核未过 |
| 未留痕 | 直接读 | domains/finance/knowledge/requirement-analysis-spines.md | 首段 | 失效模式 | 先证伪 | 无全量实证 |
| 未留痕 | 直接读 | domains/finance/knowledge/factor-index.md | 首段 | 因子索引 | 收窄核验 | 不造新类型 |
| 未留痕 | 直接读 | domains/finance/knowledge/requirement-judgment-cases.md | 首段 | 判定案例 | 查底层前复核 | 外部字段缺 |
| 未留痕 | 直接读 | common/knowledge/requirements-dimensions.md | 首段 | 场景维度 | 范围核验 | 初稿未明列 |
| 未留痕 | 直接读 | domains/finance/knowledge/requirements-dimensions-domain.md | 首段 | 域维度 | 本方边界 | 场景后补 |
| 未留痕 | 直接读 | domains/finance/knowledge/business-rules.md | 首段 | 九状态 | 共用核验 | 非027状态改 |
| 未留痕 | 直接读 | domains/finance/knowledge/cross-module-rules.md | 首段 | 分流/资源 | 不混库存域 | 无全链证明 |
| 未留痕 | 直接读 | domains/finance/knowledge/architecture/overview.md | 首段 | 系统归属 | 核两仓 | 过期 |
| 未留痕 | 直接读 | domains/finance/knowledge/architecture/capability-map.md | 首段 | 能力归属 | 两链路必传 | 过期 |
| 未留痕 | 直接读 | domains/finance/knowledge/architecture/migration-status.md | 首段 | 分流现状 | 不造迁移项目 | 过期 |
| 未留痕 | 直接读 | common/knowledge/backend-logic-checklists.md | 首段 | 后端替代核验 | 无UI不造原型 | 不能空跳审核 |
| 提单/秒送/伊藤 | rg→读索引 | domains/finance/knowledge/architecture/capability-graph.yaml | 941–1251 | 能力锚点 | 只作定位 | 节点未下钻 |

## 两次索引查询

| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| 兑换/提单 | query-cards | domains/finance/knowledge/_index/cards.json | XM/TR/CN卡 | 资源边界 | 共用护栏 | 非门店契约 |
| 门店 | query-cards | domains/finance/knowledge/_index/cards.json | ware-stock | 零命中 | 转代码/SDK | 不等于不支持 |

原命令与读取坐标见native-audit.json、原会话548行。索引0命中不是外部不支持。
查询路径：先复用旧提取/设计，直接读域/模块文件；完整流程再查状态与索引；门店无命中后用两仓release/SDK取证。
L0索引并非首稿阶段先查的入口，不把理想加载顺序冒充实绩。

## 代码证据（与知识文件分开）

| 疑问 | 完整代码文件 | 原核验结论 | 用途/边界 |
|---|---|---|---|
| 老链路传参/粒度 | jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/third/impl/JdPaasSubmitOrderServiceImpl.java | 本次构造1购物项/1SKU | 覆盖老链路、删多SKU；可同SKU多件 |
| 新链路传参/粒度 | fin-point-mall/fin-pointmall-infra-impl/src/main/java/com/jd/fin/pointmall/infra/right/gateway/impl/JdPassSubmitOrderGatewayImpl.java | 同样一单一品 | 覆盖新链路；不泛化所有业务 |
| 库存字段消费 | 本机trade2包域249个jar | 字符串零命中 | 不能据此断言外部不支持；消费环节联调 |

基线与原代码行号见delivery-revision-20261029.md 27–31行及原gap证据；本评估不重新扫描业务代码。
健康度：已有边界/白话规则没执行应改流程；代码/图过期或消费契约缺失才补知识，且须用户确认后沉淀。
