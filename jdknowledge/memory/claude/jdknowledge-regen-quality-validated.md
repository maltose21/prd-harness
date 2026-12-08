---
name: jdknowledge-regen-quality-validated
description: 2026-09-29四任务重生成验证结论——直出优于先膨胀再裁;PM语感10条已固化模板;知识库两个真缺口已回补(R033/R016)
metadata:
  type: project
---

# 重生成能力验证结论（2026-09-29，T1-T4 四任务）

## 核心结论
- **直出优于先膨胀再裁**：从 extract+语感基准直出（24/49/71/51 行）远好于旧流程"先生成 328 行再裁"——deliver 有两条路径，直出是默认优解。
- **PM 语感 10 条**固化在 `product-prd-framework/06_prd_templates/delivery_prd_template.md`：极简默认/零生成期痕迹/零方法论表演/结论直给/一件事讲一次/增量留现状删/源码实锤优于口述/举例标示意/待确认只留卡上线/头部去仓库名。T1-T3 喂基准 + T4 冷启动双验证（冷启动也直出 PM 形态=能力在模板不在 prompt）。
- **四任务保真度 45/45 零编造**（抽验事实全有据：input 原文/PM answers/域包/规则卡/源码）。

## 重生成暴露的知识库真缺口（已回补）
- `admin.shoppingbeans.jd.local-R033`：退款来源类型白名单=DUCC 配置项（T1 源码直查实锤，PM 口述只说"四种类型"）
- `bean-deduction-rule-R016`：商品标识黑名单能力已存在（T3 判"真新增"是错的——2023 需求已落地，检索只查了 newadmin.jpos 仓漏了 bean-deduction-rule）

## 教训
- "查无能力"要查**全部可能仓**再定性（T3 初判教训）；材料带"？？"的功能项不能静默丢弃（要标注待确认）；自造数值例子标"示意"。

相关：[[jdknowledge-l0-index-rebuild]]、[[shoppingbeans-mq-billing-not-deduct]]、[[prd-pm-trim-minimal-scope]]
