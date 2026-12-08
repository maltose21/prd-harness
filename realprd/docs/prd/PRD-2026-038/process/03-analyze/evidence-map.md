# 报告证据映射 — PRD-2026-038

原始transcript全路径见01-collect/source-inventory.md；normalized副本行号完全相同。

| 结论 | 阶段记录 | 原始定位 | 产物依据 |
|---|---|---|---|
| 2真人纠错，0澄清/其他 | 02-clean/dialogue-buckets/summary | 681、850；排除3、361、413、640 | dialogue_check通过 |
| 上线11.24 | interaction-analysis.md | 681；Write763 | 阅读版§5、review-log首轮修订 |
| 表达及范围纠偏 | root-cause-table.md | 850；Write922、Edit923/940 | review-log选文修订，当前阅读版§2—§4 |
| 初稿不是extract | 01-collect/artifact-inventory.md | Write456、463 | 恢复的完整分析/阅读稿 |
| 主文本/语义率1.3%/49.3% | analysis-log.md、adoption-* | 首稿456、最新922 | v2 summary，75单元 |
| 阅读层27.5%/55.0% | readable-comparison/adoption-* | 463、922 | v2 summary，40单元 |
| usage去重115份 | 01-collect归一化映射 | 原始1—976 | scan.json、map；冲突0 |
| 独立8次1有效7失败 | flow-analysis.md | 149/150/292/307/308/378/448/481及返回 | review-log真实成败 |
| 不能称流程完成 | flow-analysis.md | 485及最后交付 | meta仍draft，deliver未执行 |
| 本地代码不代表现网 | ../evidence.md | 原生成读取及快照核查 | 2026-07-01快照，没有远程/现网调用 |
| 知识如何查到及影响 | kb-inventory.md | 显式Read115等、索引118 | 主流程/范围过滤自报清单 |
| hooks不等于业务拦截 | analysis-log.md | 结构化hook事件 | scan hooks258，block0、error0 |
| 模型工具决策未获授权 | root-cause-table.md | Agent19 | 用户全局模型规则及目标不可用 |
| 本次过程扣分14 | process-judgements.json | 每项各自原始定位 | process-scored.json、process-score.md |

## 复算入口

- `adoption_rate.py --aggregate`：主/补充各自units及judgements。
- `dialogue_check.py dialogue-buckets.json --scan-json scan.json`：真人全覆盖和算术。
- `process_score.py process-judgements.json`：默认权重，逐条事件按时间。
- `check_process_report.py <PRD目录>`：八指标、两率与耗时口径准入。
- `render_html.py`：分别使用过程技能和合并技能渲染，禁止手拼HTML。

知识明细完整8列表及代码全名在kb-inventory.md，合并使用该文件的来源，不从记忆临时补表。
