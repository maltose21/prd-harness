# 独立现状核查读取清单

原始核查主体：card-reality-gap-checker 独立子任务。以下按其回传清单归档；范围是实际读取或命中检索，不代表全量源码已穷尽。

项目根目录：`/Users/cuizhaoming1/Documents/trae_projects/realprd/`。本页相对路径均以该根目录解析。
源码根目录：`knowledge/code-context/virtual-card-sdk/`。下方源码路径以该源码根目录解析。
源码快照：`43de5317c68e0d4456d48dfd641e0f98d3323719`。

## 技能、输入、索引和知识

- `/Users/cuizhaoming1/.claude/skills/card-reality-gap-checker/SKILL.md:1–113`：完整。
- `/Users/cuizhaoming1/.claude/skills/card-knowledge-loader/SKILL.md:1–198`：完整。
- `/Users/cuizhaoming1/.claude/skills/neat-freak/SKILL.md:1–202`：完整；子任务仅只读核对，未做同步写入。
- `CLAUDE.md:1–134`
- `docs/prd/PRD-2026-036/brd.md:1–19`：唯一需求输入，未读其他 PRD。
- `knowledge/_index/cards.json:1–291`：L0，命中 MEA-JDG-002 与月卡 Core 节。
- `knowledge/judgment-cards/README.md:1–59`
- `knowledge/judgment-cards/monthly-card-multi-unit.md:1–56`：判断卡不覆盖本次迁移/四项信息，继续下钻。
- `knowledge/core/global.md:1–317`
- `knowledge/core/meal-card.md:9–95,186–440`
- `knowledge/core/recommendation.md:6–19,175–186,224–246`
- `knowledge/core/settlement.md:9–87,266–283`
- `knowledge/core/_aggregate/call-chains.md:10–84`
- `knowledge/core/_aggregate/config-and-rules.md:11–67`
- `knowledge/product-prd-framework/PM_AGENT.md:1–26`
- `knowledge/domain/learned-rules.md:1–152`
- `knowledge/domain/glossary.md:1–68`
- `knowledge/domain/cross-module-rules.md:1–99`
- `knowledge/domain/card-platform-constitution.md:1–35`
- `knowledge/modules/global.md:5–70`
- `knowledge/process/reality-grounding.md:1–135`
- `knowledge/code-context/index.md:1–109`

## Product 域包，均完整读取

以下均在 `knowledge/product-prd-framework/03_domain_packs/` 下：

| 域 | 文件与范围 |
|---|---|
| meal-card | README.md:1–21；scope_boundary.md:1–25；common_mistakes.md:1–8；writing_rules.md:1–9；review_checklist.md:1–10；system_fact_links.md:1 |
| recommendation | README.md:1–21；scope_boundary.md:1–25；common_mistakes.md:1–9；writing_rules.md:1–10；review_checklist.md:1–12；system_fact_links.md:1 |
| settlement | README.md:1–21；scope_boundary.md:1–25；common_mistakes.md:1–8；writing_rules.md:1–9；review_checklist.md:1–10；system_fact_links.md:1 |

注：该清单保留子任务回传的路径拼写。不同副本或路径别名不据此视为现网事实。

## 源码与事实文件

- `CLAUDE.md:1–160`
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryMonthlyCardRechargeInfoStrategy.java:1–201`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MealCardServiceRpcImpl.java:1–114`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java:109–188`
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java:286–342,1060–1095,1335–1362`：另有符号检索。
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/CommonRechargeInfoServiceImpl.java:438–533,1638–1687`：另检索账户、查询与组装符号。
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/AssetEntityServiceRpcImpl.java:1–81`
- `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/MonthlyCardAccount.java:1–62`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesReqDTO.java:1–26`
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/api/RecommendRechargeInfoService.java:1–116`
- `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/enums/ExportRecommendRechargeBizSceneEnum.java:19–51`
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoQueryAndRecommendStrategy.java:89–165`
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyShoppingCardRechargeInfoStrategy.java:118–211`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesDTO.java:1–33`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesRespDTO.java:1–19`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/IMealCardSoaService.java:1–34`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardCouponDTO.java:1–40`
- `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargePriceInfo.java:1–101`
- `virtual-card-sdk-server/src/main/resources/spring/spring-config-jsf.xml:755–782`
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/MonthlyCardHelper.java:13–43`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/AssetEntityConvert.java:1–87`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/assetEntity/MasterAccountResDTO.java:1–16`
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/assetEntity/AssetEntityResDTO.java:1–22`
- `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/RecommendRechargeInfoResult.java:16–54`：另检索扩展信息及月卡结果。
- `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/user/BPinUserInfoDTO.java:1–51`：排除别域同名用户状态字段。
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoCheckStrategy.java:73,169,594`：仅检索。
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/MonthlyCardRechargeInfoStrictSelectStrategy.java:114,142–143`：仅检索。
- `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/VirtualCardQueryServiceImpl.java:42,63–71`：仅检索入口。
- `virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/ExpKeyConstants.java:225,281,286`：仅检索信息名称。
- `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargeInfoVo.java:47,122,172–177`：仅检索。
- `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/SubPropertyDetailVO.java:91,206–210`：仅检索同名金额，不作累计省钱依据。
- `virtual-card-sdk-server/src/main/resources/spring/spring-config-adapterService.xml:130–131`：仅检索注册。
- `virtual-card-sdk-rpc/pom.xml`：关键词检索无命中，不作结论证据。

## 结论与证据对应

- 查询与入参复用：月卡查询策略、公共查询编排、推荐入口、场景枚举。
- 来源替换：BRD、饭卡服务封装、旧服务声明；能否只改配置仍待研发。
- 用户状态：旧身份与标签相关但未证同义。
- 过期天数：旧有效期天数与到期时间相关但未证同义。
- 累计省钱：旧预计省不是累计省；账户金额模型存在不代表转换链路已供数。
- 覆盖比例：已查模型与映射未见明确项；旧扩展信息的实际内容仍未验证，不作全代码不存在的断言。
- 异常差异：旧封装失败可能映射成功空数据，旧查询策略将失败和无数据共同转空；与 LR-001 不一致。主会话另已直接读取这两个片段复核。
- 产品约束：PM_AGENT、LR-001/002、业务宪法和域边界；不扩展费用查询、账户查询、已购卡、试算和发放。

## 能力与新鲜度限制

Skill 工具未成功调用，技能完整加载后实际执行只读核查。未访问现网响应、新系统实现或外部 SDK 全量内容；不声称全代码穷尽或新服务能力已验证。
