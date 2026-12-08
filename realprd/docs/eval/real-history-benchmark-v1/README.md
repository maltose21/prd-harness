# realprd 真实历史 PRD 基准 V1

- 固定 6 个既有 golden 好样本和 2 个有真实首轮缺陷记录的坏样本。
- 每个样本绑定仓内相对路径、SHA256 和证据文件；源文件变化时必须重新评审并显式更新 manifest，不能静默改基准。
- `run_benchmark.py` 只复跑现行 L0 确定性检查。坏样本当前也可能通过 L0，这正说明机械门禁不等于语义质量。
- good/bad 标签来自历史评审，只用于同一批材料的改版对比；历史方案不是唯一正确答案。语义复评需独立 reviewer，当前脚本不冒充该步骤。

运行：

```bash
python3 -I docs/eval/real-history-benchmark-v1/run_benchmark.py --output docs/eval/real-history-benchmark-v1/latest-result.json
```

`ok=true` 仅表示样本指纹、证据和预期 L0 退出码一致，不表示 8 篇稿件都通过语义质量评审。

## 检索 A/B

`retrieval-cases.json` 从 PRD-2026-007/008/009 登记 10 个可回指真实正文的需求查询及必需知识卡。运行：

```bash
python3 -I docs/eval/real-history-benchmark-v1/retrieval_ab.py --output docs/eval/real-history-benchmark-v1/retrieval-ab-result.json
```

该脚本只读索引，不写 usage。2026-12-08 结果：基线 Top-5 宏平均召回 0.70、平均源卡 10,437.9 字节；BM25+bigram 为 0.833、21,769.3 字节，并使原全命中的“充值 状态机”查询退化。因此 `adopt_production_change=false`，生产排序未修改。
