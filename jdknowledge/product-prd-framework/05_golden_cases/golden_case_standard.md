# Golden Case 标准

每个 Golden Case 目录建议包含 `README.md`，并必须包含四件套：

| 文件 | 内容 |
|---|---|
| `README.md` | 案例说明、需求分类、适用边界和入选理由 |
| `01-input.md` | 原始需求输入、BRD/PM口述/Jira 摘要、待确认项 |
| `02-output-golden.md` | 最终高质量 PRD 全文；若基于原文做过修正，必须在文件头说明修正点 |
| `03-standard-elements.md` | 为什么这个 PRD 是 Golden：需求分析、影响面、实现路径、风险识别和可执行性 |
| `04-decision-log.md` | 关键决策点与依据：为什么这么设计、为什么不那么设计、来源是什么 |

## 入选条件

- 来源真实。
- 人工评审通过。
- 上线验证无重大返工；若历史材料未记录上线复盘，必须标注缺口，不能补写成已验证。
- 能覆盖一个明确需求类型或业务域典型坑。
- 输出可复用，不含无法脱敏或不可复用的临时信息。

## 使用约束

- `docs/training/raw-prds/` 和 `docs/training/raw-expanded/` 是候选池，不等同于已落地 Golden Case。
- 只有 `product-prd-framework/05_golden_cases/GC-*/` 下四件套齐全的目录，才能被 loader 和 PRD 写作流程当作 Golden Case。
- 无来源、无评审/上线证据的内容必须标 `[需确认]`，不得为了样例完整而编造。
