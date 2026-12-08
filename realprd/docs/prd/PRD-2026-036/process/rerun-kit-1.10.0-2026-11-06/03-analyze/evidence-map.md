# 重跑证据映射

| 结论 | 新阶段来源 | 原始/产物依据 | 检查 |
|---|---|---|---|
| 活跃4.13小时，跨度65.38 | 01-collect/scan.json | time_cost及1503条带时间记录 | 新扫描计算 |
| 四类token不可得 | 01-collect/scan.json | 723助手消息无usage | 覆盖及转换警告 |
| 9=2+0+7 | 02-clean/dialogue-buckets.json | 真人577/591/850/863/1277/1284/1296/1355/1404行 | dialogue_check退出0 |
| 0批实际业务问题 | 03-analyze/interaction-analysis.md | 255行内部路由与577行流程核验不构成问答 | 语义逐条剔除 |
| 有初稿、无正式终版 | 01-collect/artifact-inventory.md | 原draft/v1、reading-v1、review-log及full-run状态 | 两率不计算 |
| 真流程未完成 | 03-analyze/flow-analysis.md | 33次调用序列及全流程blocked | 工具ok不当独审完成 |
| 过程实扣59 | process-judgements.json | 12调度、12环境、1篇幅，25条时序重建 | process_score退出0 |
| 首次实际未映射模型请求 | process-judgements.json | 新原记录14调度、19返回，claude-fable-5-1 | 不推定所有opus都实切 |
| 5项改进建议 | 03-analyze/improvement-actions.md | 两次纠偏、恢复失败、精度意见与计量缺口 | 不即兴补业务规则 |
| 新旧基础数据一致 | 03-analyze/rerun-comparison.json | 旧新scan/分桶/分账 | 比对实际JSON |

## 独立资料盘点

独立任务已完成，四份终稿从其真实工作树以新文件名保存为kb-inventory-completed.md/.json和process-extras-completed.md/.json，未覆盖其先前原始底账。
主流程逐项对照原始转换记录：278个唯一Read调用的工具ID、文件、源行和请求范围均一致；76个文件，知识/规则/模板48个、代码上下文28个，另7个仅自报检索。
44条断言及29个无近邻确认候选与新扫描一致；17项有当时依据，12项为流程、归档、标题或未采用意见，未证实越权，不认定业务规则全部正确。
检索词未留痕79行、显式动作311次和逐轮合计已独立复算。已核对原自报清单和恢复归档的关键文件定位及索引表达式。
检验结果：independent-evidence-check.json。全过程未重新访问业务Java、未重审业务对错，也不把本轮盘点量加回历史生成。

## 原始定位

zero-normalized.map.json为1816条JSONL归一行到原始文件/真实行号的一对一映射。
扫描仅1–1503；1504是精确的首次评估触发语，后续全部排除。不存在容器起始行冒充消息行的问题。
本轮所有判断为AI初判，未新增独立业务内容审核或生产调用验证。
