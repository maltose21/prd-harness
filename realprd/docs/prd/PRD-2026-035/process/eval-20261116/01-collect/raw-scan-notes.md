# 01-collect / 原始扫描记录

## 扫描命令

```bash
python3 "$SKILL/scripts/scan_transcript.py" --until-line 2627 \
  "~/.claude/projects/-Users-cuizhaoming1-Desktop----/5903fab2-2b2b-4e70-b908-b12988d2a67b.jsonl" \
  --json > 01-collect/scan.json
```

输出 2,070,723 字节。`contamination_markers: []`、`suggested_scan_ranges: []`——扫描器未自动检出污染，截断点由人工按复盘触发行确定（见 source-inventory.md）。

> 首轮曾误把 `d9a26aa6` 一并扫入（`--exclude-contamination`，5.3MB），逐条核真人消息后确认是另一任务，已丢弃重扫。

## 数据可得性体检

| 信号 | 状态 | 实况与边界 |
|---|---|---|
| 真人消息 | ✅ | `human_message_count: 28`；`duplicate_human_message_count: 0`、`self_reference_message_count: 0`、`suspected_injected_doc_count: 0` |
| AI 提问 | ⚠️ 部分 | `askuserquestion_call_count: 0`（全程未用 AskUserQuestion）；`ai_question_events: 102` 全部来自 `assistant_text`，**含误识别**——首条即 `API Error: 400` 报错文本被当成提问，需在阶段 2 语义收敛时剔除 |
| token | ⚠️ partial | `token_usage_availability: partial`。743 条 assistant 记录中 633 条有 usage、**110 条 usage 无效**（`output_tokens_details` 不是对象，见 111 条 conversion_warnings），未计入。子 Agent 13 次调用只回传 7 条用量 |
| 时间戳 | ✅ | `message_time_availability: observed`，1310/1310 条消息有时间 |
| Skill 调用 | ❌（非故障） | `skill_calls: {}`。本次技能按会话硬规则经 Read SKILL.md 执行，不经 Skill 工具，详见 environment-adaptation.md |
| Agent 调用 | ✅ | 13 次，`agent_stats` 成功率 100%（general-purpose 10/10、Explore 1/1、default 2/2） |
| hooks | ❌ | `hooks_fired: {}`、`hook_blocks: 0`。本项目的 L0/聚焦/溯源门禁是**手工 bash 调用**，不是 hook 事件，故扫描器无记录——不等于未执行门禁（执行证据在 knowledge_accesses 的 Bash 条目） |
| memory | ⚠️ | `memory_files: {MEMORY.md: 1}`，`memory_slugs` 5 项（prd-reviewer 6、prd-source-coverage 4、prd-focused-writing 2、prd-writer 1、prd-writing-contract 1）。`memory_signal_scope: visible_text_mentions_only`——只统计可见文本提及，不代表实际记忆读写次数 |
| 知识库检索 | ✅ | `knowledge_accesses: 122` 次显式动作（Bash keyword_search 100 + Read direct_read 22）；`knowledge_mentions: 1076`、`distinct_files: 119` |
| 代码证据 | ✅ | `code_repo_hits` 命中 4 个 Java 文件路径、`graph_hits: {code-context: 27}` |

## 关键原始计数（供阶段 2/3 对账）

- `human_input_category_counts`（扫描器初判，**非最终分桶**）：direction_or_decision 14、business_context_or_rule_update 9、other_human_input 9、user_question_to_ai 8、correction_candidate 6、external_evidence_or_screenshot 3、initial_request 1
- `correction_candidate_count: 6`
- `time_cost`: active_hours 8.77 / active_blocks 16 / calendar_span_hours 264.61 / message_count 1843
- token：input_total 142,880,867（fresh 23,861,404 ／ cache_read 111,789,453 ／ cache_creation 7,230,010）、output 830,371、thinking 265,728
- `query_redundancy`: total_file_hits 1076、distinct_files 119、repeated_file_count 96
- `autonomy_overview`: decision_count 29、no_confirmation_count 7、confirmed_nearby_count 21、over_reach_candidates 1
