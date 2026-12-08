# 知识与源码引证清单

本次仅从原生成产物归档还原，不从流程规定推定实际读取；不将本轮报告技能的读取计入原生成检索。

| 要回答什么 | 入口/机制 | 检索词 | 文件全名 | 定位 | 归档结果 | 影响 | 缺口 |
|---|---|---|---|---|---|---|---|
| 原查询是否已有规则 | 原extract索引检索记录 | queryBeanPoolInfoExt/effectiveDays | 无命中文件 | 零命中 | 没有精确规则命中 | 转源码核验 | 原命令/次数未留痕 |
| 归属哪个域 | 归档路由引证 | 未留痕 | product-prd-framework/00_global/route_index.yaml | ROUTE-FIN-003 | finance查询路线 | 限定主域 | 原动作待确认 |
| 谁负责查询 | 接地报告引证 | 未留痕 | capability-map/capability-index.yaml | 404—448行 | 查询主责能力 | 限本方 | 原动作待确认 |
| 查询与配置是否分责 | 底稿引证 | 未留痕 | product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md | 4—24行 | 查询/配置边界 | 不扩发放配置 | 原动作待确认 |
| 现有能力能否复用 | 底稿/接地引证 | 未留痕 | product-prd-framework/03_domain_packs/finance/05_decision_trees.md | 15—25行 | 复用闸 | 跳过底层设计 | 原动作待确认 |
| 空值/异常需说清吗 | 审查引证 | 未留痕 | product-prd-framework/07_reviewers/common_prd_reviewer.md | 38—44行 | 空态与失败态审查 | 保留异常约束 | 原动作待确认 |
| 阅读稿怎么裁剪 | 知识包/审查自报 | 未留痕 | product-prd-framework/06_prd_templates/delivery_prd_template.md | 原定位未留痕 | 内外稿分离 | 两章交付 | 关键词及定位缺失 |

证据：原extract/v1.md:22、context-pack.yaml、qa/ground-check、draft/v1/v2来源登记、qa/prd-review。
7条引证中6条缺原检索词，交付模板另缺文件内定位；不能将全部知识包清单当实际查询次数。

## 原源码核验归档（不在本轮重判）

| 疑问 | 文件全名 | 原记录查到什么 | 原方案如何使用 |
|---|---|---|---|
| 查询怎样取值 | JingBeanExtensionServiceImpl.java | 营销豆读配置天数、活动日期另取 | 原查询复用 |
| 原入口和对象 | JingBeanPoolJsfFacadeImpl.java、JingBeanPoolInfo.java | 原请求/返回及既有字段 | 不重复新增 |
| 起算和日末 | IncomeServiceImpl.java、DateUtil.java、AbstractService.java | 发放记录日期加自然日取日末 | 解释原规则 |
| 扩展配置是否参与发放 | JingbeanManagerServiceImpl.java、BusinessAccountsMapper.xml | 有保存，限定范围未见发放消费 | 不纳新模式 |

完整路径/行号保留在原qa/source-review.md及draft/v2.md。本表是产物引证，不是本次扫描得到的真实Read序列。
源码核验是原生成的主要系统事实来源；索引零命中只证明该次未命中，不证明整库没有该知识。
