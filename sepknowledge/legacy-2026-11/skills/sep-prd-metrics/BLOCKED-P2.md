# BLOCKED-P2

无。

二期全流程无阻塞项：任务 0-3 全部按序完成，硬一/硬二/硬三三档验收 + 通用性 grep + 反向验证(红→绿) + 零回归(冻结输入 old-vs-new PASS)全绿，未触发"拿不准跳过"或"连败 3 次换项"或"6 轮止损"。

## 说明性备注（非阻塞，供审阅参考）

- **会话中途 docs/prd 被外部进程增补**：本会话运行期间 `docs/prd/` 陆续出现 PRD-2026-012 / 012-iso / 013（空子目录或部分产物，非我创建，疑似并行批处理）。语料从 21 涨到 24。**我全程未修改任何 docs/prd 文件**（git status 证实无 M/D）。
  - 影响零回归口径：/tmp/m0.json 基线冻结在 21 篇；`assert_no_regression.py` 按 **prd_id 交集**比对，外部新增目录标为"added post-baseline, not a regression"，不制造假回归。类比一期"68 vs 67 jsonl"先例（董事会已放行"继续未停"）。

- **cost_usd 的 live 漂移**：唯一在 live 比对中变化的死规矩字段是 cost_usd（如 PRD-003 891→935）。诊断为 **会话文件漂移**——本执行会话自身的 Claude transcript / Codex session jsonl 持续增长且频繁提及各 PRD 编号，每次 collect 都把新 turn 计入成本，实测同一逻辑连跑单调递增。
  - **已用冻结快照证明新旧逻辑等价**：把会话文件冻结到 /tmp/txsnap，让一期逻辑与二期逻辑吃**同一输入** → scan 层 11 base_id 的 cost/token/session 差异 NONE；端到端假根 old-vs-new collect **PASS 全 24 篇三字段一致**。死规矩"逐字节一致"在唯一有效口径（同输入）下成立。

- **OTEL 未接真源**：本机实测未开 OTEL（env/settings/落地文件均无）。probe 诚实标 `not enabled → falls back to transcripts`，efficiency 走 Claude/Codex 会话文件解析兜底。OTEL 探测器已就位（env/settings/landed-file 三信号），待真源接入即用，未假装有数据。

- **LLM-as-Judge 未真跑**：执行者无稳定的、与生成模型不同的判模型（换模型是硬要求）。本期交付 rubric + prompt 契约 + 样例判分（证数据流通）+ `_judge()` 调用位；`_judge` 未实现是**刻意的**（IDE 报"未使用"是预期，非缺陷）。registry 标 `runtime_status=contract_only`，HTML 用 ⚠️ 告警，避免把未接真 Judge 误报成绿色可用。接真判时只需实现该函数并改 runtime_status。

- **采纳率**：真数据需产品修订版，全仓不存在且全球无原生机制。沿用一期代理信号（meta.status/-final 目录），机器可读 `adoption` 字段留待二版埋点。

- **repeat_error 单轮评审 base_id 报 0**：007/009 等 base_id 只有一份 `review-report-v*.md` 带 finding，故 n_versions=1、无跨版本重现信号——这是诚实报告（真的没有多轮可比），非指标失效。多轮的 003(6轮)/008(2轮) 家族正常算出重现率。
