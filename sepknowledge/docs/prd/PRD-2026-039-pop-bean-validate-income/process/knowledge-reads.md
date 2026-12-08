# knowledge-loader 输出 — PRD-2026-039

> 按 sep-knowledge-loader skill 的流程（Step 0-13）记录本轮加载。新鲜度来自 `_meta/kb-status.md`。

## 新鲜度状态表（Step 0）

| 已加载源 | kb-status 状态 | 处置 |
|---|---|---|
| system-overview.md | ⚠️ TTL到期（2026-08-18 扫描，需 /sync-core 或 /ground-check） | 涉现状结论已用 `~/jd-repos` 实时代码兜底取证 |
| 架构协作层 overview/cross-calls/capability-map | ⚠️ TTL到期 | 涉现状结论已用 `~/jd-repos` 实时代码兜底取证 |
| code-context/pop-bean.md、marketingbeans.md | 2026-06-26 基线（低频变更仓，未增量同步） | 涉现状结论已用 `~/jd-repos/pop-bean`、`~/jd-repos/marketingbeans` 实时代码兜底取证 |
| constitution / business-rules / glossary / cross-module-rules | ✅ 不过期 | 直接使用 |
| requirement-type-spines / analysis-spines / factor-index / gap-judgment | ✅ 不过期 | 直接使用 |

## 模块检测（Step 3-5）

- 需求关键词：验资 / 发豆 / 京豆 / POP 发豆 / 豆池。
- 命中架构关键词「跨系统调用/JSF/接口」→ 加载 `architecture/cross-calls.md`、`code-context/pop-bean.md`、`code-context/marketingbeans.md`。
- 未命中 applications 三模块（exchange/ware-stock/point-pay）——本需求落点在京豆生态的 pop-bean，不在积分商城兑换三模块内。

## 已加载文件（实际读取）

| 文件 | 层 | 用途 |
|---|---|---|
| system-overview.md | core | 京豆/积分生态全景、两层余额 |
| product-scope.md | core | 边界（不做什么） |
| glossary.md | core | 术语（业务方发豆预算池 vs C 端余额、POP） |
| constitution.md | core | C1-C4 硬约束 |
| business-rules.md | core | 业务规则库 |
| cross-module-rules.md | core | XM-7 两层余额、XM-9 逆向越界 |
| learned-rules.md | product | 已学习规则（LR-001~004，均兑换模块，本需求未命中） |
| requirement-type-spines.md | 框架 | 需求类型路由（决策类/展示聚合类） |
| requirement-analysis-spines.md | 框架 | 证伪失效模式库（F-幂等/F-数据源/F-放大存量坑等） |
| factor-index.md | 框架 | 因子单表导航 |
| gap-judgment.md | 框架 | gap 三档判定 + 深查铁律 + 入口穷举铁律 |
| architecture/code-context/pop-bean.md | code-context | POP 发豆服务全貌 |
| architecture/code-context/marketingbeans.md | code-context | 营销豆台账、豆池发豆验资 |
| architecture/cross-calls.md | code-context | pop-bean/jpos/jifen-soa 调用关系 |

## 代码实时取证（新鲜度兜底，Step 11-12）

| 仓库 | 关键文件 | 取证结论 |
|---|---|---|
| ~/jd-repos/marketingbeans | IncomeServiceImpl.java:286-340 validateIncome；TransactionResourceJsfImp.java:221-235 | 豆池发豆验资：只读校验豆池超发+余额+营销豆上限，返回可发+豆池余额，不落账 |
| ~/jd-repos/jifen-soa | JingBeanGeneralServiceImpl.java:279-350；JingBeanCommonServiceImpl.java:49-51；JingBeanPopMarketingJsfFacade.java；ActivityPopPlanServiceImpl.java:164-330 | jifen-soa 门面 validateIncomeBeans（豆池验资）；POP 计划→豆池映射（createPopPlanActivity）存在，但无 POP 发豆验资对外方法 |
| ~/jd-repos/pop-bean | BeanRetrieveService.java:57；BeanRetrieveServiceImpl.java:132；BeanManagerImpl.java:173-260；SendBeanParam/SendBase/AccountBase/ClientInfo/BeanErrorCode | POP 发豆校验链（isAllowSendBean）8 项全有，但返回 boolean、正常路径不带剩余预算 |

## 命中词与层来源

- 命中词：验资、发豆、京豆、POP、豆池、计划预算。
- 层来源：代码来源知识（domains/finance/knowledge + code-context）为主；learned-rules 未命中（LR 均为兑换模块规则，与 POP 发豆无交集）。
- 层冲突：无。
