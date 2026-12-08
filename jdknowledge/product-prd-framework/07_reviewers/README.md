# 07 Reviewer

Reviewer 层把生成和评审分离：通用 Reviewer 先审结构、来源和业务语言；域 Reviewer 再按命中业务域攻击事实、边界和资损风险；输出压缩器最后整理成人类评审版。

## 组件

- `common_prd_reviewer.md`：通用 PRD 审查规则。
- `domain_reviewer_contract.md`：业务域 Reviewer 的统一契约。
- `domain_reviewers/finance_prd_reviewer.md`：finance 域专项 Reviewer。
- `output_compressor.md`：评审版压缩规则。
