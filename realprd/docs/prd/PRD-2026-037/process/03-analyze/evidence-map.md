# 证据映射

- 耗时→01-collect/scan.json.summary.time_cost。
- token→02-clean/token-usage-dedup.json.metrics，不使用原始重复累计。
- 对话→02-clean/dialogue-buckets.json、dialogue-summary.json及interaction-analysis逐回合原位置。
- 两率→adoption-summary.json v2、adoption-judgements及adoption-main-review；首次稿→initial-draft-provenance。
- 流程→scan.skill_sequence按时间排序、flow-analysis，工具成功率只代表工具返回。
- 知识→kb-read-verification中tool_use_id实际配对，索引命令→raw-evidence-index。
- 过程扣分→process-judgements.json真实原话与对应行，process-scored.json脚本结果。
- 建议→root-cause-table，覆盖12轮形态纠偏、后补范围、留存变化、执行与测量缺口。
- 云端V4≠V7→meta.yaml、latest-status.md；静态/模拟≠生产。

- 补采：gap-review-final.md:47–116确有独立自报；原scan.read_manifest_seen=0不代表没有。8份知识与15源码清单单列于kb-inventory/code-inventory-archive，未假称本轮重读或生产核验。
