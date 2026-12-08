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
