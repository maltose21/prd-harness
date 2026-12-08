# sepknowledge 真实历史 PRD 基准 V1

正式登记 `PROGRESS.md` 已人工判定的 2 个好样本和 5 个坏样本，维度仅为：查看入口是独立管理视图，还是贴回现有任务列表/设置弹窗。

```bash
python3 -I docs/eval/real-history-benchmark-v1/run_benchmark.py --output docs/eval/real-history-benchmark-v1/latest-result.json
```

脚本只验证样本路径、SHA256、标签数量与证据是否漂移，输出明确标记 `semantic_evaluation_executed=false`。实际规则或 Prompt 改动后，须让独立 reviewer 对这 7 篇逐篇重评并另存结果。

不得将“齿轮”“同上”“入口字段是否存在”等字面特征恢复成硬闸：真实记录已证明 5 个坏样本会被漏掉，2 个好样本会被误伤。历史方案不是唯一正确答案。
