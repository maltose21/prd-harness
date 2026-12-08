# jdknowledge — 京豆 PRD 生成知识库

本仓是京豆 PRD 生成知识库。核心能力：PM 输入一个京豆需求，知识库按【正确知识 × 正确时机 × 正确粒度 × 可反馈】返回最小准确集合，降低需求不确定性，支撑生成可追溯、可复核的 PRD。现状全景以 `CLAUDE.md` 和 `REPO-MAP.md` 为准。

## 别人怎么用这套能力（快速上手）

拿到一个京豆需求，按这条确定性链路走，不靠 AI 自觉：

1. **路由**：读 `product-prd-framework/00_global/route_index.yaml`，用需求关键词比对 `aliases`，命中一条 route（11 条覆盖 finance/mall/jobs/budget/sep/board）。未命中会显式提示走 fallback，不静默。
2. **规则级检索**：`bash hooks/query-cards.sh <业务关键词>`（或 `--anchor <代码符号>`、`--id <稳定ID>`、`--repo <仓> <关键词>` 组合）——从 L0 索引卡拿 `(path, line, end_line)`，按行范围精确读，不整文件加载；miss 时 `--grep <词>` 正文兜底。
3. **加载**：照命中 route 的 `required_sources` 逐条读文件——这就是本次的**最小充分知识包**，一次拿全，不用自己在 200+ 文件里找。
4. **判权威**：读 `product-prd-framework/_meta/source-registry.yaml`，按来源等级判权威（代码验证 > TRD代码验证 > TRD业务描述 > AI推断），冲突时高压低。
5. **交配套清单**：写 PRD 正文前先产出 `docs/prd/<id>/process/source-lookup-record.md`（模板 `06_prd_templates/source_lookup_record_template.md`）——要定哪些口径 / 在哪查的 / 查到没有 / 与 Golden Case 和同类历史 PRD 的比对 / 没查到的怎么定。缺文件或第 1 部分只有模板占位 → `draft/vN.md`、`deliver/final.md` 的写入被硬拦（历史稿只提示不拦）。
6. **写 PRD + 溯源**：按 `06_prd_templates/main_prd_template.md`，关键结论进 `Claim Ledger`，每条填 `claim_id/source/confidence`。样例见 `docs/eval/PRD20-claim-ledger-sample.md`。
7. **机器校验**：`bash hooks/validate-prd-source-coverage.sh <你的PRD.md>`——缺来源/写假来源/引用不存在的稳定ID，退出码 1 当场拦；全通过退出码 0。配套清单单独校验：`python3 hooks/check_source_lookup.py <你的PRD.md>`，例行验收 `--report docs/prd`。

也可走 skill 流程：Claude Code 里 `/draft` 触发 `jdbean-knowledge-loader`，它按上面同一套 route_index → required_sources 加载。

## 知识网关五层（这套能力的骨架）

| 层 | 文件 | 作用 |
|---|---|---|
| 治理 `_meta/` | `product-prd-framework/_meta/`：3 个 yaml（index/source-registry/freshness）+ 4 个留痕（evolution-log/conflicts/scope-filter-log/graph） | 单一真相源登记、来源权威等级、新鲜度TTL、过程留痕 |
| 网关 route_index | `product-prd-framework/00_global/route_index.yaml` | 唯一路由入口，11 条 route，每条写死 required_sources 最小充分包 |
| 检索 L0 索引 | `knowledge/_index/cards.json`（`bash hooks/query-cards.sh`） | 规则级精确获取：规则卡+枚举+节锚点（数字以 cards.json 的 count 为准，当前 952），双语言通道（业务关键词/`--anchor` 代码符号），命中按行范围精确读不整文件灌入。索引缺失或损坏自动重建 |
| 溯源 claim_ledger | `06_prd_templates/main_prd_template.md` 第9节 + `docs/eval/` 样例 | 关键结论结构化溯源，13 字段 |
| 校验 hook | `hooks/validate-prd-source-coverage.sh` + `hooks/check_source_lookup.py` + `bash hooks/verify-all.sh`（21项） | PRD产出后机器校验来源覆盖；写正文前硬拦缺失/未填写的《口径来源与查找记录》（PreToolUse，历史稿只提示）；全库回归（索引漂移/锚点漂移/断链/TTL）一次跑齐 |

## 当前状态

- 知识库框架已推进到 P5：7 个业务域知识包、11 条 route 路由网关、2 个真实 Golden Case 四件套、Reviewer 与 12 个命令入口均已形成。
- 两套 PRD 生成体系并行：A 套是 `product-prd-framework/` 9 层框架加 `commands/` 12 个命令，B 套是 `engine/` LangGraph 引擎加 24 个 jdbean skill。
- `applications/` 下共有 26 个 `system_facts` 目录；其中 24 个仓已完成源码事实重提并叠加 6 批 TRD 灌料（256 篇 TRD、约 850 条带源码锚点规则，来源标 `TRD-批次N`）。
- 检索确定性已建立：route_index 确定命中 → required_sources 确定加载 → claim_ledger 溯源 → hook 机器校验。不再靠 AI 自觉读散落文件。
- `asset`、`asset-shop` 因源码未到继续标记 `BLOCKED_source_missing`，相关能力、链路、字段、枚举或 PRD 前提不得推断。

## 核心入口

| 入口 | 职责 |
|---|---|
| `product-prd-framework/00_global/route_index.yaml` | 统一知识网关，需求路由第一入口 |
| `product-prd-framework/_meta/index.yaml` | 单一真相源，本库所有资产登记 |
| `hooks/validate-prd-source-coverage.sh` | PRD 来源覆盖机器校验 |
| `CLAUDE.md` | 项目规则、当前状态、事实来源铁律 |
| `REPO-MAP.md` | 仓库全景、两套体系、整合路线 |
| `product-prd-framework/PM_AGENT.md` | PM 入口和 PRD 生成协议 |
| `commands/`、`engine/run.py` | A 套命令入口 / B 套引擎入口 |
| `docs/PROGRESS.md` | 阶段交接、TRD 灌料记录 |

## 主要资产

| 路径 | 用途 | 状态 |
|---|---|---|
| `product-prd-framework/00_global/route_index.yaml` | 统一路由网关(11条route) | 覆盖6域 |
| `product-prd-framework/_meta/` | 治理层 7 文件(3 yaml + 4 留痕) | 已激活 |
| `hooks/validate-prd-source-coverage.sh` | 来源覆盖校验hook(三层:路径/锚点/格式) | 正反验证通过 |
| `product-prd-framework/` | PRD 生成 9 层框架、域知识包、Golden Case、Reviewer | P5 已形成 |
| `product-prd-framework/06_prd_templates/main_prd_template.md` | PRD 主模板与 Claim Ledger 契约 | 关键结论结构化溯源 |
| `docs/eval/PRD20-claim-ledger-sample.md` | claim_ledger 真实填充样例 | 6 claim 满字段 |
| `capability-map/` | 业务能力与模块映射(路由候选补充源) | P4_ready |
| `applications/<仓>/system_facts/` | 源码重提事实与 TRD 批次事实 | 24 仓已充实，`asset`/`asset-shop` BLOCKED |
| `engine/` + `engine/skills/` | B 套 LangGraph 流程 + 24 jdbean skill | 改造书8阶段 |
| `docs/training/` | 真实 PRD 与 eval 输入料(训练集/测试集见 DATASET-SPLIT.md) | 仅输入和评测 |
| `legacy/` | 旧知识层归档 | 仅历史，不作事实来源 |

## 事实来源铁律

- 代码真相只认仓外 `~/jd-repos/`；根目录 `repos/` 不是权威源码。
- 已重提事实落在 `applications/<仓>/system_facts/`；上层 PRD 引用时转写为 PM 可读业务语言。
- TRD 批次事实来源标记 `TRD-批次N`，按 `_meta/source-registry.yaml` 权威等级使用。
- PRD 关键结论必须进 `Claim Ledger` 记录来源/类型/置信度/人工确认状态，并过 hook 校验；无可信来源不得伪装成事实。
- 路由只走 `00_global/route_index.yaml`；loader 只读当前 `system_facts`、域包、Golden Case、能力地图，旧 `knowledge/` 路径不再是入口。
- `docs/training/` 分训练集/测试集（见 `docs/training/DATASET-SPLIT.md`），测试集永不进 knowledge，防数据泄漏。
- 无源码依据、无 PM 确认、无训练原文的结论标 `[需确认]`；涉 `asset`/`asset-shop` 标 `BLOCKED`。
