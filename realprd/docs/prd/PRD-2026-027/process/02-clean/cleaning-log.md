# 清洗日志 — PRD-2026-027

## 输入
- 原始扫描：`scan_transcript.py <transcript.jsonl> --until-line 1047 --json`。
- 生成段 transcript：`3027425f-81de-4c6e-bae3-e96d4908e05b.jsonl` 的 `L1-L1047`。

## 处理动作
- 污染截断：`L1048` 起进入 PM 修订版比对和 `/prd-process-analyzer` 复盘请求，全部排除。
- 跨任务剔除：剔除 `L214` “福粒内容哪来的”等非 027 生成问题。
- 重复/语义合并：`L303` 与 `L306` 都围绕“无余额时力度怎么比”，按 1 批实质追问处理。
- 流程话术剔除：`进度如何了`、`要现在出交付版吗`、`要出原型吗` 等只算流程推进，不算产品口径问题。
- 提问价值归类：按“输入是否给全、知识库/代码是否可自决、用户回答是否落到方案、后续是否被修订”判定必问/多余/漏问。

## 输出
- AskUserQuestion 原始弹窗：3 次。
- AI 正文追问候选：8 轮。
- 真实实质问题批次：4 批。
- 必问加分：3 批。
- 风险确认：1 批。
- 本可避免减分：0 批。
- 漏问负分：2 项。
- 生成 session 内纠错：0 次。
- PM 修订版结果差异：9 处。

## 证据/命令
- `python3 ~/.claude/skills/prd-process-analyzer/scripts/scan_transcript.py <transcript.jsonl> --until-line 1047 --json`
- 关键行：`L241/L303/L306/L355/L674` 为提问；`L282/L361/L680` 为关键用户回答。
- 方案落点：`extract/answers.md`、`deliver/final.md`。

## 待确认/风险
- PM 修订版来自线下 PDF，属于结果侧验证，不属于生成 session 内纠错。
