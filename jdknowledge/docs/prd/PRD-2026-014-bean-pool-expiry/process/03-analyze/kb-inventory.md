# 知识查询证据清单

原知识包承担路由、范围与复用闸；天数和起算等系统事实主要靠权威源码核验。
下表仅列原产物能指向具体结果的查询/引用，不把必读清单长度当实际查询次数。
‘归档引证’说明产物有引用，原查询动作/先后未留痕；不冒充原生Read/Grep证据。

| 检索词 | 入口/机制 | 命中文件 | 文件内定位 | 查到什么 | 影响 | 缺口 |
|---|---|---|---|---|---|---|
| queryBeanPoolInfoExt/effectiveDays | extract的L0检索 | 无 | 零命中，无锚点 | 无规则索引命中 | 回查源码 | 精确定位缺档 |
| 未留痕 | 归档路由 | route_index.yaml | ROUTE-FIN-003 | 京豆通用查询路由 | finance主域 | 原动作不详 |
| 未留痕 | 接地引证 | capability-index.yaml | 404-448行 | 查询主责能力 | 限定本方 | 原动作不详 |
| 未留痕 | 底稿引证 | finance/01_scope_and_boundary.md | 4-24行 | 查询与配置发放分责 | 不扩写链 | 原动作不详 |
| 未留痕 | 底稿引证 | finance/05_decision_trees.md | 15-25行 | 现有能力可复用 | 跳过design | 原动作不详 |
| 未留痕 | 审查引证 | common_prd_reviewer.md | 38-44行 | 空态及失败态审查 | 异常约束 | 原动作不详 |
| 未留痕 | 交付模板自报 | delivery_prd_template.md | 极简交付基准 | 内外稿分离 | 两章交付 | 原定位未留痕 |

## 完整文件名与证据

路径相对项目根目录；表中缩短的前缀在此还原，不隐藏文件全名。

- route_index.yaml = product-prd-framework/00_global/route_index.yaml；extract/context-pack.yaml:7、extract/v2.md:14。
- capability-index.yaml = capability-map/capability-index.yaml；qa/ground-check.md:14。
- finance/01_scope_and_boundary.md = product-prd-framework/03_domain_packs/finance/01_scope_and_boundary.md；draft/v2.md的C005。
- finance/05_decision_trees.md = product-prd-framework/03_domain_packs/finance/05_decision_trees.md；draft/v2.md的C005、qa/ground-check.md:15。
- common_prd_reviewer.md = product-prd-framework/07_reviewers/common_prd_reviewer.md；draft/v2.md的C006及qa/prd-review.md:15-18。
- delivery_prd_template.md = product-prd-framework/06_prd_templates/delivery_prd_template.md；context-pack.yaml:29及qa/prd-review.md:34。
- L0零命中的检索词来自extract/v1.md:22；原命令参数、索引具体文件与动作次数未留痕。

6条查询/引用没有原检索词，交付模板另缺原文件内定位。
其他流程必读与system_facts加载只有清单/已加载自报，缺逐条查询结果；
完整原名单保留在extract/context-pack.yaml，不编造逐文件实际命中或查询次数。

## 源码查询（分开记录）

以下为独立核验报告记录的源码，不从本侧安全投影统计次数。

| 要回答什么 | 文件全名 | 记录的结果 | 对方案影响 |
|---|---|---|---|
| 原查询如何取有效期 | JingBeanExtensionServiceImpl.java | 营销豆按配置天数返回 | 复用原查询 |
| 接口入口与返回对象 | JingBeanPoolJsfFacadeImpl.java、JingBeanPoolInfo.java | 原入口已有返回字段 | 不重复新增 |
| 起算日期与日末 | IncomeServiceImpl.java、DateUtil.java、AbstractService.java | 记录日期加自然日取日末 | 解释原规则 |
| 扩展配置是否生效 | JingbeanManagerServiceImpl.java、BusinessAccountsMapper.xml | 有保存，未找到发放消费 | 不扩模式 |

完整源码路径/函数与行号保留在qa/source-review.md及draft/v2.md的C003/C004/C008。
本侧不重新判业务对错，当前源码有效性和方案准确性由③独立核验。
