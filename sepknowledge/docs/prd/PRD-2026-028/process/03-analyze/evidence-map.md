# 证据映射 · PRD-2026-028

## 知识库查询明细（逐条：检索词→入口→定位→查到什么→影响→缺口）

| # | 要解的疑问 | 入口／机制 | 检索词 | 命中文件及定位 | 查到什么 | 对方案的影响 | 缺口 |
|---|---|---|---|---|---|---|---|
| 1 | 这个需求涉及哪些模块 | Skill: sep-knowledge-loader（a7a6f013 L23） | 未留痕（loader 按需求文本自动匹配模块） | knowledge/product-scope.md、applications/exchange/knowledge/business-rules.md（全文件通读，模块级加载无节级定位） | 兑换模块业务规则与范围 | 锁定本方为积分商城兑换链路 | 无检索关键词留痕 |
| 2 | 老链路提单与超时反查现状 | Read + Grep（jd-sep 仓） | 文件路径定向 | jd-sep .../JdPaasSubmitOrderServiceImpl.java（提单方法）、.../JdErpExchangeTimeoutStrategy.java:88–155、.../ExchangeTimeoutTaskHandler.java:39–50 | 反查有号只补号、无号判败并生成资源回滚任务；超时任务只认"兑换中" | 终版第 35 行"修正现有查无单或重试用尽就补偿的分支"、"两类等待状态均覆盖" | 旧 gap-evidence-v1 行号已失效，v3 重新取证 |
| 3 | 老标准编排在哪一步可能判败 | Read | 文件路径定向 | jd-sep .../ExchangeWareStandardServiceImpl.java:344–451 | 建单→混付校验→落库→限购/库存/积分，异常可回滚置失败 | 终版第 34 行把"提单前校验失败、明确未发出"排除在待确认之外 | 无 |
| 4 | 老链路什么条件才真的调通下 | Read | 文件路径定向 | jd-sep .../ExchangeCreateOrderExtStandardHorzService.java:138–146,224–282 | 仅混付+SKU+ERP 进通下；成功后补订单与支付信息；零元跳收银台 | 终版第 7 行"所有实际调用通下的兑换请求"，第 30 行补齐订单及支付信息 | 未穷尽全部租户扩展 |
| 5 | 新链路补偿会不会误退 | Read | 文件路径定向 | fin-point-mall .../ERPOrderHandlerImpl.java:84–104,128–197 | 无号超重试上限、查询 isSuccess=false 均可能放行资源补偿 | 终版第 34 行"重试用尽不等于最终失败"，保护覆盖两系统 | Saga failRetryCount／DUCC 上限是内部阈值，不证明外部最终失败 |
| 6 | 新链路成功结果到底写什么 | Read | 文件路径定向 | fin-point-mall .../ExchangeOrderUpdateService.java:55–80、.../ExchangeOrderRepositoryImpl.java:849–955 | 正常成功保存含订单号、支付、日志、限购、物流，有行锁；非零元置待支付，零元 ERP 并未在该分支置兑换成功 | **撤销 v1.1 的"零现金成单即兑换成功"**（终版第 29 行）；第 36 行只补未完成记录 | 行锁只覆盖该分支，不证明全部消息／补偿入口互斥 |
| 7 | 新链路初始状态 | Read | 文件路径定向 | fin-point-mall .../CreateExchangeOrderActionImpl.java:60–80,193–201 | 保存 requestId，初始"兑换中"，与老现金单初始化不同 | 终版第 28 行保留两类等待状态，不统一新旧初始化 | 无 |
| 8 | 已注册的消息监听有哪些 | Grep 配置 | jmq.properties 等 | jd-sep src/main/resources/profile/jmq.properties；process/registered-listeners-20261027.json | 现有监听清单 | 终版不指定 topic，只写业务所需信息 | 未读全部注册 XML，不宣称穷尽 |
| 9 | 异常超时与待支付的既有业务规则 | Bash: query-cards.sh（L0 知识检索） | `超时 待支付 失败 --domain exchange --limit 8` | **0 命中**，并报"索引可能过期（prd-process-rules.md 比索引新）" | 无 | 按规则回退读模块 business-rules.md / common-risks.md（全文件通读） | 索引过期；无命中不等于业务没有该能力 |
| 10 | 伊藤是否受影响（项目强制自查） | Read + Grep | 伊藤／GIFT／独立库存 | applications/exchange/knowledge/business-rules.md；老标准通下入口与新 sendRights 条件 | 两侧均限定 SKU+ERP，GIFT 不在该分支 | 终版第 48 行"不改伊藤等独立兑换和库存处理" | 未穷尽全部租户扩展 |

知识文件命中并集 613 个路径（kb_files union）；codegraph 命中 code-context 84／capability-graph 38／frontend-context 14。文件提及次数只证明提及，不等于决策效果。

## 查询冗余观察

- 早期会话 gap-evidence-v1.md 被读 47 次、design 主文档 20 次，10-27 又重新取证产出 v3——**旧证据行号失效导致的重复取证**，属真实必要，不判浪费。
- seg2 中 revision-20261102-short/README.md 命中 175 次：该数字来自同一文件在收尾阶段被反复引用／写入的提及计数，不是 175 次独立检索。

## 关键知识检索步数

从"要判零现金成单后状态"到拿到结论：3 步（Read ExchangeOrderUpdateService → Read ExchangeOrderRepositoryImpl 849–955 → 对照 ZeroOrderEnum/OrderTypeEnum 分支）。无需追问真人。

## hooks 与 memory

| 项 | 证据 | 效果判定 |
|---|---|---|
| hooks（早期会话） | hooks_fired 18 类：UserPromptSubmit 13、PreToolUse:Bash 132、PreToolUse:Read 21、PreToolUse:Skill 4……hook_blocks=0，hook_nonblocking_errors=17 | 全程 0 次阻断，17 条非阻断错误未影响产物。无结构化证据表明 hook 改变了任何决策 |
| hooks（两个主段） | hooks_fired 为空 | **该段未记录 hook 事件，不等于未触发**，属数据边界 |
| memory（seg1） | memory_slugs 提及 prd-flow-v1／prd-docx／prd-write／prd-deliver-template／prd-standard／prd-output-format／product-scope／sep-domain／sep-service 等 | 仅证明提及，不证明决策效果 |
| memory（seg2） | MEMORY.md 命中 2 次 + slug 提及 prd-revision／prd-fullscope／prd-eval 等；回合 25 后实际 update 既有 global feedback 记忆（同一 ID，无重复新增） | 可观测的一次正向闭环：啰嗦反馈被写回记忆 |
| memory 反例 | 回合 25 之前，既存"PRD 要短、去重、说白话"的 feedback 记忆已存在，v1.2 仍写成 2046 字 | **记忆存在但未被执行**，是本次最值得改的一点 |
