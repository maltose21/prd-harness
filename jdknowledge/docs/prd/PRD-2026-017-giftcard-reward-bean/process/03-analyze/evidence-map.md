# 证据映射表 — PRD-2026-017

| 报告结论 | 阶段记录来源 | transcript证据 | 产物证据 | 复算命令/脚本输出 |
|---|---|---|---|---|
| 提问价值总览（本可避免1） | 03-analyze/interaction-analysis.md | 4c855755...jsonl:L590/L592 | draft/v1 2.7 节 | dialogue_check.py 通过 |
| 提问后方案链路（R12→扣豆接口） | 03-analyze/interaction-analysis.md | L592 | deliver/final.md 商家视角逆向 | dialogue_check.py 通过 |
| 过程+结果纠错（10次） | 03-analyze/root-cause-table.md | L851/L970/L1145/L1176/L1244/L1344/L1374/L1384/L1411/L1430 | draft/v1-v10 + deliver/final | process_score.py -63 |

## 知识库怎么找到

| 要回答什么问题 | 先查哪个入口/规则 | 怎么找到(机制+证据) | 文件/证据全名 | 查到什么 | 对方案影响 | 缺口 |
|---|---|---|---|---|---|---|
| 商家发豆/计划能力 | 路由 FIN-005 POP商家京豆 | query-cards.sh 关键词"商家发豆" | applications/pop-bean/system_facts/business-rules.md | addPlan/appendPlanBudgetNum 现成 | 终稿确认"创建计划/追加"联调复用 | 无 |
| 豆池追加能力 | 路由 BUDGET-001 预算豆池 | grep 源码 appendJingbean | ~/jd-repos/jingbean_erp/JingbeanService.java | appendJingbean 现成 | 追加归 DMS，京豆只查余额 | 无 |
| 逆向回收能力 | 路由 FIN-001 回滚冲正 | read jifen-soa business-rules | applications/jifen-soa/system_facts/business-rules.md | rollbackeBeans/enforceConsume | 逆向=扣豆/扣货款复用线上 | 无 |
| 联调模板/golden case | 06_prd_templates + 05_golden_cases | （漏查，v6 才被用户点名后读） | integration_prd_template.md + GC-INT-001 | 联调五节骨架 | v6 起切联调形态 | **本轮最大检索缺口** |

## 流程证据

| 流程结论 | skill_sequence/产物证据 | 成功率证据 | loop/失败恢复证据 | 理想偏差证据 |
|---|---|---|---|---|
| 用 prd_flow.py 命令走了完整流程 | process/actions.jsonl（start/search/read/ground/review/deliver） | ground 通过、review pass(v3 手动) | review 两次 claude 子进程 300s 超时→手动跑 reviewer | 写作阶段没显式走 jdbean-prd-writer skill 的形态判断 |
| 独立审核 v3 通过 | process/reviews/1/request.txt + 手动 receipt | reviewer 判 pass | 超时后手动调 claude 拿 pass | 正式 review 命令未跑通，走的手动 |

## 待确认/风险

- 数据边界：知识检索通过 prd_flow.py 脚本内部 read/search，knowledge_trace 识别为标准检索调用 0 次——实际查证见 read-ledger.jsonl + source-lookup-record.md。
- 主会话 JSONL 是活文件，source 用冻结快照 session-frozen.jsonl。
