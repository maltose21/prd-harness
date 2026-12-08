# DS-promo-risk-delete-switch  ⟵ 对齐 design/promo-risk-delete-switch.md

【方案决策·必写】

- **选中方案**：活动商品维度复用 ctlFlag 空闲位 index=2 存"是否防风控删"，前端单选透传，促销创建把 promoRiskSourceDeletable 判定从店铺业务组级下沉到商品级。
  - **why**：
    - ctlFlag 有空闲位（index=2/3 空，已用 0,1,4,5,6,7,8,9）`[ActivityWareFlagBitEnum.java 全枚举]`，且同类布尔开关（免邮/实名/兑换限制/取消不回滚库存）全走 ctlFlag `[BaseActivityWareEditParam.java:198-249]` + `[ShopHandlerUtilService.java:493 getCtlFlagMap]`，加位是既有模式的自然延伸，零建表。
    - 透传链成熟：`BaseActivityWareEditParam` 已有一批同型布尔开关可仿；controller→soa→handler→service 路径现成 `[ActivityWareController.java:37/46 → SepShopActivityWareServiceImpl.java:166/191]`。
    - 波及面窄：三个相关符号全仓仅 3 处引用 `[codegraph grep]`，改动集中在促销创建单链路。
  - **取舍轴**：改动成本 + 与现状惯例一致性（优先复用现有机制、零迁移）。ctlFlag vs extInfo 之间选 ctlFlag，因为布尔开关走位图是本仓既有惯例，extInfo 当前只存复杂 JSON DTO（EXCHANGE_RESTRICTION 一个 key）。
  - **排除**：
    - **新建 DB 列存删除权限**：排除。ctlFlag 有空闲位、同类开关都走位图，新建列违背现状惯例且要 DDL 迁移，成本更高无收益。
    - **用 extInfo key 存**：次优。可行但布尔开关塞进"存 JSON DTO"的 extInfo 不贴合现状用法（extInfo 现仅 EXCHANGE_RESTRICTION 一个复杂结构 key）；ctlFlag 位更轻。列为备选（若 index=2 有历史脏数据占用则回退到 extInfo）。
    - **保持业务组级、只把更多业务组加进 DUCC 白名单**：排除。这是"配置档"解法，但满足不了需求——需求要的是**单商品**粒度，业务组白名单再细也到不了商品级，且商家无法自助（要运营改 DUCC）。
  - **置信**：~~中偏高~~ **中**（对抗降一档）。存储/透传/波及面全实锤（file:line 齐）；扣分项：①两个 deletable 参数语义无独立文档、靠参数名推 ②线上 DUCC 白名单真实内容是盲区 ③商品级 vs 业务组优先级是工程取舍未定 ④~~ctlFlag index=2 历史脏数据未核~~ 对抗已核实无占用（此盲区关闭）。

【对抗补漏·E 洞（reasoning 初版漏判，对抗阶段2 揪出）】
- 初版方案缓解写"编辑时 oldCtlFlag 带上新位别丢"，判断错了：shop 编辑链 `getCtlFlagMap`(:493) 从 param 布尔**整体重建、覆盖写、不 merge**；man 端(`ActivityController:719/990`)走另一条整体拷贝路径、不经 getCtlFlagMap。→ 新位必须同步进 getCtlFlagMap + BaseActivityWareEditParam，且 man/shop 双写路径都要处理，否则编辑时开关失效。已补进正文 §三/§四/§五/§七。这是 ctlFlag 复用方案的真实实现成本，不改变"用 ctlFlag"的选型（新建列同样要处理透传），但压低了"零成本复用"的乐观预期。

【存量翻转是本方案 load-bearing 的风险判断】
- 发现 `SepConfig.java:3481 new ArrayList<>(5901)` 是 ArrayList 初始容量参数、不是元素——所以默认白名单空、存量促销现多为"允许风控删"。注释"默认加京豆通"与代码不符。这条直接决定 5B 放大扫描的结论（默认防删=全店静默反转），是方案里最需产研盯的点。若研发确认线上 DUCC 实际配了白名单，则翻转面缩小，但方向不变。
