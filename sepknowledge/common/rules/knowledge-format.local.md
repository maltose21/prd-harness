---
name: knowledge-format
enabled: true
event: file
pattern: (domains/finance|applications/.*|common)/knowledge/.*\.md
---

知识库代码来源文件必须遵循蒸馏模板格式。代码来源知识（domains/finance/knowledge 的系统全景/宪法/规则/术语/错误码/架构，以及 applications/*/knowledge 的模块事实）的内容只来源于代码。

> 注：本规则的 `[from:代码]` 来源标注与「禁止 [PM确认]」要求，针对的是**代码来源知识**（domains/finance/knowledge 的代码提取文件 + applications/*/knowledge/*）。common/knowledge 下的 PRD 方法论/标准文件（思维框架、质量标准、业务语言指南）遵循各自约定，不强制 `[from:代码]`。

**系统全景文件（domains/finance/knowledge/system-overview.md）必须包含：**
- `## 核心概念`（表格：术语/含义/易混淆点）
- `## 不可违反原则`（编号列表，有代码依据）
- `## 模块地图`（表格：模块/状态/说明）
- `## 商品类型体系`（表格：类型/代码/可取消/需支付）
- `## 外部系统依赖`（按类别分组）

**模块文件（applications/{exchange,ware-stock,point-pay}/knowledge/ 三分文件）必须包含：**
- `responsibilities.md`：`## 模块概述`（职责/输入/输出/所在系统，含 `[arch:...]` 行内归属标注）、`## 上下游依赖`（表格：方向/系统/交互方式/说明/备注）

> `[arch:...]` 取值（系统归属标注，单一真相源）：`jd-sep`（老架构7部署WAR）/ `fin-point-mall`（新架构兑换）/ `point-shop-sep`（通兑+防腐层）/ `point-shop-sep-score`（积分发放SaaS中台）/ `jingbean-core`（京豆余额账本）/ `jifen-soa`（京豆对外门面）/ `both`（jd-sep+fin-point-mall）/ `multi`（多系统共享）。旧 `[arch:jingbean]`（外部黑盒）已废弃——京豆余额已升级为代码验证的「门面 jifen-soa + 账本 jingbean-core」分层模型。
- `business-rules.md`：`## 业务规则`（带规则ID和 `[from:代码]` 来源，关联的 R-ID 引用 domains/finance/knowledge/business-rules.md 注册表）、`## 业务流程`（主流程 + 失败处理表）
- `common-risks.md`：`## 历史坑与已排除方案`（⚠️ 和 ❌ 标记）、`## 待定事项`（`[AI推断/需研发确认/需产品确认]` open items 原样保留）

**架构文件（domains/finance/knowledge/architecture/*.md）必须包含：**
- 仓库定位、能力分布、迁移状态（保持架构文件标准格式）

**代码来源文件来源标注规则：**
- 所有内容标注 `[from:代码]` 或 `[from:{repo}代码]`
- AI 推断内容标注 `[AI推断，待研发确认]`
- 禁止出现 `[PM确认]` 来源（PM确认内容属于产品确认沉淀，见下）

**禁止在代码来源文件中包含：**
- 产品定位（做什么/不做什么）— 这些放 domains/finance/knowledge/product-scope.md
- PRD 写作指导（入参举例等）— 这些放 common/knowledge/business-language-guide.md
- PM 确认的学习规则 — 这些放 domains/finance/knowledge/learned-rules.md
