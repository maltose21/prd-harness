# 改造点质量分 · PRD-2026-015-miaosong-xml-jdbean

> **判定和扣分均可人工修改后重算**:改 changepoints.json 里对应项(状态/依据/attribution/verdict),重跑 score.py 即可。分不是黑箱——每一分都在下方依据表里有对应行。
> 权重来源:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-changepoint-scorer/scripts/weights.json`(可调,改完重算)。评分口径:**只看改造点对/错/漏/多余,不含任何文本采纳率**。

## 总分

| 项 | 值 |
|---|---|
| **产物侧净分** | **-45**(做对赚 25 − 救援费 70 − 终版缺陷 0;主分基座,合并层减②过程噪声得净提效分) |
| **改造点质量分** | **100 / 100** |
| AI 被扣总分 | 0 |
| 评估模式 | 有独立初版,评改造点 + 初版→终版演进 |
| 大改造点数 | 4 |
| 需人工核 | 0 条 |
| 输入不足(不扣AI) | 0 条 |
| 复核状态 | ⏳ 含 AI 初判项,**最终分以人复核后为准** |

## 依据表(逐条,可改后重算)

| 改造点 | 大/细 | 状态 | 演进 | 扣分 | 依据 | 置信 | 复核 |
|---|---|---|---|---|---|---|---|
| 识别新旧订单结构(按新增标识区分新/旧取数) | 大 | 对 | 后来改对 | 0 | 初版v1 §4.1只写“识别新结构标识”未落到字段；用户round5追问识别条件后，终版§2.1落到 checkOutTags 含 zyO2OSingle。主PRD:37、新示例:42 支撑。 | high | AI初判 |
| &nbsp;&nbsp;└ checkOutTags 包含 zyO2OSingle 时按新结构取数 | 细 | 对 | 后来改对 | 0 | 主PRD:37 checkOutTags=zyO2OSingle；新示例:42 Val 为列表含 zyO2OSingle | high | AI初判 |
| &nbsp;&nbsp;└ 原 sendpay1348=1、zyoTo=1 保留，不参与新旧判断 | 细 | 对 | — | 0 | 主PRD:37 sendpay1348 不变；主PRD:415-426 zyoTo 保留 | high | AI初判 |
| &nbsp;&nbsp;└ 同单自营秒送商品不混用新旧结构 | 细 | 对 | — | 0 | 主PRD:190 同单要不都新结构要不都老结构 | high | AI初判 |
| 返豆流水改从主商品节点取 O2O 销品 | 大 | 对 | 一次做对 | 0 | 初版v1 §4.2 已写“读取主节点的 O2O 销品”，方向一次做对；终版§2.2保留并补 SKU.Id 定位。主PRD:202-206。 | high | AI初判 |
| &nbsp;&nbsp;└ 流水直接取主商品节点 O2O 销品(CartXML 示例 SKU.Id) | 细 | 对 | — | 0 | 主PRD:202-206 O2O 移至主节点；新示例:42 SKU.Id | high | AI初判 |
| &nbsp;&nbsp;└ 不再依赖旧扩展 compositeMainSkuUuid 关联 | 细 | 对 | 后来改对 | 0 | CartServiceImpl.java:152-189 旧逻辑按 compositeMainSkuUuid 找主SKU；终版§2.2 明确不再依赖旧关联 | high | AI初判 |
| 计费改从库存快照取对应 B2C 供品 | 大 | 对 | 后来改对 | 0 | 初版v1 §4.2 只写“从扩展信息读取对应 B2C 供品”未落节点；用户round6追问节点后，终版§2.2 落到 stockDomainSnapshotData.vendorSkuList。主PRD:559。 | high | AI初判 |
| &nbsp;&nbsp;└ 一品多供结构下按销供关系取 stockDomainSnapshotData.vendorSkuList 中对应供品 id | 细 | 对 | 后来改对 | 0 | 主PRD:559 取 stockDomainSnapshotData 节点 vendorSkuList 中对应供品信息 | high | AI初判 |
| &nbsp;&nbsp;└ 按该供品获取商品资料 | 细 | 对 | 后来改对 | 0 | ProductInfoServiceImpl.java:131-164 按 skuId 取 shop_id/vender_id 商品资料 | high | AI初判 |
| &nbsp;&nbsp;└ 区分两层 vendorSkuList(主SKU扩展层独立列表 vs 库存快照内列表) | 细 | 对 | 后来改对 | 0 | 新示例:42/69 同时存在主SKU扩展层独立 vendorSkuList 与 stockDomainSnapshotData 内同名列表 | high | AI初判 |
| 供销身份判定(一体/分离按 supplyType 区分) | 大 | 对 | 后来改对 | 0 | 初版v1 §4.2 只写“供销分离不能误当供品”无 supplyType 值；终版§2.2 补 supplyType=1/2 及一体同SKU标1。结构示例:46/91/256-262。 | high | AI初判 |
| &nbsp;&nbsp;└ 分离时 supplyType=1 为 B2C 销品、supplyType=2 为 B2C 供品，计费取供品不误用销品 | 细 | 对 | 后来改对 | 0 | 结构示例:46 type1 销品、:91 type2 供品 | high | AI初判 |
| &nbsp;&nbsp;└ 一体时销供可同 SKU，示例记录 supplyType=1，不统一只筛 2 | 细 | 对 | 后来改对 | 0 | 结构示例:256-262 一体同SKU记录为 type1 | high | AI初判 |
| &nbsp;&nbsp;└ shopId 是秒送平台门店不是计费商家，计费商家按既有口径衔接 | 细 | 对 | 后来改对 | 0 | 结构示例:55-109 shopId 平台门店；OrderJpeasMqWorkServiceImpl:545 计费消息 setVenderId 无 shopId(用户round18代码实锤) | high | AI初判 |
