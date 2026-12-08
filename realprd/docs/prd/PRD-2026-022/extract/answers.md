# PRD-2026-022 PM 回答记录

## 第 1 轮（2026-08-11，对应 extract/v1.md 的 Q1~Q3）

**Q1｜四级地址对应哪个地址位？**
> PM：**收货地址**的四级地址，每个地址应该是一个 id。
- 结论：= `deliveryAddress`（商品配送/收货地址），非 locateAddress/storeAddress。
- "每个地址是一个 id" → 对应 `AddressInfoVo` 的四级字段均为 Integer id（provinceId/cityId/countyId/townId），符合现状字段类型。
- 影响：收货地址在礼品卡策略链路已四级透传（`buildOrderProductInfo` setDeliveryAddress→四级全 set），礼品卡侧零改造成立。

**Q2｜引凤全球售涉及哪类卡？**
> PM：**所有卡都涉及**。
- 影响：激活 v1 的开放项 O-1。品牌卡（沃尔玛卡）走独立策略链路(brandCard→CCP 消费卡平台)，v1 只核查了礼品卡策略链路。必须补查品牌卡/CCP 链路是否同样透传收货地址四级，否则该分支可能是真 gap。

**Q3｜勾卡+用卡都要还是只其一？**
> PM：**都要**。
- 结论：勾卡(选卡试算)+用卡(核销)两条链路都需透传收货地址。礼品卡策略侧两条链路均已核查透传✓。品牌卡侧两条链路待补查。

## 第 2 轮（2026-08-11，对应 extract/v2.md 的 Q4~Q5）

**Q4｜沃尔玛卡是否在本需求范围内？**
> PM：**沃尔玛卡不关注**。
- 结论：沃尔玛卡出范围 → C-2（品牌卡策略/CCP 链路真 gap）**移除**。TR-1（CCP 能否收地址）随之不需研发确认。
- 影响：唯一真 gap 消失，全需求回落为"礼品卡策略链路零改造 + 三方联调"。所有 in-scope 的卡（E卡+品类卡+时尚1082/健康品牌1088/外卖品牌1089）都走礼品卡策略，收货地址四级已透传。

**Q5｜收货地址取哪一个（多商品多地址）？**
> AI 自定（未追问 PM）：卡中台现状逐商品透传各自 deliveryAddress，不做地址归并。
- 依据：`buildOrderProductInfo` 对每个 ProductVO 各自 setDeliveryAddress `[实锤:AbstractGiftCardStrategy.java:458]`。无论一单单一地址还是多商品多地址，卡中台都逐商品原样透传，实现无差异 → 属代码事实，无需 PM 追问（遵循"追问前先穷尽自己能定的"）。
