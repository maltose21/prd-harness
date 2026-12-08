# 知识检索与方案落点

先确定会话及版本。原始主记录冻结到复盘触发前。检查每个已纳入的 Agent/Task 响应，沿明确的调用 ID 和子助手 ID 查找子日志。可获取的子日志加入独立来源项，记录父调用；没有 ID 或没有日志分别记原因。只按任务目录、时间相近或父提示列过文件不能归入。父返回报错和子任务报告内的失败也要各自保留。

## 整理记录

可运行 Python 时，先用 `capture_transcripts.py --main <JSONL> <生成结束行> --out-dir <process>/01-collect` 留存精确行范围。多主会话重复 --main。已冻结而缺派生产物时，用相同目录和知识根参数执行 --resume。capture 自动验证可定位的原生 Claude 子日志，其他客户端保留明确未关联状态。

`knowledge_trace.py <manifest.json> --out <knowledge-trace.json> [--knowledge-root <本项目原生知识根>]` 对同一冻结范围的结构化调用和返回配对。清单的 sources 项含 path、role（main/subagent）、from_line、until_line、sha256，子日志另记父调用与来源。新采集的 path 为快照绝对路径（默认落系统临时区）；旧记录相对清单目录的相对路径仍按原目录读回，向后兼容。综合工作流使用 01-collect/source-manifest.json 与同目录 knowledge-trace.json；按需传 --knowledge-root。不能观察结构化调用的客户端，人工按可见记录填写同样字段，标明范围。

- 关键词查询记录原词、真实搜索范围、返回片段及文件定位。零命中计一次查询，不能据一次零命中判定整个库没有答案。
- 直接读取记录文件/卡片及 offset、limit 或实际节锚点。看见正文才写“读到”，索引和目录返回单独解释；无关键词是读取方式的正常情况。
- 业务知识、方法/索引、代码、原始需求/任务产物分列。组合命令可能涉及多类。复杂脚本和不可见的检索行为保留未识别范围，宽匹配的 knowledge_accesses 只用于找线索。
- 读取之后，比较当时实际返回与后续决策或版本：采用、核验现状边界、参考后调整、明确排除、证据不足、用途待核。用语义核对解释为何成立。相同文案、有引用标识或当前库有同一句都不足以证明当时知识影响了决策。
- 每条重要结论保存真实返回原文、调用与返回行、落点原文和版本。可在 knowledge-use-review.json 按 v1 记 items，字段 id、source、source_sha256、tool_id、call_line、result_line、fact_quote、destination、destination_sha256、destination_line、destination_quote、rationale。复核单保存为 03-analyze/knowledge-use-review.json。加 `--review` 可复核引文和落点，收尾用 `--verify <knowledge-trace.json> --scan <scan.json> --review <复核单>` 重放。主会话范围须与指标来源一致。

正文先放一行从已核台账生成的统计，再用少量案例写清查证和方案去向。公式和话术说明留在附件。

```bash
python3 "<本技能目录>/scripts/knowledge_trace.py" "<来源清单>" --verify "<逐调用台账>" --scan "<扫描账>" --report-summary
```

有用途复核单时追加 `--review "<用途复核单>"`。把输出行复制到「知识库查了什么，哪些用到了」，保持原文。有日志但未逐条核用途时只给检索结果和待核。缺可重放账本时写可见范围，不给总次数。采用、排除或参考后改造逐条用原返回与落点支持。子助手日志需能从纳入范围内的父调用追到已配对返回及对应会话。请求、返回、读到正文及方案采用各有不同分母；未逐条复核用途时别报采用率。详细清单与阶段故障留在附件，列表中只复述一次失败和缺口。
