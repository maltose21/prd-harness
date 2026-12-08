# 当前稿交付检查

交付前显式检查指定稿，不依赖 Hook 是否被客户端触发。阅读版按实际内容连续编号；内部 draft 仍遵循现有分析结构。

## 调用

在已核实的 realprd 项目中执行（文件参数也可用绝对路径）：

```bash
bash hooks/validate-prd-l0.sh docs/prd/PRD-ID/draft/vN.md
bash hooks/validate-prd-source-coverage.sh --strict docs/prd/PRD-ID/draft/vN.md
python3 hooks/check_source_lookup.py docs/prd/PRD-ID/draft/vN.md
bash hooks/validate-prd-delivery.sh \
  docs/prd/PRD-ID/draft/vN.md \
  docs/prd/PRD-ID/draft/review-log.md \
  docs/prd/PRD-ID/deliver/final.md
```

- L0：显式目标缺失/不可读退出 2，不改验另一份最近稿。位置参数相对调用目录；旧 `PRD_L0_TARGET` 相对项目根的约定保留。无 PRD 的 Stop 自动调用仍不适用、退出 0。
- 来源：按功能/验收/性能标题一次解析，支持 Markdown 表格的独立来源列与同一条目的折行；来源不能跨条目继承。代码块、内部分析不算业务。`--strict` 缺来源、解析失败、缺文件或未识别应检查正文均退出 2；`--json` 返回实际条数、行号和错误。默认写后 Hook 仍软提示、退出 0。
- 配套清单：检查同 PRD 的 `process/source-lookup-record.md`——缺文件、第 1 部分只有模板占位、有「没查到」却无第 3 部分处理行、第 2 部分空表，均退出 2。同一检查以 `--hook` 形式挂在 PreToolUse Write/Edit/MultiEdit 上硬拦新建正文；门禁上线前已存在的历史稿缺清单只提示不拦。例行验收跑 `python3 hooks/check_source_lookup.py --report docs/prd`。
- 交付：三个参数明确指定 draft、真实审核报告和 final；返回 JSON，成功退出 0，缺失/过期/失败/超时退出 2。内部检查单项超时 30 秒，状态保留为未完成。

来源检查通过只证明标注形式可追溯，不证明来源真实支持结论。合法金额（含“返回 200 元”）不当成技术状态码，明确状态码表达仍拦截。配套清单检查只管清单本身填没填，管不到第 3 部分是否真抄进 §7——那条要 Reviewer D0 逐行对账。

## 审核绑定（复用现有报告，不另建状态引擎）

先完成最后一次修改后的完整当前稿独立审核。提供原始 BRD、最新明确回答、现状知识与真实项目根，保存实际读取清单及结论。主流程补核不能冒充独立通过。裁剪后核条件、金额、对象、否定词、判断顺序与输出等价；图片与图例需实际打开/渲染，不以文件存在证明可读。

在现有审核报告末尾追加唯一一块：

```text
<!-- realprd-review-binding
{JSON对象}
-->
```

JSON 字段：

| 字段 | 记录内容 |
|---|---|
| `schema_version` | `1` |
| `status` | 全部完成才能是 `passed`，否则 `pending` / `failed` |
| `independent_review` | `status`、真实 `reviewer` 标识、`independent` 布尔值、`scope: full-current-draft` |
| `format_equivalence` | `status`、对应报告原文位置 `evidence`、`checked` 数组：`conditions, amounts, objects, negations, order, outputs` |
| `draft` / `final` | 各自 `{path, sha256}`，必须正是命令指定的当前文件 |
| `report_sha256` | 绑定注释开始之前，审核报告正文 UTF-8 内容的 SHA-256；追加后不能再改正文 |
| `sources` | 实际读过的原始资料、最新回答、现状证据及方法规则的 `{path, sha256}` 数组；不能空、不补写没读过的文件 |
| `checkers` | 下列五个脚本的 `{path, sha256}`，`path` 用下表项目相对路径 |

必须绑定的校验文件：

- `hooks/validate-prd-delivery.sh`
- `hooks/validate-prd-l0.sh`
- `hooks/validate-prd-source-coverage.sh`
- `hooks/lib-prd-tech-scan.sh`
- `hooks/lib-prd-deliver-scan.sh`

其他绑定路径可绝对或项目相对。在审核/转换实际完成时记录摘要，不在旧通过报告上补当前哈希。规则、回答、报告、稿件或检查版本变化后重新核验；保存待审文件不等于正式通过。

**边界**：哈希与记录只证明版本一致性，不是来源真伪、语义正确或独立审查真实性的证明。仍需真实执行审核；程序回归样本的 `passed` 只验证程序行为，不能用于正式 PRD。检查结果存本期现有 process 记录，不追加到已绑定的报告正文。

## 技能资源与安装

修改后的完整技能目录安装到宿主技能根，保留源项目软链；仅改仓库不算安装。知识库、文档、Hook 与兄弟技能统一按用户指定或已选定且核实过的 realprd 项目根解析，不从安装目录或 shell 当前目录猜，不复制整库到技能中。

## 回归

```bash
bash tests/test-prd-tech-scan-shared.sh
bash tests/test-validate-prd-source-coverage.sh
bash tests/test-validate-prd-l0.sh
bash tests/test-prd-delivery.sh
```

全套 `tests/run-all.sh` 会重建知识索引，须在完整隔离副本运行，包含现有未提交内容，不只复制 Git HEAD。报告区分原有失败、新回归、静态规则检查、沙箱样稿、真实独立审核与客户端触发结果。
