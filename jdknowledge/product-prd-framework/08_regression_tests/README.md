# 08 回归测试

本层是 P5 新库的回归入口，只索引和调度现成 eval，不重写 `docs/training/` 下的 runner、BRD、gold 或 grader。

## 索引

- `eval-method-map.md`：**评测总纲**——评测方法地图十法映射到本库资产（已落地/缺口/优先级），先读它知道本库评测体系全貌。
- `eval_cases.yaml`：当前激活的回归用例索引，已接入 `docs/training/eval-gap-questions/` 和 `docs/training/eval-ask-correctness/`。
- `golden_case_tests/`：预留给 Golden Case 结构测试。
- `known_bad_cases/`：已知坏例回归；`adversarial-cases.md` 是六类对抗样本集（弱暗示/别名盲区/规则例外/历史过期/材料冲突/跨域漏判），每例带输入+期望行为+关联规则卡+判据。

## 跑 `/extract` 缺口追问 eval

`docs/training/eval-gap-questions/` 已带 agentic runner，但该 runner 依赖支持 `pipeline`、`agent`、`args` 的旧 eval harness；普通 Node 会因 harness 缺失和顶层 `return` 失败。本层先接静态索引，待补 harness 依赖后再直接运行 runner。

- 主入口：`docs/training/eval-gap-questions/eval-workflow.mjs`。
- 审计入口：`docs/training/eval-gap-questions/core-audit-workflow.mjs`、`audit-pass1-adversarial.mjs`、`audit-pass2-breadth.mjs`、`audit-pass3-integration.mjs`。
- 静态用例：`brd/*.md` 与 `gold/*.gold.md`，完整列表见 `eval_cases.yaml`。
- 本地无 harness 时的替代跑法：逐条读取 `eval_cases.yaml` 中的 `brd` 和 `gold`，执行新 `/extract`，把输出与 gold 对照评分。

## 跑 `/ask` 正确性 eval

`docs/training/eval-ask-correctness/` 目前是静态 gold 集：

```bash
cd /Users/cuizhaoming1/Documents/trae_projects/jdknowledge
ls docs/training/eval-ask-correctness/gold/*.gold.md
```

- 运行方式：逐题读取 gold 中的问题，执行新 `/ask`，按 README 的 Correctness、No-Stale-Echo、Code-Verified、Business-Language、No-Fabrication 对照评分。
- 当前状态：runner 待补依赖/待建 `.mjs`，本轮不新造 runner、不改 gold 答案。
- 已接入题目：`q02-exchange-idempotency`、`q07-self-pop-discern`、`q08-priority-stack`、`q12-warning-subsystem`、`q17-service-fee-carrier`。

## 验收

```bash
grep "status:" product-prd-framework/08_regression_tests/eval_cases.yaml
grep -c "eval-gap-questions|eval-ask-correctness" product-prd-framework/08_regression_tests/eval_cases.yaml
```
