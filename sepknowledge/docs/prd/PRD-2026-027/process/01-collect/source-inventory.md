# 来源与范围 — PRD-2026-027

## 纳入

- 原始会话：`/Users/cuizhaoming1/.claude/projects/-Users-cuizhaoming1-Desktop/b786c64f-7aca-4eb3-8fcb-c25fab35ed75.jsonl`，实际在盘。
- 扫描范围：1–1491行；首条业务需求在3行，027 v1.2交付在1491行。1498行起为评估，不纳入原生成。
- 当前交付：`../deliver/final.md`，v1.2、待评审。
- 首份完整交付初稿：原会话239行Write的v1.0；与`/tmp/zero-prd-revision.todAIH/027-before.md`全文一致。不是extract或BRD。
- v1.1：`/tmp/zero-prd-fullscope.zCqxln/027-v1.1.md`；用于核实两轮返工，不替换初稿分母。
- 过程证据：log.md、knowledge-context-20261027.md、delivery-revision-20261029.md、独立审核10次日志、源码归档。

## 来源发现与排除

按需求编号、字段、标题在`~/.claude/projects`搜索顶层JSONL；候选路径见candidate-sources.txt。
- sepknowledge会话1539ccfe（2026-10-22）：同主题的此前生成，是历史材料来源，不是2026-10-27这次两项需求的真人输入；不归入本轮成本或互动。
- realprd两会话（2026-09-30/10-19）：匹配来自技能文档、其他PRD及任务报告；不属于本次生成。
- subagents不作为真人会话；其独立usage没有并入主线程去重账。

## 可得性体检

| 项 | 可得性 | 说明 |
|---|---|---|
| 真人输入、提问 | 有 | 原扫描12个候选回合；下一阶段逐条清洗 |
| 时间戳 | 有 | 活跃时长估算含027/028共享过程，不是027独占工时 |
| 原生usage | 有、需去重 | 396条块记录、198个响应身份；脚本原始累计重复计入同响应 |
| Skill/Agent调用 | 有 | 真Skill调用0；Agent启动14；工具返回成功不等于内部审核完成 |
| hooks | 无结构化生效记录 | 0条真拦截不能证明没有其他权限拒绝 |
| memory | 原扫描有噪声 | 多为技能名/路径/摘要，不能当记忆命中 |
| 子助手读取清单 | 部分 | 原扫描1条；不代表所有子助手或最终审核完成 |
| 知识读取 | 有 | 原生实际30次Read，另有索引查询；模板/产物提及不算知识读取 |

本次评估在当前会话执行组件步骤，不是独立审核；不创造用户accept/complete事件。
