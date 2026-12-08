---
name: sep-deliver-pipeline
description: 核对本轮独立审核并生成积分商城交付版。
---

# 积分商城交付
执行 `python3 common/hooks/prd_flow.py deliver <PRD-ID>`。程序重新核对本轮证据、独立审核回执、当前清单和最新草稿版本，原样生成 `deliver/final.md`。交付稿与初稿分别保存；再次核验用 `python3 common/hooks/prd_flow.py verify <PRD-ID>`。需要改业务文字先写下一版草稿并复核，评审读过的版本保留。
失败、超时或缺少真实执行证据时，只给当前草稿、失败原因与续跑位置。新增页面或控件要交真实入口、操作路径与命中状态的渲染图。按 common/knowledge/interaction-path-matrix.md 和 action-entry-path-matrix.md 核对。复用页面或纯后端只写实际差异。交付必须同时包含 final.md 和由同稿生成的 final.docx，Word 内须嵌入已审的原型图。
终版回采须由 PM 明确发起，按本项目原有评审或上线条件执行。
