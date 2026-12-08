# 评测方法地图 · 京豆知识库落地方案

> 来源：`评测方法地图.pdf`（十法）+ `AI Native 落地&实践.pdf`（建设原则）。
> 本文件是知识库质量评测的唯一总纲：每种方法标注**已落地资产 / 缺口 / 优先级**，不重复抄写方法定义。

## 推荐组合（原文结论）

不追求完整金标，采用"自动校验 + 证据反查 + 抽样人工质检 + 小金标对比 + 历史任务回放"组合，各自分工：

| 方法 | 一期作用 | 本库对应资产 |
|---|---|---|
| Schema 自动校验 | 保证格式和治理字段合规 | `hooks/validate-prd-source-coverage.sh`（仅旧正文 Ledger 专项校验，非现行正文门禁） |
| 证据反查 | 拦截幻觉和过度推断 | `source-registry.yaml` 权威分级 + 稳定ID反查 `code_anchor` 到 `~/jd-repos` |
| 抽样人工质检 | 快速判断输出可信度和入库可用性 | `/harvest` PM 确认环节（写入前逐条确认） |
| 小金标对比 | 评关键召回和 baseline | `docs/training/eval-gap-questions/`（anchor 0.595→0.96） |
| 历史任务回放 | 验证是否支撑影响面分析 | `docs/prd/PRD-2026-003` + `PRD-2026-008` 回放产物 + `prd-process-analyzer` 过程复盘 |

## 十法映射表

### 1. 金标对比法 — 部分落地
- **已有**：`docs/training/eval-gap-questions/`（gap 检测 gold 集，anchor 0.595→0.96）；`docs/training/eval-ask-correctness/`（/ask 正确性 gold 集，静态）。
- **缺口**：gold 集覆盖有限（gap-questions + ask 两套），无业务规则抽取金标。
- **优先级**：中。现两套够一期用，扩金标成本高（PDF 原文也明确不建议全量金标）。

### 2. 抽样人工质检法 — 已落地
- **已有**：`/harvest` 的 PM 逐条确认流程（展示列表→全部/逐条/跳过）就是入库前人工质检；PRD 评审环节即抽样审核。
- **优先级**：维持。已闭环。

### 3. 证据反查法 — 已落地
- **已有**：现行 `process/` 查找记录、逐字摘录与决策记录 + `source-registry.yaml` 四级权威分级（代码验证 > TRD代码验证 > TRD业务描述 > AI推断）。旧 `validate-prd-source-coverage.sh` 仅用于显式复核旧正文 Ledger，不再作为现行正文门禁。
- **L0 支撑**：`knowledge/_index/cards.json` 规则卡带 `code_anchor` + `path/line/end_line`，可机器反查到源码；`bash hooks/query-cards.sh --anchor <symbol>` 反查规则。
- **优先级**：维持。这是入库前强制步骤，已成闸门。

### 4. 对抗样本法 — 已落地
- **已有**：`08_regression_tests/eval_cases.yaml` 已接入 `eval-gap-questions`（含 adversarial pass）；Golden Case `GC-FIN-001` 的 `04-decision-log.md` 记录坏例与纠偏；`known_bad_cases/adversarial-cases.md` 六类对抗样本集（T1 弱暗示/T2 别名盲区/T3 规则例外/T4 历史过期/T5 材料冲突/T6 跨域漏判，共 9 例，判据可机器判分）。
- **优先级**：维持。后续每轮真实 PM 纠错（如 PRD-011 v1→v4 的方向性错误）应回流新增样本。

### 5. 多模型/多轮一致性法 — 部分落地
- **已有**：Writer-Reviewer loop（`jdbean-prd-writer` 写、`jdbean-prd-reviewer` 独立上下文反向验证）本质是多轮一致性校验；`engine/graph_real.py` 的 review gate 有 `claude-self` 真实评审模式。
- **缺口**：无跨模型对比（只有同模型多轮）；无分歧统计。
- **优先级**：低。一致性不代表正确（PDF 原文局限），现 Writer-Reviewer loop 已够用。

### 6. 专家评审会法 — 已落地
- **已有**：PM 审阅纠错是 draft 收敛的必经环节；评审打回问题进 `09_feedback_loop/correction_retrospectives/`。
- **优先级**：维持。已闭环。

### 7. 历史任务回放法 — 已落地
- **已有**：`docs/prd/` 下 11 个 PRD 目录就是历史任务回放资产（含 process/ 过程数据和 eval-report）；`prd-process-analyzer` skill 可跨会话复盘；PRD-011 v1→v4 的重写轨迹完整保留了"知识蒸馏是否支撑影响面分析"的回放证据。
- **优先级**：维持。已闭环。

### 8. 消融实验法 — 缺口
- **已有**：无。
- **缺口**：未做过"无知识库 vs 原始文档 vs 治理后知识库"对照实验。
- **优先级**：低。样本少时结论易偶然（PDF 原文局限），适合后期证明系统价值时再做。

### 9. 规则/Schema 自动校验法 — 已落地
- **已有**：现行 `process/` 证据契约与独立 reviewer；`hooks/check-freshness.sh`（TTL 过期检查）；`product-prd-framework/_meta/index.yaml` 登记校验层及旧 Ledger 专项校验的边界。
- **索引校验**：`hooks/build-card-index.sh` 构建时**校验 README 登记与正文双向零漂移**（漂移即告警）；`hooks/check-anchor-drift.sh` 独立复查；`hooks/verify-all.sh` 19 项全量回归一次跑齐，索引只在隔离副本构建并比较。
- **优先级**：维持。这是每次知识变更后的必跑闸门（自动校验可作 CI）。

### 10. 运行期反馈法 — 部分落地
- **已有**：`09_feedback_loop/`（评审打回进回写队列）；skill-observer 采集 JD 前缀 skill 调用（Grafana 看板）；PRD 过程留痕到 `docs/prd/<id>/process/`。
- **缺口**：无"知识被引用后的采纳率/修改率/误导案例"指标——L0 索引已把 retrieval-hits 留痕契约化（loader 输出必带命中清单），但下游采纳数据尚未回流。
- **优先级**：中。留痕基建已就位，等真实使用数据积累。

## 一期执行结论

按 PDF 推荐组合执行：**自动校验（已有+扩容）→ 证据反查（已有+L0 加强）→ 抽样质检（已有）→ 小金标（已有两套）→ 历史回放（已有）**。

唯一需要新建的高优先级缺口：**对抗样本集**（`08_regression_tests/known_bad_cases/`，按 PDF 六类样本构造）。
