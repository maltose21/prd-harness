# 独立现状闸的源码自报清单

来源：gap-review-final.md:67–116。这里是历史独立回报的自报，不是本次评价重新查源码或证明生产版本。

## realprd知识快照

根：/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/code-context/virtual-card-sdk/

| 文件（相对上述根） | 自报读取范围 | 归档事实 / 采用边界 |
|---|---|---|
| virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/enums/QueryItemTypeEnum.java | 全文 | 102是本金最近过期信息，不证明48小时赠金全量 |
| virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/SubPropertyDetailVO.java | 1–90 | 有资产余额/有效期，不证明实际到账或未用 |
| virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/RecommendRechargeInfoResult.java | 全文 | 有结果承载，不证明本期全部映射 |
| virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargeInfoVo.java | 1–230、定点Grep | 本赠档位已有基础，限时可享未证明 |
| virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargePriceInfo.java | 1–150、定点Grep | 档位金额可作基础，不证明唯一选档 |
| virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/recharge/ShoppingCardRechargeInfoSimpleStrategy.java | 58–167、286–310、Grep | 无活动/无赠金可能早返回，本期提醒可达待核 |
| virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/UserResourceRpcImpl.java | 193–226、Grep | 资源调用现状，不证明本期流水完整 |
| virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java | 400–433、Grep | 充赠组装基础，不独证资格 |
| virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeRiskHelper.java | 84–131、173–196、Grep | 资格/风控处理，不把赠金返回当可享证明 |

## prdswitch本地树

根：/Users/cuizhaoming1/Documents/trae_projects/prdswitch/virtual-card-sdk/

| 文件（相对上述根） | 自报读取范围 | 归档事实 / 采用边界 |
|---|---|---|
| virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryGiftCardBaseInfoByIdStrategy.java | 497–580、725–925、1315–1435、Grep；含继承任务 | 本赠/流水基础；部分成功不证明整体完整；实际收入与部分使用待核 |
| virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargePriceInfo.java | 本赠金额/次数/链接Grep | 普通充赠档基础，不证明本期选择 |
| virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/RechargeHelper.java | 409–442、Grep | 另一源码快照，不能混用行号 |
| virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryGiftCardRechargeInfoStrategy.java | 930–988、Grep | 现状充赠组装基础 |
| virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/enums/QueryItemTypeEnum.java | 继承指定源码任务，全文 | 枚举全集核对，不把本金过期当赠金 |
| virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/SubPropertyDetailVO.java | 继承指定源码任务，1–90 | 资产字段存在不证明本期接通 |

这些既有查询基础被原稿和V7作为“已有基础”，没有升格为本期已实现。未知项仍需真实供给样例及生产部署核对。
