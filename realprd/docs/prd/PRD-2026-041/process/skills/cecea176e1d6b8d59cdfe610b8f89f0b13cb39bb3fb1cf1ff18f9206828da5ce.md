---
name: card-deliver-pipeline
description: 核对本轮独立审核并生成卡中台交付版。
---

# 卡中台交付
执行 `python3 hooks/prd_flow.py deliver <PRD-ID>`。程序重新核对本轮证据、独立审核回执、当前清单和最新草稿版本，原样生成 `deliver/final.md`。交付稿与初稿分别保存；再次核验用 `python3 hooks/prd_flow.py verify <PRD-ID>`。需要改业务文字先写下一版草稿并复核，评审读过的版本保留。
失败、超时或缺少真实执行证据时，只给当前草稿、失败原因与续跑位置。到账时机、取消粒度、赠金和本金次序、重复事件只核对本需求触发的分支。
终版回采须由 PM 明确发起，按本项目原有评审或上线条件执行。
