# PRD-2026-029｜本轮现状证据

取证日期2026-11-03；只作内部证据，不进交付PRD正文。

## 基线与读取边界

- 当前本地origin/release：jd-sep `4841d4baa1f0f922e9c6794b989af4e13a5d395f`（2026-10-28）；fin-point-mall `d0e737787f8c1833053946e21ae08db188eb62f2`（2026-10-14）。本轮未fetch，不代表远端最新或线上部署。
- jd-sep已不同于10月27日取证基线，以下重新读当前release。codegraph双仓定向查询成功，但索引仍有旧行号（新仓112—151 vs release136—175），只用来导航。
- 知识状态表11月3日汇总与下方旧文件清单存在不一致；系统全景/架构仍标TTL到期，所有关键字段与行为以下列release证据兜底。未修改全库状态表。
- 归档会议、附件正文复读；没有重新访问远程文档。三张图片此前读取，本轮依据其已核内容；两个内嵌绘图及评论、修订历史仍未完整核验。

## GE-2-01｜配置源完整清单

当前jd-sep：
- `jd-sep-domain/src/main/java/com/jd/sep/domain/dto/activityWare/ExchangeRestrictionDTO.java:1-32`：完整读取；exchangeRestrictionType、crowdPackageIds、crowdPolicyType、nonExchangeTitle、nonExchangeDesc。
- `jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeRestrictionTypeEnum.java`：完整读取；CROWD_PACKAGE人群包限制、BLACK_WHITE_LIST预留。没有新增角标配置字段。
- `jd-sep-domain/src/main/java/com/jd/sep/domain/enums/ExchangeCrowdPolicyTypeEnum.java`：完整读取；ENABLE仅人群包可兑换，DISABLE人群包用户不可兑换。
- `jd-sep-shop-api/src/main/java/com/jd/sep/api/shop/dto/ActivityWareDto.java:275-310`：独立exchangeRestriction与extInfo，不能用包为空替代开关。
- `jd-sep-domain/src/main/java/com/jd/sep/domain/util/ActivityWareExtInfoCheckUtil.java`：完整读取；五项配置非空、枚举合法，多包英文逗号分隔，保存限制10包、标题20、描述40。本期不改保存限制，六包可用于“不按前台5包裁剪”测试。
- `ActivityTypeEnum.java`完整读取：自营积分加价购与自营营销是不同取值，不泛称为全部促销活动；本期不放开已有配置能力。

## GE-2-02｜原兑换检查与伊藤自查

- 新仓 `fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/exchange/checkhandler/submit/impl/UserCheckHandler.java:130-176`重新读取：关闭跳过、开启且配置不存在返回检查异常、两方向分别判定、文案取既有标题描述。这仅证明兑换检查，不证明商品查询异常策略。
- 老仓既有兑换检查证据见gap-evidence-v1；本轮未重新读取老兑换检查全部方法，不虚标当轮复核。它不作为新查询异常策略依据。
- 当前jd-sep `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/shop/ActivityWareUpdateHandler.java:510-550`：527—531存在GIFT父库存特殊限制，544—546继续统一人群配置检查。
- 本期不写库存/配置，不新增外部库存调用；特殊分支已定位，但没有全量核外部库存或动态配置，不能写“已确认不影响伊藤”。

## GE-2-03｜消费查询不等于商家配置

- 当前jd-sep `jd-sep-api/src/main/java/com/jd/sep/api/result/po/ActivityWare.java`完整读取（含全部字段及方法）：未声明上述完整人群限制字段；通用wareExtMap不能凭名称认定已映射本配置。
- `jd-sep-api/src/main/java/com/jd/sep/api/result/QueryExchangeLimitResult.java`完整读取：可兑判断来自次数；未含完整人群包、方向和不可兑标题描述，不能将限购结果当人群资格。
- 对当前release的jd-sep-web-soa、jd-sep-api、jd-sep-service定向检索crowdPackageIds/nonExchangeTitle，未得到该具体配置的查询映射命中。未命中仅是检索边界，不代表所有动态或通用映射均不存在。
- `jd-sep-service/src/main/java/com/jd/sep/service/activity/impl/ActivityWareServiceImpl.java:290-340`：缓存按业务类型、活动、商品类型、商品业务ID定位，缺缓存回源；不代表商超实际列表入口，也不能承诺配置立即返回。
- 产品判断：字段级下发契约，可复用配置源，不造新的实体/交易能力；实际查询入口、异常粒度和返回时效仍须双方联调。

## 本轮检索与验证结论

- L0“人群”：命中P-1062和user-permission；“兑换限制”：主要命中限购条目。user-permission节点893—915包含后台权限/用户中心/圈选多个子域，不当作本需求已贯通证据。
- 来源优先级：用户已确认范围＞会议具体发言/配置原图＞当前release＞过期导航；附件角标和5包策略不扩为本方新增。
- 原始完整release读取输出由工具保存于当前会话tool-results/b3u1t95ui.txt，完整内容未裁写进产品正文。
- 独立对抗未完成；本文件是主流程取证，不冒充独立审核报告。
