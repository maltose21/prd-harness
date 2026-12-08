# OCS 计算与 SDK 复用取证 — PRD-2026-030

日期：2026-10-29｜状态：主流程取证与当前稿补充，非正式 gap 落档、非独立审查报告。

## 1. 结论及边界

**确实存在可引入的 OCS 计算核心 jar，而且已有真实业务调用。** 优先复用计算能力比默认自研分摊合理；但本次没有运行 SDK，不能写“引包即可上线”或“积分商城已经接入”。

- 已核实：SDK 坐标、现有依赖版本、调用入口、子品平铺、明细标识映射、费项分摊、普通／营销豆二次拆分及守恒检查。
- 未核实：OCS 本体算法与全部契约、推荐版本、是否完全离线、初始化配置及隐含依赖、本次组套与数量级适配、正式订单与试算的一致性。
- SDK 提供计算，不自动等于兑换父子建单、商城按商家／仓库履约拆单或原积分后端多次部分退款。
- 本稿提出的“购买明细先确定，兑换子单按实际履约结果形成”是产品建议，不是从 OCS 源码反推的现行拆单规则。

本次仅交付 [V0.2 当前评审稿](file:///Users/cuizhaoming1/Desktop/积分商城虚拟组套兑换_PRD_20261029_V0.2.md)，原 V0.1 不改。未生成 final.md、final.docx；没有接入代码或上线测试。

## 2. 原始追加需求与取证基线

用户原话：

> 我没看到拆分规则，你可以看看 ocs 怎么做的，更进一步，有办法直接用 ocs 现成的 sdk 吗？

这是补规则及研究复用的要求，不是 SDK 接入、版本、分摊算法或生产发布批准。

| 仓库 | 本机 origin/release 提交 | 本次核实 |
| --- | --- | --- |
| bean-deduction-rule | a17d905151f90d04afeedf6af66315946948e1cb | HEAD 与该 ref 相同；从该提交导出原文 |
| jingbean-core | 4ff6423c35edbe605342e1404f3b9dcf28e6757f | HEAD 与该 ref 相同；从该提交导出原文 |
| jd-sep | 8f5e15b7e2dab9bc4415dcdb99acedb6f9728940 | 使用此前已核实的完整 release 只读快照补读满赠查询段 |

本次未 fetch、checkout 或构建。上述是本地 ref，不是“最新远端”或“当前生产部署”的证明。

OCS 关联原文快照：
`/var/folders/mn/f8y46lgx0sg71fpj5whc9b2c0000gp/T/zero/tmp/zero-ocs-release-20261029-lqxzfndt`

其中 [manifest.json](file:///var/folders/mn/f8y46lgx0sg71fpj5whc9b2c0000gp/T/zero/tmp/zero-ocs-release-20261029-lqxzfndt/manifest.json) 记录 21 份原文的提交、路径和 SHA-256；21 份哈希已全部重新核对。**21 份准备完成不等于21份都已语义阅读**。实际已读范围见第7节。

## 3. 已取得的真实代码证据

下列路径以指定仓库为根；file:line 为代码锚点，仅在本过程附件出现。精确原文存于上节只读快照，不把工作树 HEAD 当作 release 原文。

### OCS-01：真实计算核心依赖

`bean-deduction-rule/bean-deduction-rule-client/pom.xml:119` 与 `jingbean-core/jingbean-core-domain/pom.xml:58` 声明：

```xml
<dependency>
    <groupId>com.jd.ofc</groupId>
    <artifactId>jd-ofc-ocs-commoncalculation-core</artifactId>
    <version>1.3.0</version>
</dependency>
```

1.3.0 只是本地指定 release 中使用的版本，不称最新推荐版本。bean-deduction-rule-client 自身版本为 1.1.2.5-SNAPSHOT，不与 OCS 核心版本混淆。

### OCS-02：实例装配与实际调用

`jingbean-core/jingbean-core-application/src/main/java/com/jd/jingbean/core/JingbeanCoreApplication.java:16` 扫描 OCS 包。

`jingbean-core/jingbean-core-domain/src/main/java/com/jd/jingbean/core/domain/deduction/rule/utils/SplitAmountRpcManger.java:37` 接收 `OcsCalculationService`，第44行真实调用：

```java
OcsCalculationResponse calculationResponse =
    ocsCalculationService.calculate(calculationRequest);
```

请求构造位于128–136行：id、unit、itemList、amountList、pin、extInfoMap。返回的 `responseAllocateItemMap` 按明细 uuid 转换结果；每个金额结果另保留其金额项 uuid 和类型。

这证明现成核心组件和调用路径存在；**未打开 OCS jar 实现，不据此认定完全离线或无需其他配置**。

### OCS-03：真实的子品展开，而非按组套主商品再算一次

`jingbean-core/jingbean-core-domain/src/main/java/com/jd/jingbean/core/domain/deduction/rule/BeanDeductionRuleBaseService.java:889` 构造分摊请求，914–924行：

```java
for (SkuInfoBo skuInfo : req.getSkuInfoList()) {
    if (DeductionProcessor.isSubSku(skuInfo.getProperties(), subSkuRuleExpressionList)
            && !CollectionUtils.isEmpty(skuInfo.getSubSkuInfoList())) {
        for (SkuInfoBo subSku : skuInfo.getSubSkuInfoList()) {
            itemList.add(buildSkuItem(subSku));
        }
    } else {
        itemList.add(buildSkuItem(skuInfo));
    }
}
```

因此，**命中子品规则且有子品列表时，调用方先平铺子品，然后交 OCS 分摊；否则按原商品形成计算项**。不能写“OCS 自动识别并拆所有虚拟组套”，也不能凭该处证明商城创建履约子订单。

941–956行的每项传 uuid、businessId、金额；数量设为常量1，金额来自 `skuRealityAmount`。`req/SkuInfoBo.java:33` 注释为“sku拆分后实际商品金额”，不是当前价或任意划线价。该包装路径不能直接证明支持多件数量透传。

同文件970–976行将待分摊京豆金额映射为优惠类型 `DEFALUT_NEGATIVE`。这不是任意现金支付／积分资产的通用类型契约。

### OCS-04：先拆到子品，再保留普通／营销豆组成

`BeanDeductionRuleBaseService.java:371` 的组合计算路径：

1. 先算抵扣规则和实际可用豆范围；用用户选择豆数或特定换单逻辑确定待拆数量（382–423）。
2. 获取用于计算的普通／营销豆组成，按该京豆业务的兑换比例转为金额口径（425–444）。
3. 总抵扣金额先拆到可用 SKU（446–455）。
4. 各 SKU 再拆普通／营销豆，并递减剩余资产金额（457–574）。
5. 结果按普通／营销两类分别求和，核对与原资产总额一致（585–604）。

这提供“资产组成不能丢”的参考；它是京豆抵扣计算，不是积分商城实际扣减及退款流水，不等于所有租户都能复用该金额转换。

### OCS-05：现有费项分摊能力

`bean-deduction-rule/bean-deduction-rule-client/src/main/java/com/jd/bean/deduction/rule/client/common/BeanSplitService.java:87` 提供 `splitToFees`。

179–232行把所有 SKU 费项平铺为计算项，用费项 uuid 标识，并将每项最大分摊额设为该费项原金额；待分摊普通豆金额交给 OCS，营销豆金额由费项总额减普通豆金额得到（146–161）。280–374行核对：费项之和等于 SKU 用豆总额，各 SKU 之和等于普通豆＋营销豆。

其 `OCS_UNIT=0`，代码注释为元；不是本次现金分精度的直接配置示范。函数无 SDK 时直接失败，不是自研平均分摊兜底。

### OCS-06：包装器不能不加核验地整包复用

`jingbean-core/.../req/BeanDeductionRuleSkuDetailReq.java:21–88` 定义 unit、roundingMode、sortItemByBizId、ratiosSumZeroAllocation、pin/hashcode、isCentUnit 等。

但 `jingbean-core/.../utils/SplitAmountRpcManger.java:128–136` 只映射 id/unit/itemList/amountList/pin/extInfoMap，未映射上述其他控制字段。889–909行上游确实设置 sortItemByBizId，也不能据此声称已传入 OCS。

两个仓包装器还存在：

- 响应金额使用 `abs()`，会去掉正负语义；不能盲用于现金、优惠和退款混合费项。
- 数量用 `intValue()` 转换；多件、非整数数量和金额是单价还是明细总额必须按契约核对。
- 金额类型从 OCS 枚举取值；不能自行发明任意租户积分类型并认为一定支持。
- unit 注释默认0为元，2为分；“定义了按分切量参数”与“调用已透传该参数”不是同一事实。
- 随机请求编号见实际包装代码。核心编号不能未经契约证明就当作原交易或退款去重标识。

上述为**包装代码行为**，不是 OCS 本体的算法结论。本稿建议优先直接复用适合本需求的 OCS 计算能力，不把京豆抵扣规则、DUCC、资产试算等整段搬进积分商城。

### OCS-07：老仓另有订单后分摊结果查询线索

指定 release 快照中：
`jd-sep/jd-sep-service/src/main/java/com/jd/sep/service/dw/fullgift/impl/CxFullGiftOrderServiceImpl.java:485–502`

真实调用 `queryOrderSplitAmountAndExpand(parentOrderId, header)`，成功后按 skuUuid 返回 `price - discount`。

这是**满赠路径的订单后查询**，不是本次兑换父子单已实现；当前所读结果也仅证明商品价减优惠，不证明本需求现金／积分／全部费项结果已具备。系统标识和访问凭据由既有配置取用，本次没有读取或输出凭据。

## 4. 三条复用路径的判断

| 路径 | 适合解决什么 | 本次判断 |
| --- | --- | --- |
| 承接商城／OCS 正式订单分摊结果 | 订单后金额真相、购买快照与售后核对 | 优先；本次字段、粒度及交付时机尚未闭合，不承诺查询即满足全部需求 |
| 直接引入 OCS 计算核心 | 下单前计算，或按正式契约生成购买分摊 | 存在真实依赖及调用证据，推荐作为验证方向；未做接入／运行测试 |
| 整体引入京豆抵扣包装 SDK | 主站／相关业务可用豆试算、抵扣规则及费项拆分 | 不作为所有积分商城租户的通用替代；存在业务前提、控制字段与正负／数量风险 |

建议先确定“正式结果是谁提供、何时冻结”，再选计算方式；**同一交易不能在退款时切另一版本重算剩余组套**。积分数量和资产组成仍由原扣积分契约确定，不能靠现金金额逆算。

## 5. 未闭合的验证项

- OCS 本体的金额类型、分摊基数、舍入、尾差、零基数、限额和确定性。
- 主子品规则匹配与本次商城组套的适配，数量是单件还是汇总金额，履约再次拆单后的数量级归属。
- 正式 SDK 推荐版本、获取方式、初始化、包扫描、配置与隐藏的远程／运行时依赖。
- 订单前试算与订单后正式结果的规则版本、单位和结果一致性；不一致的核对流程。
- 普通／营销豆等原扣资产的返回及退款去重契约；非京豆租户的最小单位和部分退分能力。
- 独退优惠、赠品、运费与成套售后政策。本用户明确允许独退，历史购物车案例不能替用户改成整套退。

必须的后续能力测试：同 SKU 多明细、多件分批退、跨履约子单、再次拆单、纯积分／混合支付、零基数、尾差、重复与并发退款、普通／营销资产守恒。**本次均未运行**。

## 6. 网络和独立执行状态

OCS 说明线索来自 release 请求类注释：
[OCS 说明页](https://joyspace.jd.com/pages/7nWf7cyrkbHA0HJ1B9kd)。

按 read-joyspace 0.4.8 的 `joyspace.read_page_content` 自动类型入口读取，真实返回：`NETWORK_ERROR / network error: fetch failed`。不是 AUTH_REQUIRED，也不是权限拒绝；没有更换入口绕过、没有扫描 Cookie／配置找凭据，官方正文未取得。

- 本次 OCS 独立检索代理：429，未返回取证报告。请求标识1793243565008f2914569a77a43569054958c66976a7d。
- 本次 sep-prd-writer 调用：429，未返回稿件。请求标识179324481293907e02c60b5964d4996befdfee3a79f55。
- V0.2 由主流程按用户“当前版本”及补规则要求修订；不算该 Writer 技能成功，不算独立 Reviewer，也不声明 L0／L1／L2通过。
- 当前无运行代理；本次不无限重试此前已用尽的十次恢复额度。

## 7. 本次实际读取清单

知识读取继承 [knowledge-reads.md](knowledge-reads.md) 及其前序清单，同版本同范围不重复倾倒。本次新增如下；完整路径以仓库或 sepknowledge 根为基准。

| 材料 | 实际读取范围 | 新鲜度／用途 |
| --- | --- | --- |
| code-context/bean-deduction-rule.md | 全文1–194 | 2026-06摘要，过期线索；不得称最新生产事实 |
| bean-deduction-rule-client/pom.xml | 全文1–128 | 指定 release 原文；核SDK版本 |
| jingbean-core-domain/pom.xml | 44–79 | 指定 release 原文；核OCS依赖 |
| jingbean-core/.../utils/SplitAmountRpcManger.java | 全文1–198 | 指定 release 原文；调用／映射／风险 |
| jingbean-core/.../req/BeanDeductionRuleSkuDetailReq.java | 全文1–89 | 请求定义，不等于OCS本体完整契约 |
| bean-deduction-rule-client/.../common/BeanSplitService.java | 全文1–380 | 费项分摊、边界和守恒 |
| jingbean-core/.../BeanDeductionRuleBaseService.java | 350–689、885–1006 | 资产拆分／子品展开；非全文审核 |
| jingbean-core/.../req/SkuInfoBo.java | 全文1–107 | 明细标识、子品和金额定义 |
| jingbean-core/.../JingbeanCoreApplication.java | 全文1–34 | OCS包扫描 |
| bean-deduction-rule-client/.../utils/SplitAmountRpcManger.java | 全文1–193 | 包装器对照 |
| jd-sep/.../CxFullGiftOrderServiceImpl.java | 460–524 | release满赠OCS查询，非兑换接入 |
| common/knowledge/business-language-guide.md | 全文1–61 | 业务语言 |
| common/knowledge/source-annotation-standard.md | 全文1–46 | 正文与过程证据分离 |
| common/knowledge/prd-standard.md | 全文1–213 | 不虚报审核层级 |
| domains/finance/knowledge/writer-step-checklist.md | 全文1–132 | 仅应用于当前修订自检，不算完整流水线成功 |
| common/knowledge/backend-logic-checklists.md | 全文1–135 | 计算、集成和伊藤检查限制 |
| sepknowledge/CLAUDE.md | 全文1–190复读 | 确认边界；AGENTS与该文件此前已核实一致，不修改 |
| read-joyspace技能及document-operations指南 | 全文 | 遵守真实入口及鉴权红线 |
| sep-prd-writer技能说明 | 全文1–184 | fork失败后查明执行要求，不冒充独立写作 |

Zero 知识检索此前已按帮助发现应用／SPM，再使用主站兜底检索；召回含购物车虚拟组套和无关 SDK，未当作 OCS 官方算法。SDK结论主要来自上述指定 release 原文，不是召回条数或文件保存数量。

## 8. 当前稿变更与收尾口径

V0.2 重点修改：

- §2：拆分对象、触发阶段、维度、组套主品是否实际交付、套／件口径、购买明细与履约映射及再次拆单。
- §3：正式结果／OCS计算优先级、费项及资产分开、精度与版本、快照与守恒；移除自研比例和余数补齐默认。
- §4：原快照独退、数量级归属优先、积分累计公式仅限其适用场景，不用于替代现金售后或 OCS 算法；优惠政策冲突明确可见。
- §7–8：标清未验证能力及证据边界，不把外部事实抛给 PM 猜测。

原 V0.1 不覆盖；未改代码、SDK依赖、知识源、CLAUDE／AGENTS、全局规则或模型配置；未提交、推送或发布知识。相关长期“订单拆分与数值分摊分开写”反馈已在前序通过记忆工具保存，不重复新增；本次临时版本和失败进度仅存流程文档。

本附件的源码证据和当前稿检查不能代替 SEP 的两仓完整 gap、清单 Reviewer、方案对抗、独立 Writer–Reviewer及 PM审阅。完整流程仍未完成。

## 9. 本次检查结果

2026-10-29主流程内容与结构检查：5份本次新建／修改Markdown中28个本地链接及其已引用章节锚点有效，10组表格列数一致，代码块闭合；V0.2的8个主要章节齐全，源码类名／方法／SDK坐标未进入业务正文。34及33积分、3件分次退款的两组公式用例均通过。21份OCS关联原文快照哈希一致；原V0.1存在且未编辑，CLAUDE与AGENTS仍字节一致，未产生任何final文件。

检查仅覆盖文本、表格结构、链接、数值示例和原文完整性；未运行OCS、未做SDK接入测试、未生成Word或进行Word视觉检查，也未取得独立审核层级。根规则为32593字节，超过neat-freak软尺寸建议，但本次零改动，不借当前稿补充去重写全局或项目规则。
