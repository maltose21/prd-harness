# jdknowledge 项目规则

> 当前仓库是京豆 PRD 生成知识库，现状为两套 PRD 生成体系并行：A 套是 `product-prd-framework/` 9 层框架加 `commands/` 12 个命令，B 套是 `engine/` LangGraph 引擎加 24 个 jdbean skill。仓库全景、路径真相和整合路线以 `REPO-MAP.md` 为准。

## 当前状态

- 知识库框架已推进到 P5：7 个业务域知识包、P4_ready 能力地图、2 个真实 Golden Case 四件套、Reviewer 与 12 个命令入口均已形成。
- LangGraph 引擎已推进到改造书8：`engine/graph_real.py` 编排 7 个阶段，`engine/run.py` 负责执行与断点续跑。
- `applications/` 下共有 26 个 system_facts 目录；其中 24 个仓已完成源码事实重提，`asset`、`asset-shop` 因源码未到继续标记 `BLOCKED_source_missing`。
- `system_facts` 已叠加 6 批 TRD 灌料：256 篇历史 TRD 提取约 850 条业务规则，均带源码锚点与代码验证，来源标记统一为 `TRD-批次N`；批次灌料记录见 `docs/PROGRESS.md`。
- 知识加载器 `engine/skills/jdbean-knowledge-loader/SKILL.md`：路由走 `product-prd-framework/00_global/route_index.yaml`（唯一网关），规则级检索先查 L0 索引（`bash hooks/query-cards.sh`），再按命中读 `applications/<仓>/system_facts/`、域知识包、方法论资产（`docs/prd-sources/`）与 Golden Case。
- 代码真相只认仓外 `~/jd-repos/`；根目录 `repos/` 不是权威源码，不得作为新事实来源。
- `legacy/` 只作历史归档，不得复制旧业务规则正文进入新产物。

## 两套入口

| 体系 | 入口 | 职责 |
|---|---|---|
| A：框架 + 命令 | `product-prd-framework/PM_AGENT.md`、`commands/` | 面向 PM 的知识组织、路由、写作、评审和交付协议 |
| B：LangGraph 引擎 | `engine/run.py`、`engine/graph_real.py` | 将 PRD 流程编排为可运行的阶段图、gate、checkpoint 与断点续跑 |
| 统一地图 | `REPO-MAP.md` | 记录两套体系、共享资产、冲突点和后续整合路线 |

## 事实来源铁律

1. 源码事实只从 `~/jd-repos/` 提取；不得把根目录 `repos/` 当源码。
2. 已重提事实落在 `applications/` 下各仓的 `system_facts` 目录；上层 PRD 引用时必须转写为 PM 可读业务语言。
3. TRD 批次事实来源标记为 `TRD-批次N`，已灌入 `system_facts`，loader 与 PRD 流程可作为已验证业务事实加载。
3.5. 代码同步批事实（`/sync-core` 增量拉取产生）落 `system_facts` 小节 `[代码同步YYYY-MM-<仓>]`，来源标记 `code`，锚点逐一 grep 验证后方可写入；批量刷新 `last_verified` 只能动 code 源卡，TRD 源卡（90d TTL）不得随批刷新。
4. 旧 `applications/<仓>/knowledge/`、旧 `domains/*/knowledge/`、旧 `common/knowledge/` 与 `legacy/` 均不是当前事实入口。
5. `docs/training/` 分训练集/测试集（见 `docs/training/DATASET-SPLIT.md`），只作输入料和 eval 参考不替代源码事实；测试集永不进 knowledge，防数据泄漏。
6. 需求路由只走 `product-prd-framework/00_global/route_index.yaml`（唯一网关），命中 route 后按 `required_sources` 加载最小充分包；`capability-map/` 只作候选补充源。
6.5. 规则级检索先查 L0 索引：`bash hooks/query-cards.sh`（关键词/`--anchor`/`--id`/`--repo` 组合），命中按 `(path, line, end_line)` 精确读不整文件灌入；`system_facts` 变更后必须跑 `bash hooks/build-card-index.sh` 重建索引。
7. PRD 关键结论必须进 `Claim Ledger` 并过 `hooks/validate-prd-source-coverage.sh` 机器校验；缺来源/假来源/引用不存在的稳定ID 一律不放行。（草稿态适用；交付版按 `delivery_prd_template.md` 剥离 Claim Ledger 与全部溯源标注，不适用本条 hook——质检跑 draft 版，交付版不跑。）
7.5. 新建 PRD 正文前必须交《口径来源与查找记录》：`docs/prd/<id>/process/source-lookup-record.md`（模板 `product-prd-framework/06_prd_templates/source_lookup_record_template.md`，三部分=查找记录/比对记录/没查到的；与 `Claim Ledger` 分工：Ledger 按结论记来源，本清单按口径记「在哪查过、查到没有」，查了没查到的只会出现在这里）。缺文件或第 1 部分没填写（模板占位不算），`draft/v{N}.md`、`deliver/final.md` 的写入会被 `hooks/check_source_lookup.py --hook`（PreToolUse Write/Edit/MultiEdit，注册在 `.claude/settings.json`）硬拦；历史稿只提示不拦。`legacy/` 命中按「没查到」记。自检：`python3 hooks/check_source_lookup.py <正文路径>`。Reviewer D-0 对账第 3 部分是否都进了 Ledger 的 to_confirm，**评审不收没有配套清单的 PRD**。例行验收跑 `python3 hooks/check_source_lookup.py --report docs/prd`，输出三个数：多少份 PRD 交了清单 / 第 3 部分共多少行 / 其中多少行真进了正文待确认清单（第二个数是关键，为 0 要怀疑清单是补出来的）。清单本身也有两道反编造校验：「在哪查的」写的路径必须真实存在；标「查到」的行其文件必须在读取账本 `.prd-runtime/read-ledger.jsonl`（PostToolUse `hooks/record_read.py` 自动记录 Read/Grep/Glob）里有访问记录，没打开过就写「查到」会被 BLOCK；写了 §x.y 或 L120-150 的，该位置必须真实存在且「结果」里的数字必须能在那一段里找到（推算/归纳请标 `[推算]` 豁免）；账本为空时读取层降级为显式提示，不假装通过。实测 realprd 205 条历史真实引用：误报 0，节号造假对可校验样本拦截 100%，可校验样本占 26%（其余为 BRD/旧PRD/口述等项目外来源，机械手段核不了，交 Reviewer D0）。另有两层：「结果」里用「」给的原话摘录会被逐字核验（改写即 BLOCK，这是让结论成为强证据的通道，也覆盖了 BRD/慧记等项目外来源）；写正文时把「正文里有、清单里没有」的业务口径列出来提醒（WARN 不拦，补上前几层管不到的「该列的没列」维度）。门禁自身是否生效跑 `--doctor` 自检：检查 hook 注册、脚本在位、读取账本有无真实记录（账本空=PostToolUse 没跑过）。
8. 来源权威冲突按 `product-prd-framework/_meta/source-registry.yaml` 等级判定（代码验证 > TRD代码验证 > TRD业务描述 > AI推断），不允许模型自行调和。
9. 无源码依据、无 PM 确认、无训练原文的结论必须标 `[需确认]`。
10. 涉及 `asset`、`asset-shop` 的能力、链路、字段、枚举或 PRD 前提必须标 `BLOCKED`，不得推断。

## 质量标准

- 关键结论引用率 100%。
- 待确认项标注率 100%。
- 编造系统事实 0。
- 编造编码、公式、主体 0。
- 评审打回问题必须进入反馈回写队列。

## PRD聚焦写作（2026-11-02）

写作、改稿和交付遵循 `product-prd-framework/prd-writing-contract.md`。一个功能一处规则正文，完整性按业务事实覆盖判断，不按子标题数量判断。Reviewer须检查同义复述并给出唯一保留位置；字面候选工具为 `python3 hooks/check_prd_focus.py <PRD路径>`，仅提示、不以字数或相似度硬拦。旧模板的场景/简述/输入/规则/边界/异常/输出是分析维度，可以由同一张表满足，不逐槽重写。
