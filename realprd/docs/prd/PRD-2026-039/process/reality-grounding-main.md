# 卡中台现状核验（主流程，不冒充独立审核）

## 结论

本方不是BRD中的礼品卡系统。用户于2026-11-14明确“只写卡中台”。本期只定义现有查询链路中的科技业务信息承接，不启用普通超市卡充值，不承担发奖、售后或退款。

复用既有活动查询、档位与奖品列表；科技奖品级信息可能复用现有扩展信息。真实需注意的承接缺口在**档位级信息**：第一段查询转换没有保留上游档位扩展信息，第二段转换重新建立只含折扣的档位扩展信息。不能笼统说“扩展字段已经有了，全链路无需调整”。

## 精确证据

根目录：`knowledge/code-context/virtual-card-sdk/`，下列均为本轮实际读取的本地快照。

| 判断 | 文件与行号 | 实際内容 |
|---|---|---|
| 普通超市卡仅查询，不支持本方充值 | `virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/enums/RechargeActivityTypeEnum.java:19-20,290-291` | 两个普通充值路由均注明“只支持查询，不支持充值”，支持操作集合为空；不能用同文件送礼／转充／商详卡权益的写操作覆盖它 |
| 奖品具备通用类别与扩展信息 | `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/OrderGiftInfo.java:12-36` | type为既有具体赠金分类，prizeType为赠金／券／卡通用分类，extMap为奖品级扩展；不是同一枚举，也没有据此确定的科技编码 |
| 档位具备多奖品与扩展信息 | `virtual-card-sdk-export/src/main/java/com/jd/trade/card/export/integrate/result/vo/RechargePriceInfo.java:25-54,56-92` | 本金、汇总赠金、正常／失败奖品列表和档位扩展信息已存在；对象存在不等于链路已传全 |
| 第一段保留奖品扩展 | `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/service/impl/MyGiftCardServiceRpcImpl.java:271-289` | giftInfo2Dto保留type/amount/stepId/extMap/prizeType等 |
| 第一段未保留档位扩展 | 同文件`:330-357` | getRechargePriceInfoDTO枚举赋值各基础字段、奖品列表和上下限；没有复制档位extMap。BRD档位级科技信息若只放这里会遗漏 |
| 汇总赠金有既有类型清单 | 同文件`:344-352`；`virtual-card-sdk-domain/src/main/java/com/jd/trade/card/domain/constant/Constants.java:111-131` | 按HONGBAO_BONUS_TYPE_LIST汇总，清单为1、3、11、12、13、14、15、16；通用prizeType=1不能当科技类型编码，也不能保证新科技类型自动计入汇总 |
| 第二段保留奖品扩展 | `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/helper/CardRechargeInfoConvertHelper.java:150-170` | orderGiftInfoDto2Vo逐项保留奖品extMap和基础信息 |
| 第二段重建档位扩展 | 同文件`:94-130` | 转换档位后创建新HashMap，只按本赠金生成discountRate，再setExtMap；必须核实科技档位信息如何保留，不定义新的计算口径 |
| 当前档位排序 | 同文件`:138-147` | 本金升序，空本金在后；本期不新增科技优先排序或选优 |
| 查询链路经礼品卡查询能力 | `virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryGiftCardRechargeInfoStrategy.java:132-148,590-605` | 调既有查询RPC，再走转换与既有排序；BRD激励直连商超不是本方必经证据 |
| 下单通用奖品扩展能传，但不属于本期普通路由 | `CommonSubmitRechargeServiceImpl.java:843-885`；`GiftCardPurchaseServiceRpcImpl.java:356-370` | ruleExtMap向礼品卡传递；这里只证明其他写路由有通用能力，不据此给普通活动增设充值 |
| 预占通用入参不等于本期科技预占已确认 | `CommonSubmitRechargeServiceImpl.java:672-704` | 用户、活动、本金、优惠集合、场景等基础参数；科技活动是否需新增承载没有原文与本方普通写路由依据，已排除本期功能 |

## 来源与边界交叉验证

- `knowledge/core/global.md:184-203`将礼品卡、红包和激励作为外部系统。
- `knowledge/product-prd-framework/03_domain_packs/recharge/scope_boundary.md:13-17`排除外部活动配置、礼品卡／红包／激励内部履约、端侧展示和退款主链路。
- `knowledge/domain/cross-module-rules.md:94-98`明确聚宝盆直连底层资产处理退款。
- LR-001返回错误，不把查询故障静默变空或0；LR-002保留上游数据；LR-003活动有效判断由激励执行。原有通用处理是否与科技新类型兼容要联调，不在本期凭BRD零提及的概念新增资格规则。

## 未确认事实

1. 本期默认活动是否经当前卡中台查询，具体接入端是什么。
2. 四项科技业务信息在上游实际响应的档位／奖品层级与名称；补承接转换还是可复用奖品扩展。
3. 科技新类型是否进入原汇总赠金与折扣口径；当前不能把“余额=本金+赠金”跨场景套到条件性活动赠金。
4. 激励非必赠科技未命中时的最终返回语义。

独立现状核验和独立职责过滤尝试遇连接中断／499，未取得成功报告。本文是主流程取证、自检，不标为独立审核通过。所有代码只读，未同步Core或写入知识库。
