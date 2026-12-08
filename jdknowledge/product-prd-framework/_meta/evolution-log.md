# 知识演进日志

> 知识变更留痕：每次 harvest/distill/learn/chat-intake 写入后追加一行。不改写历史行。

| 日期 | 触发流程 | 变更内容 | 涉及文件 | 来源 |
|---|---|---|---|---|
| 2026-11-03 | /sync-core 代码同步 | 拉取 ~/jd-repos 28 仓最新代码（12 仓有业务变更），新增 79 张规则卡（jingbean-core-R021~R025 费项拆分/余额路由/业务日志、jifen-soa-R018~R019 号段解耦快照/退单受理码、marketingbeans-R030~R034 退款历史库回查/归档修数、jposMiddleware-R012~R015 营销豆溯源/NoCnt明细、newsoa.jpos-R012~R016 定向投放锁/幂等/天际审批、jd-sep-R024~R039 月年限购/定时追加库存/成本分摊、fin-point-mall-R019~R032 异业风控/BPinPlus/地址加密、newadmin.jpos-R012~R022 定向活动升级/joysky审批灰度、admin.shoppingbeans-R034~R036 号段解耦灰度/积压监控、point-shop-sep-R019~R020 过期日期字段、bean-deduction-rule-R017 QLExpress黑名单）；更新既有卡 10 张（含 marketingbeans-R008 退还排序修正、R028 锚点迁移、newadmin R007-R009 锚点迁新接口、fin-point-mall R007/R012、jposMiddleware-R010）；批量刷新 last_verified（代码源 R/E 卡 30d TTL 到期复核，锚点全量 grep 验证通过） | 11 仓 business-rules.md/data-model.md + README 索引 + cards.json（952→1031 卡） | 源码核实（~/jd-repos 各仓 OLD..NEW git 范围） |
| 2026-09-29 | 对抗审查循环 | 新增 4 张规则卡：marketingbeans-R028/R029（豆种有效期代码真相）、jbeanAccount-R012（年度FIFO）、admin.shoppingbeans.jd.local-R033（DUCC 白名单）、bean-deduction-rule-R016（商品标识黑名单能力）；修正 jifen-soa-R005（近N天是 DUCC 配置非硬编码） | 4 仓 business-rules.md + README 索引 + cards.json | 源码核实（~/jd-repos 各仓） |
| 2026-09-29 | 重生成验证 | route_index 11 条 last_reviewed_at 刷新（本轮 required_sources 断链 0 + 别名 126/126 可达实战验证） | route_index.yaml | T1-T4 重生成任务 |
| 2026-09-29 | 知识沉淀 | finance 02_terms 新增 BUID 术语；05_decision_trees 迁入三档定性闸门；01_scope 迁入宪法 CONST-001~008；docs/prd-sources 迁入方法论 9 文件 | 域包 + docs/prd-sources | legacy 迁移（流程方法论非业务规则） |
| 2026-12-08 | /sync-core 已确认候选写入 | 按 2026-12-07 确认包写入 48 张新增规则卡、更新 7 张既有卡，2 张 duplicate 保持不变；写入 7 条新增能力候选并更新 p2-jd-sep-001；C-001~C-010 只登记代码现状/待核；capability-index 仅新增 pending_review 建议，未激活路由。 | 7 仓 system_facts 正文与 README；p2-capability-inbox.yaml；capability-index.yaml；_meta/conflicts.md；docs/PROGRESS.md；docs/knowledge-updates/2026-12-07/jdknowledge-applied.md | 用户明确确认的代码候选包；各仓 target commit 与代码锚点见逐条卡片 |
