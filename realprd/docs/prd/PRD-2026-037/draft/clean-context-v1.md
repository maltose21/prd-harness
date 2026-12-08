# 独立Clean-context对抗复核 — Phase2b.5

本报告为独立复核任务直接回传的结论及真实读取清单，由主流程归档。仅这一轮；未读取Writer/Reviewer报告、manifest或推理。保持当前模型。

**本轮未发现有真实证据成立的新增漏洞：致命0、中等0、小0。**没有发现必须退回Writer修正的新增理由；现有代拍和外部待核可以保留到PM审阅，但不能据此宣称联调或上线就绪。“未发现”仅覆盖下列真实读取范围，不证明方案全部正确或九策略现状已实现。

## 一、分级结果

| 等级 | 新增问题 | 判定 |
|---|---:|---|
| 致命 | 0 | 未证实职责越界、三功能类型错误、资产口径偷换、必要未知冒充成功或未暴露的事实冲突。 |
| 中等 | 0 | 已明确待核的供给、版本、入口和口径均有事项和影响范围，没有重新包装为缺资料问题。 |
| 小 | 0 | 未发现需另报且有具体证据成立的非阻塞问题。 |

## 二、关键核验及证据

D为专用draft输入，S为原文；E1–E13对应后面的实际源码读取清单。

| 核验点 | 独立证据与判断 |
|---|---|
| 职责与类型 | D§3.1/3.2按优先级选权益为决策类，§3.3聚合金额文案按钮入口状态为展示聚合类；S明确卡中台下发。D§1排除充值履约、扣减、退款、抽奖发奖和外部内部设计，没有把按钮动作拆成交易功能。 |
| 本金＋全部赠金 | E1 1143–1150分别取本赠相加，可退金额另取；E2 190–215按红包余额累计。D C2完整有效本赠、含充值和营销赠金，不以面额/可退金额替本金，C4禁止不完整当0。基础聚合可复用不等于本期供给已证明，Q1合理。 |
| 48H赠金窗口 | E2 595–610区分赠金到期、当前余额、原金额、更新时间。D B0完整48H窗口剩余赠金，不以单笔临期标记代汇总；边界合计D1/D2未确认，完整性Q1，未把用例当能力证明。 |
| 102含义 | E3 13明确102是本金最近过期时间和金额；E1 1461–1477资金类型本金。D Q1明确不代赠金窗口，同名陷阱已避开。 |
| 72H收入/未用 | E4 1760–1785本金流水保留记录时间、金额、订单和业务状态；E2 69–74充值类红包分组还含回收/过期/失效操作，不能整组当收入。D B2各自实际收入一次计入、排部分使用，关联和整笔未用证明Q1待核。 |
| 激活/余额不独证未用 | E2 601、603–604、610分别映射创建到激活、余额/原金额、包含使用时间的更新时间；E8 24–72分开有效期、激活、金额、余额。D B2均不以此单证未用，未把E10汇总未使用赠金当逐笔72H证明。 |
| 无普通活动专属可达 | E7 75限定分组场景，135–146、378–394有无活动早退/仅保有活动卡处理。不证明本订单专属可达，也不反证当前版本一定不可达。D C1/例外/Q6/V11区分应可达与版本待核，降级合理。 |
| 标签/持仓/3% | E6 201–224仅证通用标签查询与失败基础，不證本期高价值/历史峰值/3%供给。D S为高价值或历史峰值≥1000且真实3%，不以当前持仓/验资/标签独证，Q3留供给/缺值，不造能力有无。 |
| 必要未知不冒充成功 | E1 519–523有来源降级合为整体成功；719–768、814–826说明流水不能仅凭整体成功判断完整。D C3/C4必要判断明确后继续，未知错误；§3.3/V14不以整体成功代明细，冲突已暴露。 |
| 零赠/资格未知 | E5 107–122异常或语义不明可不抹赠金，182–189明确不通过清赠金打标。活动有效/金额正/资格通过不同。D Z3/V15区分无资格、零赠、未知，零赠语义留Q5，不凭合法零值造洞或加门槛。 |
| 唯一供给/入口 | D C5多源唯一、本场景并列/全空/未裁定不同；T/S/Z2/Z3/§3.3同权益金额资格说明动作入口。E1 1151仅证用卡链接，E7 148–150仅证该分组充值链接，不独证抽奖/专属入口。D统一链接不独证全部动作，Q2–Q7降级合理。 |

## 三、降级和定性边界

- D1–D6的时间边界、汇总、整笔未用、普通按钮、最低档及金额格式均未确认，相关验收需先确认，没有升格用户定稿。
- Q1–Q8有团队、影响和证据；强依赖不等于对方必改代码。可形成待审草稿，不代表联调/上线就绪。
- 部分失败包装成功、资格未知保留赠金、普通活动门槛影响专属可达已被正文/待核承接，不属未暴露冲突。
- 资产聚合、流水、普通活动及链接存在基础复用；未判九策略全部直接复用，未把供给未验证判底层不存在。本轮未作底层真新增判定，未为证不存在扩查全集。
- 无追加追问或外部交易、页面、活动实现要求。

## 四、真实读取清单

除注明范围者为全文。目录枚举和文件名定位不算内容读取。

### 输入、合同与知识

- /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-review-input-v1.1.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md
- /Users/cuizhaoming1/.claude/skills/card-reality-gap-checker/SKILL.md
- card-draft-pipeline Phase2b.5合同由Skill加载；neat-freak由Skill加载，仅白名单只读核对，没有同步写入。
- /Users/cuizhaoming1/Documents/trae_projects/realprd/CLAUDE.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/AGENTS.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/_index/cards.json — Read前100行，另解析完整索引定位锚点。
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/reality-grounding.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/global.md — 1–100、179–219。
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md — 43–238、367–456。
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/my-cards.md — 111–185、363–384。
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md — 20–68、175–246、277–288。
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/PM_AGENT.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/shop-display/scope_boundary.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/scope_boundary.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-facts/shop-display.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/learned-rules.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/cross-module-rules.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/business-rules.md
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/CLAUDE.md

### 实际Read源码

- E1 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryGiftCardBaseInfoByIdStrategy.java — 283–486、497–594、719–864、1133–1186、1430–1480、1490–1508；定向检索。
- E2 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MyHongBaoBalanceServiceRpcImpl.java — 65–268、389–521、595–636；定向检索。
- E3 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/enums/QueryItemTypeEnum.java — 全文、检索102。
- E4 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MyGiftCardServiceRpcImpl.java — 915–984、1708–1790；定向检索。
- E5 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeRiskHelper.java — 全文。
- E6 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/UserResourceRpcImpl.java — 201至末尾。
- E7 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/GroupRecommendRechargeInfoStrategy.java — 1–240、336–398；定向检索。
- E8 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/hongbao/SubPropertyDetailDTO.java — 1–160。
- E9 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/hongbao/HongBaoRecordDTO.java — 1–135。
- E10 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/giftcard/CardInfoDTO.java — 1–135；定向检索。
- E11 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/hongbao/HongBaoInfoDTO.java — 全文。
- E12 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/giftcard/ExpireSoonCardInfoDTO.java — 全文。
- E13 /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/giftcard/TransactionRecordDTO.java — 全文。

### 全库关键词检索另外返回的文件

以下仅读检索片段，未全文Read、未用于本轮漏洞或能力结论。关键词包括订单列表/引导/挽单、限时充、存钱罐、历史最高持仓、小金库及英文变体。

- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-manager/src/main/java/com/jd/trade/card/manager/convert/ConvertUtil.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-manager/src/main/java/com/jd/trade/card/manager/CardRechargeOrderRepo.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-dao/src/main/java/com/jd/trade/card/dao/mapper/CardRechargeOrderDao.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/ExpKeyConstants.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/CardRechargeOrderService.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-server/src/test/java/com/jd/trade/card/integrate/service/strategy/shopcard/SubmitGiftCardRechargeStrategyIT.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-server/src/test/java/com/jd/trade/card/integrate/service/CalFinalPriceApiTest.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/param/OrderClaimFundQueryParam.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/HongBaoTradeServiceRpcImpl.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/CommonRechargeInfoServiceImpl.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/hongbao/HongBaoSelectResultDTO.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/job/AsyncRechargeDaemonJob.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/job/SubmitRechargeJob.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/job/AbnormalDataMonitorJob.java
- /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/CardSuitBalanceVo.java

## 五、执行边界

先sleep90，各工具批次sleep80。未写入文件、Git、发布、回填判断卡/KB、修改正文/原文/配置/其他PRD，未执行生产查询、入口点击验证或测试用例。独立报告直接回传，由主流程归档；不改主流程状态。
