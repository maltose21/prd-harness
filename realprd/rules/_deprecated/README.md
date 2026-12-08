# 已归档的 rule（pattern 失效 + 功能被 hooks 接管）

这 3 条 rule 的 `pattern` 是 `docs/prd/.*/output\.md`——旧流程的 PRD 输出路径。新流程（extract/design/draft/deliver 四段）的 PRD 写到 `design/feature-list-v*.md`、`draft/v*.md` 和 `deliver/final.md`，**pattern 匹配不上，rule 对新 PRD 已失效（哑闸）**。

且它们的功能已被 hooks.json 里 pattern 正确的活 hook 完全接管：

| rule | 查什么 | 谁接了（活 hook，pattern 盯 draft/v*.md） |
|---|---|---|
| no-code-in-prd | PRD 不许出现类名/方法名/HTTP码/表名 | PreWrite `validate-prd-write.sh` + Stop `validate-prd-l0.sh` 命令硬门禁 |
| prd-output-format | PRD 必须含标准章节 | Stop `validate-prd-l0.sh` 硬卡章节完整性 |
| source-annotation | 每条规则/边界/异常要有 `[from:]` | PostToolUse 溯源覆盖率检查 + Stop agent Step3 查真伪 |

2026-07-09 归档，功能零损失。**唯一活跃 rule 是 `knowledge-format.local.md`**（pattern=`knowledge/(modules|core)/.*\.md`，路径有效，且与 hook 互补）。

> 若未来 PRD 输出路径改回 output.md，或想恢复 rule 层校验，从这里取回并改 pattern。
