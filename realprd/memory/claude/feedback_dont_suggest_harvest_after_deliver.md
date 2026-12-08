---
name: dont-suggest-harvest-after-deliver
description: PRD 跑完 deliver 不等于终版确认，绝不在 PRD 生成收尾时建议/触发 /harvest；知识沉淀等线下评审通过+上线后由PM发起
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e8889d96-e0bd-49d5-a862-85f3816863de
---

PRD 走完 /deliver（meta=phase-3-deliver-done）**不等于**终版确认，更不等于需求上线。**绝不在 PRD 生成流程收尾时主动建议或触发 /harvest 知识采集。**

**Why:** 2026-06-18 购物车 E卡择一 PRD 跑完 deliver 后，我在收尾建议里说"建议运行 /harvest 采集购物车分堆推荐场景知识"。PM 指出这违反核心原则11 / [[feedback_no_knowledge_write_during_prd]]——知识库只记录**系统现有事实(已上线)**，不记录**PRD的需求计划(未上线)**。这份 PRD 刚生成、未评审、未上线，对它 harvest 等于把未落地需求当真相写进知识库。三道闸本该拦住我却都没生效：①核心原则11 ②harvest.md Step1 的前置门"必须确认已通过评审、是最终确认版本(非草稿非评审中)" ③我自己在 v3 §9 写了"待终版+上线后沉淀，当前不执行"，转头却建议 harvest，自相矛盾。

**根因**：把"AI pipeline 跑完"的完成感误当成"可进入知识沉淀"的信号。真正信号是"线下评审通过 + 需求上线"。deliver-pipeline 模板里"建议运行 /harvest"是占位话术，我机械照搬没过原则闸（违反 prd-writer Rule1：照搬模板前先过原则）。

**How to apply:** PRD 生成（extract/draft/deliver）收尾时，正确表述是"终版已交付，知识沉淀等这份 PRD **线下评审通过并上线后**再由你发起 /harvest，现在不做"。harvest 的唯一合法触发：PM 明确说"这份PRD已评审通过/已上线"。区分两类 harvest 触发时机：模板里的占位提示 ≠ 当前可执行。deliver-done 是 AI 产出完成态，不是需求确认态。关联 [[feedback_prd_altitude_calibration]]、[[feedback_knowledge_confirmation_gate]]。
