# 知识读取台账（提取阶段 v1）

读取日期：2026-11-12。知识根：`/Users/cuizhaoming1/Documents/trae_projects/sepknowledge`。本文件由独立提取/Writer 上下文写出；这里只记录已实际读取或已继承的完整内容，不把查询命中行等同于整篇已读。

## 1. 命中与加载范围

- 本期本方动作：接受 PLUS 的回跳地址，兑换成功后组装回跳链接及三个字段。按核心动作加载兑换模块；SKU 名称、复购券为背景或 PLUS 外部功能，不据此扩出商品管理、库存或积分支付改造。
- L0 `returnUrl` 查询无命中，**显式回退整文件加载**兑换模块三份知识，未因此跳过该需求。
- L0 `兑换 --domain exchange --limit 5` 命中统一入口、白名单分流、两条链路及扣减落点；后续读取了完整兑换模块三文件。
- L0 `PLUS --limit 5` 返回取消规则、风控与错误码等卡；与回跳直接契约不相符，不将它们当本期跳转规则。相关因子已按适用性核对，不把风控/取消扩为功能点。
- 能力图在索引中命中 `exchange-submit`、`exchange-query`、`payment`；读取相关节点。**未命中专门的 returnUrl/PLUS 成功回跳节点**，不能用通用兑换能力证明本期跳转已实现。
- 兑换模块没有“需求分析必确认维度”独立章节，按通用 D1/D2/D3/D5/D6/D8 + 域 D4/D7 兜底。

## 2. 新鲜度告警

`_meta/kb-status.md` 的概要状态与后部文件清单存在不一致；本轮保守使用较严格状态，不修知识库。没有当前代码 ref/commit 的项，不洗成“已确认”。

| 来源 | 实际状态 | 本轮如何使用 | 当前代码补证 |
|---|---|---|---|
| 系统全景 | TTL 到期，2026-06-26 内容 | 系统定位与职责线索，不证明本期现状 | 未在本上下文执行；由主流程代码取证任务提供 |
| 架构 overview/capability-map/migration-status | TTL 到期 | 提示入口/两链路方向，不断言具体生活服务包走哪链 | 同上 |
| 兑换模块三文件 | 概要称 2026-11-03 增量，文件清单仍称 TTL 到期 | 按内容区分新旧；对本期字段、回跳与分支仍需实时证据 | 同上 |
| 能力贯通线 | 概要称 2026-11-03 更新，文件清单仍称 TTL 到期 | 只作定位指针；不存在专门回跳契约 | 同上 |
| 前端渲染档案 | TTL 到期 | 本轮仅检索指定档案的命中行，不证明当前行为 | 同上；未读前端代码 |
| 已学习规则 | weak，待 PM 确认业务含义 | 检查隐式关联，不照搬为新业务规则 | 本期不改变其交易能力 |
| 产品定位 | AI 推断待 PM 确认 | 结合 BRD 明确职责作边界依据，不抄其历史推断 | 无新增跨域功能 |
| 宪法/业务规则/术语 | 状态称不过期、代码提取 | 作为约束与消歧，不借此断言本期返回字段现状 | 三个字段与成功条件待代码实证 |

## 3. 实际读取清单

行号采用 Read 返回的显示编号（从 0 开始）。下列相对路径均相对知识根。

| 文件 | 已读范围 | 来源层/用途 | ref/commit |
|---|---|---|---|
| `CLAUDE.md` | 全文 0–194 | 项目规则、职责与原型条件 | 文档文件；不替代代码 ref |
| `common/skills/sep-knowledge-loader/SKILL.md` | 全文 0–69，继承已读块 | 知识加载 | — |
| `common/skills/sep-extract-pipeline/SKILL.md` | 全文 0–169 | 原始存档、提取与 gap 闸 | — |
| `common/skills/sep-draft-pipeline/SKILL.md` | 全文 0–205 | 后续 Writer/Reviewer 条件；本轮未进入 draft | — |
| `common/skills/sep-prd-writer/SKILL.md` | 全文 0–196，继承已读块 | 聚焦写作；本轮未写草稿 | — |
| `common/knowledge/prd-writing-contract.md` | 全文 0–56，继承已读块 | 一功能一处正文、连续编号 | — |
| `_meta/kb-status.md` | 全文 0–79，继承已读块 | 新鲜度状态 | — |
| `docs/prd/PRD-2026-031/extract/original-input.md` | 全文 0–7 | 用户授权与原始输入 | — |
| `docs/prd/PRD-2026-031/extract/brd.md` | 全文 0–42 | 本期需求唯一明确输入 | JoySpace `sQ1NdBKo6EizOMNk8bXZ`，读取日 2026-11-12 |
| `domains/finance/knowledge/system-overview.md` | 全文 0–180 | 系统定位/兑换单与外部订单消歧 | TTL 到期 |
| `domains/finance/knowledge/learned-rules.md` | 全文 0–60 | 学习层/隐式关联核对 | weak |
| `domains/finance/knowledge/constitution.md` | 全文 0–24 | 交易不变约束 | 文档称代码验证 |
| `domains/finance/knowledge/business-rules.md` | 全文 0–72 | 规则层/成功与失败语义 | 文档称代码验证 |
| `domains/finance/knowledge/product-scope.md` | 全文 0–27 | “不做什么”边界 | 待 PM 确认状态 |
| `domains/finance/knowledge/glossary.md` | 全文 0–64 | 术语表/兑换单不等于业务订单 | 文档称代码提取 |
| `domains/finance/knowledge/requirement-judgment-cases.md` | 全文 0–50 | 案例路由 | 方法层 |
| `domains/finance/knowledge/judgment-cards/finance-jdg-001.md` | 全文 0–40 | 自带方案须验证数据来源 | 历史方法卡，非本期事实 |
| `domains/finance/knowledge/judgment-cards/finance-jdg-002.md` | 全文 0–39 | 信号源与归属 | 同上 |
| `domains/finance/knowledge/judgment-cards/finance-jdg-005.md` | 全文 0–38 | 展示问题不扩成交易规则变更 | 同上 |
| `domains/finance/knowledge/requirement-analysis-spines.md` | 全文 0–72 | 全量失效模式触发扫描 | 方法层 |
| `domains/finance/knowledge/requirement-type-spines.md` | 全文 0–253 | 拓扑、类型与无新增 UI 路由 | 方法层 |
| `domains/finance/knowledge/factor-index.md` | 全文 0–123 | 必扫/按概念触发因子导航 | 方法层 |
| `domains/finance/knowledge/gap-judgment.md` | 全文 0–95 | 三档判定与证据要求 | 方法层 |
| `common/knowledge/requirements-dimensions.md` | 全文 0–122 | 通用充分性维度 | 方法层 |
| `domains/finance/knowledge/requirements-dimensions-domain.md` | 全文 0–27 | D4/D7 补充 | 方法层 |
| `applications/exchange/knowledge/responsibilities.md` | 全文 0–49 | 模块职责与两链路线索 | 现状待实时补证 |
| `applications/exchange/knowledge/business-rules.md` | 全文 0–170 | 成功后不误回滚等约束 | 文档引 2026-11-03 增量，未作为本期已核代码 |
| `applications/exchange/knowledge/common-risks.md` | 全文 0–34 | 历史坑与 open items，避免误用 | 现状待实时补证 |
| `domains/finance/knowledge/architecture/overview.md` | 全文 0–198 | 架构线索/两链路入口 | TTL 到期 |
| `domains/finance/knowledge/architecture/capability-map.md` | 全文 0–128 | 本期前台/兑换查询可能落点 | TTL 到期 |
| `domains/finance/knowledge/architecture/migration-status.md` | 全文 0–71 | 查询权威源与两链路风险 | TTL 到期 |
| `domains/finance/knowledge/architecture/capability-graph.yaml` | 71–148、439–470、940–1253 | 兑换/查询/支付节点、索引和消歧 | 状态冲突，作指针 |
| `common/skills/sep-question-router/SKILL.md` | 全文 0–51 | 自决与依赖路由规则，已按清单应用 | 方法层 |
| `domains/finance/skills/sep-scope-filter/SKILL.md` | 全文 0–67 | 边界判据；独立 scope 审查未由本写作上下文冒充 | 方法层 |
| `common/knowledge/thinking-factors-generic.md` | 148–191、232–253 | TR1–7、E1–7、DISP 因子 | 方法层 |
| `domains/finance/knowledge/thinking-factors.md` | 48–74 | E8/E9 是否命中 | 本期不改错误码/文案，未扩功能 |
| `common/knowledge/thinking-patterns-framework.md` | 191–273、301–314 | M9/M10/M11/M12/M13/M14/M17 | 方法层 |
| `common/knowledge/backend-logic-checklists.md` | 全文 0–133 | 无新增 UI 不等于空跳过；集成/bug 适用性 | 方法层 |
| `domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md` | 仅 rg 命中行 1、3、17、21–22、28、72、90、97、100、104、109、147 | 前端线索，不算全文读取 | TTL 到期；未查前端当前代码 |
| `domains/finance/knowledge/architecture/frontend-context/jdreact-client/order-detail.md` | 仅 rg 命中行 14、85 | 字段线索，不算全文读取 | 同上 |

## 4. 主流程补证继承（提取 v2）

本上下文已完整读取主流程真实路径 `docs/prd/PRD-2026-031/process/gap-evidence-v1.md` 0–69。该文件为主流程只读 Git 补证结果，**不是本写作上下文自行读了源码**。独立审核仍需自行核其证据。

| 补证来源 | ref/commit | 已可用于提取的结论 | 仍未知 |
|---|---|---|---|
| jd-sep主流程证据 | origin/release `4841d4baa1f0f922e9c6794b989af4e13a5d395f` | 同笔详情含兑换单ID、兑换下单时间、业务订单ID；按本次exchangeId、businessType、当前用户查询；提单只直接返回exchangeId | 线上部署未核实、详情存在可空分支 |
| fin-point-mall主流程证据 | origin/release `d0e737787f8c1833053946e21ae08db188eb62f2` | 新链路详情含exchangeId、oldExchangeId、created、businessOrderId；旧入口返回沿用C端本次ID；不能强换内部ID | 线上部署未核实 |
| C端前端主流程证据 | origin/master/HEAD `f2d93892033e00a359c2bce8c2b18ee04f1536a2`，2026-06-30 | 该源码快照零元单可走成功回跳，非零元单先收银台；未传returnUrl应保持原分支 | origin/release不存在，不能声称当前线上前端已核；PLUS URL时间格式待联调 |

- `exchangeTime`业务含义收敛为兑换记录的**下单时间**，不是跳转时刻；传给PLUS的URL格式/单位仍是双方联调约定。
- `orderId=businessOrderId`；`exchangeId`使用C端本次兑换单ID（新链路旧入口可能是oldExchangeId），两ID可同值，不强行互换。
- 详情/字段可空是真实风险：已成功兑换的信息未取得不能伪造字段、改判兑换失败或再次提单；不新增异常页面、重试次数、自动补偿、退款、域名白名单。
- 子任务曾称详情Promise拒绝会进入外层提单catch；主流程已纠正为嵌套then未return/await，**不把该误判写成已知线上bug**。
- 字段已有详情支撑，无新底层模型或新服务gap证据，不走design；主流程还需独立清单审核后才能进入draft。
- 路由已按实际新增动作纠正：profile=rules，主类型=决策类（成功回跳地址选择）。本期接受入口returnUrl、改变成功地址选择/组装参数，不是只补查询返回，不能为了短稿误选return-fields；同时不扩出全兑换/库存/状态机。

## 5. 本轮没有执行的步骤

- 未自行读取 `~/jd-repos` 当前代码、未查询 codegraph；继承主流程补证，不重复扫描。
- 未执行 gap 对抗、独立 extract 清单审核、独立 scope 审查和 Writer/Reviewer loop；主流程需补证和独立审查后再进入 draft。
- 未写 `draft/v1.md`、`draft/v1.reasoning.md` 或任何 final；遵守主流程中途收紧顺序的指令。
- 未写知识库、`_meta`、memory、技能和旧 PRD；本轮文件仅在隔离 worktree 的当前 PRD 目录。

## 6. 主流程后续来源纠正

独立清单 Reviewer 查验原始快照发现前端 HEAD 与 origin/master 被初始 GE 并写；主流程随后实跑 Git 纠正为 HEAD（本地 master）2026-06-30 / origin/master 2026-07-31，且 ErpSettlement.js 两 ref 无差异。详见 [前端 ref 复核](frontend-ref-check.md)。本页第4节保留当时实际读取的历史内容，不把后续修正假写成初读即已正确；后续 Writer 与 Reviewer 使用修正后的 GE 和 raw-code manifest。
