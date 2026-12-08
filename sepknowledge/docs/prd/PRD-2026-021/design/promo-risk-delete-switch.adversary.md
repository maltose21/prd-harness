# 对抗报告：价格风控删除权限下沉方案

> 对抗 subagent（context 干净 + codegraph 独立查证）产出。两阶段：查产出物 + 查 reasoning。基准 origin/release。

## 阶段1 · 查产出物（独立验方案实锤）

| 点 | 结论 | 证据 |
|----|------|------|
| A ctlFlag 空闲位 2/3 | **对（地基成立）** | `ActivityWareFlagBitEnum.java` 全枚举占用 0,1,4,5,6,7,8,9；index=2/3 空闲；全仓无对 bit 2/3 的魔数位运算 |
| B 白名单默认空 | **对（地基成立）** | `SepConfig.java:3484 new ArrayList<>(5901)` 是 ArrayList 初始容量=空 list（对比 :3398 Arrays.asList 才含元素）；`@LafValue` 注释"默认加京豆通"与代码不符、注释骗人，代码为准。存量"多为可删"结论正确 |
| C builder 可读 ctlFlag | **对** | `PromotionBuilder.buildCreatePromoParam(Activity, ActivityWare, Business):32` 入参含 activityWare，`ActivityWare.java:145` 有 ctlFlag；但现 builder 体内未读 ctlFlag，需新增 getCtlFlag() 读取 |
| D CreatePromoParam 无删除字段 | **对** | `CreatePromoParam.java:19-46` 全字段无 deletable，需新增 |
| **E ctlFlag 编辑覆盖 + 双写路径分裂** | **中等洞（方案缓解描述错）** | 见下 |
| F 波及面仅 3 处 | **对** | promoRiskSourceDeletable 仅 :449；promoOtherSourceDeletable 仅 :447；isBusinessGroupSupportPromoNotDeleted 定义:3486+调用:448；删除权限 extInfo 全仓仅 createPromo 一处写，无促销重建旁路 |
| G 编辑是否绕过新判定 | **对方案有利（不绕过）** | 编辑走 `ActivityServiceImpl.updatePromotion():1141` = deletePromo + createPromo(:1197)，编辑=删了重建、**必过新判定**；但仅 ERP 执行(:1151)、activityWare 从 DB 重查(:1160) 读已持久化 ctlFlag → 开关在编辑生效**取决于 E 是否正确落库** |

### E 洞详情（中等，必修）
- 方案原写"编辑时 oldCtlFlag 带上新位别丢"——**判断错了**。实际：
  - shop 编辑链 `ShopHandlerUtilService.getCtlFlagMap():493` **只从 8 个 param 布尔重建 map**，`buildFlag`(BitOptEnumTool:14) 从 0 累加，`setCtlFlag` **整体覆盖、不 merge oldCtlFlag**。→ 新开关若没同步加进 `getCtlFlagMap` + `BaseActivityWareEditParam`，编辑任意商品时新位被写 0（丢配置）。
  - **man 端**编辑 `ActivityController.java:719/990` 走 `setCtlFlag(oldActivityWare.getCtlFlag())` 整体拷贝、**不经 getCtlFlagMap** —— 两条编辑写路径行为分裂，man 端改该开关不生效（除非也改 man 端路径）。
- **联动 G**：编辑时促销删了重建会 DB 重查 ctlFlag，E 破则重建读到脏 ctlFlag、开关在编辑场景失效。
- **处置**：非致命（不推翻方向），步内修正——方案 §三改造须显式列"新位同步加进 getCtlFlagMap + BaseActivityWareEditParam"，§四风险点补"man/shop 双写路径分裂需一并处理"，§五迁移项补此约束。

## 阶段2 · 查 reasoning（拿代码事实反驳）

| reasoning 条目 | 反驳结论 |
|---------------|---------|
| L7 `BaseActivityWareEditParam.java:198-249` freeShipping | 文件实际在 jd-sep-shop-api（非 soa），freeShipping 确在 :198 ✓，getCtlFlagMap 在 ShopHandlerUtilService:493 ✓ — **无硬伤** |
| L8 透传链 | getCtlFlagMap→setCtlFlag 链真实（4 handler 命中）— **基本成立** |
| L9 三符号仅 3 处引用 | 与 F 实测一致 — **无硬伤** |
| L15 置信"中偏高" | **虚高一档 → 应降为"中"**。利好：盲区④ index=2 脏数据已核实无占用（收窄）；但 reasoning **漏了 E 洞**（ctlFlag 整体覆盖 + man/shop 双写分裂），是可证伪的分析缺口 |
| L18 存量翻转、行号 | 方向对；行号 3481 应为 3484（漂移，非硬伤）|

## 综合结论
- 方案**方向成立、地基（A/B）实锤为真、波及面窄（F）、编辑不绕过（G）**。
- **1 个中等洞 E**（编辑 ctlFlag 覆盖写 + man/shop 双写路径分裂）→ 步内修正，已补进方案 §三/§四/§五。
- 无致命洞、无需回弹重判。置信从"中偏高"降为"中"。
