# 知识加载与现状核验

日期：2026-10-30；执行体系：jdknowledge A 套协议 + 实际读取 jdbean knowledge-loader/extract/draft/writer/reviewer/deliver 技能，不运行 LangGraph 引擎，不宣称引擎节点完成。

## 加载结果

- 总账：README.md、CLAUDE.md、REPO-MAP.md、asset-index.yaml、docs/PROGRESS.md 当前阶段段落。
- 治理：source-registry.yaml、freshness.yaml。2026-09-06 的代码事实超过 30 天 TTL，本次关键路径已直接核对本地源码；没有修改共享事实验证日期。
- 路由：ROUTE-MALL-002（购物返豆/返豆计算）；路由登记主域 mall，实际执行用 shoppingbeans 域包和 admin.shoppingbeans.jd.local 主应用，能力 p2-admin-shoppingbeans-jd-local-001。历史兼容/跨系统标签按完整核验处理，不扩大业务规则。
- required_sources 五项均已读：shoppingbeans system_facts business-rules/capabilities/common-risks；shoppingbeans 05_decision_trees/09_common_mistakes。
- 已补读：主应用 responsibilities；shoppingbeans README、范围、分类、流程、写作规则、review checklist、Golden Case 索引、system fact links。
- 模板：main_prd_template.md、delivery_prd_template.md；通用 Reviewer；需求分类/澄清/filling modes。
- Golden Case：shoppingbeans 索引只有黑名单、主动领取等历史候选，无与本需求对应的已落地 XML 迁移四件套；不拿其他需求样例充当当前规则。
- BLOCKED：asset/asset-shop 为项目既有阻塞仓，本需求未涉及，不写入本期改造。

## 检索留痕

1. `zero knowledge --help` → apps 京豆无命中 → spm-tree 京豆发现主站范围 → retrieval app_000001。命中 8 条，均为页面展示、抵扣或非本项目 XML 规则，不用于证明本次返豆取数；原始输出见 source/zero-retrieval.raw.txt。
2. L0 查询“秒送”：无命中；因此按命中路由读取 required_sources 并展开权威源码。
3. L0 查询 admin.shoppingbeans.jd.local“计费”：命中 R007/R008/R009、capabilities C7；用于核实本系统计费衔接职责，不当作新供品规则。
4. 本地 Java 源码检索 zyO2OSingle、vendorSkuList、stockDomainSnapshotData、saleSkuInfo 未找到专门处理；1348 命中 DuccJingBeanConfig:618。检索无命中只能说明本地可见代码未见，不代表生产无能力，依赖包内部未审。

## 代码证据

源码根：/Users/cuizhaoming1/jd-repos/admin.shoppingbeans.jd.local。

| 证据 | 文件与行号 | 结论及限制 |
|---|---|---|
| 旧平台品映射 | shoppingbeans-service/src/main/java/com/jd/shoppingbeans/service/common/cart/impl/CartServiceImpl.java:152-189 | 查 compositeMainSkuUuid 后找平台品。新单品结构不能只按这条旧组套关系说明 |
| 既有秒送识别 | shoppingbeans-common/src/main/java/com/jd/shoppingbeans/common/config/DuccJingBeanConfig.java:618；OrderServiceImpl.java:604-623 | 既有 sendpay 1348 配置识别秒送组套，不能区分同 sendpay 下的新旧 XML |
| 计算后平台身份 | shoppingbeans-service/src/main/java/com/jd/shoppingbeans/service/worker/job/impl/OrderTaskWorkServiceImpl.java:699-723 | 基于供货 SKU 关联平台 SKU 后建立任务，不据此扩写返豆算法 |
| 商品台账 | shoppingbeans-service/src/main/java/com/jd/shoppingbeans/service/worker/job/impl/OrderAccountTaskWorkServiceImpl.java:486-508 | 商品台账使用 accountTask 的 SKU 字段，任务取数身份会传递到流水 |
| 旧计费报文 | 同文件:692-714 | 计费商品沿用 task SKU；但 SELF 等分支跳过 POP 计费，实际秒送计费入口仍需研发核实 |
| 新流程计费报文 | shoppingbeans-service/src/main/java/com/jd/shoppingbeans/service/worker/job/impl/OrderJpeasMqWorkServiceImpl.java:419-459、541-546 | 商品字段沿用来源消息 SKU；不能把这条 POP 路径当作全量秒送计费证明 |

## 事实、目标与盲区

- 主 PRD 的“主节点 O2O、扩展节点 B2C、流水 O2O、计费 B2C 供品”是本期目标，不是本地代码已实现事实。
- 主 PRD 声明 B2C 销品/O2O 销品 1:1，但 B2C 销品/供品 1:n。PRD 只要求正确关联，不擅自推导多供品费用分摊。
- 新版示例 new-xml-example.md 有 checkOutTags 标识和 vendorSkuList；xml-upgrade-example.md 的 skuRelation 仍写“暂定”，不能锁死工程路径。
- 无代码修改、无构建/接口/生产测试；只做需求、知识与源码静态核验。
- 两次独立子任务分别因 API 执行结束和 429 失败；没有把失败任务计为完成。源码静态核验由主流程完成；独立 PRD 审查另行执行。
