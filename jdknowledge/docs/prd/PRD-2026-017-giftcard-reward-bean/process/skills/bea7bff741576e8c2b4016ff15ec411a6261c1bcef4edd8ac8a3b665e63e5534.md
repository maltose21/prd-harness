---
name: jdbean-deliver-pipeline
description: 核对本轮独立审核并生成京豆交付版。
---

# 京豆交付
执行 `python3 hooks/prd_flow.py deliver <PRD-ID>`。程序重新核对本轮证据、独立审核回执、当前清单和最新草稿版本，原样生成 `deliver/final.md`。交付稿与初稿分别保存；再次核验用 `python3 hooks/prd_flow.py verify <PRD-ID>`。需要改业务文字先写下一版草稿并复核，评审读过的版本保留。
失败、超时或缺少真实执行证据时，只给当前草稿、失败原因与续跑位置。京豆与上游的授权、身份、正反向动作和账务责任逐项核对。需要 Claim Ledger 的项目事实留在 process/ 的来源与决策记录中。
终版回采须由 PM 明确发起，按本项目原有评审或上线条件执行。
