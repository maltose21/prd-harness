---
name: dont-ask-what-code-already-answers
description: 追问前必须先穷尽 Core 层代码，代码已明确回答的问题（卡种排序关系/入口竞争机制等）不许问 PM
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e8889d96-e0bd-49d5-a862-85f3816863de
---

追问 PM 前，必须先把 Core 层代码（含 code-context 下的策略类源码）读到能回答为止；代码已经明确给出答案的问题，绝不能问 PM。

**Why:** 2026-06-18 购物车推卡 E卡策略 PRD，我问了「新增的 E卡充值入口与分堆原有卡入口是什么关系（竞争同一入口位 / 独立并存）」。PM 当场指出"这个问题不该问，线上已经有推荐逻辑，你看下 E卡/品牌卡/品类卡的关系再反思"。实际上 `GroupRecommendRechargeInfoStrategy.sortTargetCard` + `getSortWithCardBrandType` 已经写死：一级排序 品牌卡(2)>品类卡(1)>E卡(-1)，每个分堆排完序`只返回一个`（第一名）。三种卡本就在同一排序池竞争分堆唯一入口位——这是代码事实，术语表也定义了三者关系（E卡=通用，品类卡=限品类，品牌卡=礼品卡子集）。我没读到排序代码就问，等于把代码能答的当成产品决策点。

**How to apply:** 写推荐域/分堆类 PRD 前，先 grep + 读 `knowledge/code-context/.../strategy/` 下对应策略类的 sort/filter/recommend 方法，搞清现有候选池、排序键、返回数量。只有代码里没有、纯属产品/业务拍板的（如去重范围是全局还是每堆、判定口径、降级取向）才追问。涉及多卡种关系时先查术语表 [[project_card_platform_codebase]] 与 core/recommendation。区别于 [[feedback_must_ask_selection_detail_logic]]：模糊选取规则要问，但代码已固化的选取机制不要问。
