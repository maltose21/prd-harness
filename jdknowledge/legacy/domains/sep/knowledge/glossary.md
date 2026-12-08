# 京豆sep域术语表

> 基于 jd-sep / jposMiddleware / dispatchsvc 三应用代码分析提取，收录本域代码级黑话（枚举值、魔法字段、路由开关、JSF 别名、硬编码常量），供 PRD 内部验证与消歧使用。
> sep 域是京豆的**下游消费方**（消费京豆、承接商业化/全渠道场景），不持有京豆 SoT。所有条目均回源码核实，字段名/枚举值/含义保留原样（这正是黑话表的价值）。PRD 正文仍须遵循"全文业务语言"，不出现这些代码字段名。

| 业务术语（含代码字段名） | 业务定义 | 易混淆点/来源 |
|--------------------------|---------|----------------|
| `sep.new.white.bisiGroupList` | LafValue 灰度开关：配置走**新版积分接口**的业务组（businessGroup）编码，逗号分隔的白名单串。命中的业务组走新版 Supplier，否则走旧版 | 是"业务组白名单"，不是用户白名单；whiteBusinessGroupListStr 承载 [代码验证 SupplierHolder] |
| `JingBeanJsfFacade`（三别名池） | 同一个京豆 JSF 接口，按 JSF alias 拆成**三条独立通道**指向不同京豆池：`xstore-history-data`=七鲜积分/京豆商业版（jpos.jsf.group），`points-qinglv-lf`=青绿计划（jpos.jsf.group.jdGreen），`ztcs`=京豆-豆基础池（jpos.jsf.group.dou，同时是 jingBeanPool 豆池信息别名） | **种子标注有误已纠正**：ztcs 是"京豆-豆(dou)"池非七鲜；xstore-history-data 是"七鲜/京豆商业版"非发豆 [代码验证 spring-config-jsf-consumer.xml + application.properties] |
| `ztcs` | JSF alias，绑定 `jpos.jsf.group.dou`（京豆-豆基础池）与 `jpos.jsf.alias.jingBeanPool`（豆池信息查询，带 token=123456） | 不是七鲜；一个 alias 复用于豆操作+豆池查询两个 consumer [代码验证 application.properties] |
| `points-qinglv-lf` | JSF alias，绑定 `jpos.jsf.group.jdGreen`=青绿计划京豆通道 | 青绿计划=JD_GREENPLAN supplier（见下）[代码验证 application.properties] |
| `xstore-history-data` | JSF alias，绑定 `jpos.jsf.group`=七鲜积分（京豆商业版）主通道 | 名字带 history 但承接的是七鲜/商业版实时京豆操作，非历史数据 [代码验证 application.properties] |
| `SupplierEnum`（businessGroup 业务组码表） | 积分供应商/业务组枚举，code 即 businessGroup：PET=1(宠物)、CARD_BAG=2(品牌卡包)、WAN_JIA_HAOHUO=3、LOGISTIC_PROVIDER=4、CRM_SHOP=5(店铺会员)、WAN_JIA_LEDAO=6、JD_HEALTH=7(京东大药房)、ALL_CHANNEL_SEVEN_FRESH=8(全渠道七鲜)、JD_GREENPLAN=2024(青绿计划)、ALL_CHANNEL_HUA_GUAN=2076(全渠道华冠) | businessGroup 与 pointsType 是两套码表，勿混；JD_HEALTH code=7 与 pointsType=7(京采豆) 数值撞车但语义无关 [代码验证 SupplierEnum] |
| `CRM_SHOP`(=5) / `chinaMobileSupplier` | CRM_SHOP=店铺会员业务组。命中该组且 businessType 落在 `jdErpOrder.chinaMobileBusinessType` 配置内时，路由到 `chinaMobileSupplier` 特殊实现（中国移动店铺与其他店铺积分操作不同） | 中移动是"店铺会员下的特殊 businessType 分支"，不是独立业务组 [代码验证 SupplierHolder.getSupplier / SepConfig.chinaMobileBusinessType] |
| `qianYuSupplier`（千羽/华冠） | 全渠道华冠供应商（SupplierEnum.ALL_CHANNEL_HUA_GUAN=2076，appid=jd-sep-web-huaguan）。华冠用千羽积分中台，查积分有约 2 小时时延，兑换时可能积分不足需强制刷新 | 千羽=华冠所用的外部积分中台；"华冠积分"在 PointsTypeEn 是 CARBON_HUA_GUAN=10004 [代码验证 SupplierEnum / SepApiResponseEnum 注释] |
| `HUA_GUAN_CARD_NO`(="card_no") | JpeasEntityExtMapKeyEnum 枚举：华冠场景下从 extMap 的 `card_no` 取会员卡号，作为京豆操作的 pin 使用（京东 pin 与华冠会员卡号映射） | key 字面量是 `card_no`，枚举名是 HUA_GUAN_CARD_NO [代码验证 JpeasEntityExtMapKeyEnum / GeneralJingBeanJsfRpcServiceImpl] |
| `platformBuSwitch` / `BmallAcrossBuEnum.PLATFORM`(buId=456) | B 商城"平台场"开关与枚举。buId=456 标识平台场；平台场且非全品(ALL)账户组时"不允许创建规则豆"。开关默认 false，代码注释明确"需要去掉平台场的概念"，isPlatformBu(buId,false) 恒返回 false | **种子"跨场发豆"表述不准**：实为"平台场"且正在下线；不是发豆动作而是建规则豆的校验维度 [代码验证 BmallAcrossBuEnum / DuccJposBizConfig / UseRuleDetailServiceRpcImpl] |
| `priorNormalConsume` / `priorNormalEnforceConsume` | 京豆扣减策略："**优先普通豆、后营销豆、忽略年底过期**"。分普通扣减与强制扣减两个 facade 方法 | 与默认扣减顺序的区别在于豆种优先级+忽略普通豆次年底过期 [代码验证 GeneralJingBeanJsfRpcService / JingBeanCommonRpcService.priorNormalConsumeBeans] |
| `tenantId`（默认 1024 / `DEFAULT_TENANT_ID`） | 租户 ID。发豆入参优先取豆池配置 businessType 作租户，缺省回落 1024。dispatchsvc 迁移映射也硬编码 tenant_id=1024 | jd-sep 与 dispatchsvc 各有一份 DEFAULT_TENANT_ID=1024 常量 [代码验证 ScorePointsParamBuilder / dispatchsvc DBTableMapperConfig] |
| `orgId`（默认 "6" / `DEFAULT_ORG_ID`） | 组织 ID，字符串。订单上有则透传订单值，否则传 "6" | 是 String "6" 非数字；发豆入参与豆池参数各持一份默认值 [代码验证 JingBeanIncomeParam / ScorePointsParamBuilder] |
| `accountGroup`（AccountGroupEn 账户组） | 京豆账户维度枚举（决定豆按什么维度分账户）：BRAND=0(品牌)、CATEGORY=1(分类)、ALL=2(全品)、BRAND_CATEGORY=3(分类+品牌)、COMPANY=4(公司专属)。sep 发豆入参默认 accountGroup=2(全品) | **种子漏标 code 且顺序错**：正确是 0/1/2/3/4 如左；ALL=2 是默认值 [代码验证 AccountGroupEn（jingbean-core）/ JingBeanIncomeParam] |
| `riskLevel`=6（全部用户不调风控） | 京豆风控等级 0~6。`riskLevel==6` 时代码直接 return true **不调用风控接口**（等价"全部用户放行"）；其余等级比对用户实际风控级别，超限拦截 | 6 是"最宽松/跳过风控"哨兵值，非"最严" [代码验证 RiskServiceImpl.checkJposRisk 注释"全部用户6不调风控接口"] |
| `JD_CFB`（PointsTypeEn=10009） | 京东宠粉币积分类型。CFB 场景 account_no 组成为 `pointsType_tenantId_buId_shopId`（带 shopId 拼接，店铺维度账户） | **同名陷阱**：PointsTypeEn 里 CHONGFENBI=1 与 JD_CFB=10009 中文名都叫"宠粉币"，靠 code 区分 [代码验证 PointsTypeEn / CfbAccountNoExt / PointsJsfFacadeImpl] |
| `points_type`=7（京采豆 / JINGCAIDOU） | 京采豆（B2B 返利豆），PointsTypeEn.JINGCAIDOU=7。**dispatchsvc 最核心魔法字段**：迁移映射把 points_type 硬编码为 7，源表为 `b2b_rebate_cat_brand_aggregate`（B2B 返利品类品牌聚合表），账户账号前缀 `7_{tenantId}` | dispatchsvc 全程只处理 points_type=7；与 SupplierEnum.JD_HEALTH=7 数值同但无关 [代码验证 PointsTypeEn / DBTableMapperConfig / ConvertorConfig] |
| `trans_type`（TransTypeEnum 流水类型码表，13 码） | 京采豆流水类型：1001 普通发豆 / 1002 扣豆逆向发豆 / 1003 扣豆回滚发豆 / 2001 普通扣豆 / 2002 强扣 / 2003 过期扣豆 / 2004 发豆回滚扣豆 / 2005 冻结扣豆 / 2006 冻结回滚 / 2007 冻结确认使用 / 2008 冻结使用后取消 / 2009 冻结售后使用 / 2010 发豆子流水 | **种子"共12码"有误，实为 13 码**（含 2005~2009 冻结全链路）；1xxx=进豆、2xxx=出豆/冻结 [代码验证 TransTypeEnum] |
| `operate_type`（BeanOperateTypeEnum 京采豆操作码） | 京采豆源操作码 0~7：0 收入 / 1 预占(FROZEN) / 2 拆单(SPLIT) / 3 返还预占 / 4 返还父单预占 / 5 使用 / 6 返还使用 / 7 售后。迁移仅关注 MIG_TYPE={0,1,3,5,6} | 4 是"返还父单预占"（父子单场景），非普通返还 [代码验证 BeanOperateTypeEnum] |
| `return_state`（ReturnStateEnum 售后归还状态） | 售后服务单归还状态 0~6：0 初始化 / 1 计算完成 / 2 已冻结 / 3 待扣款 / 4 已释放 / 5 已扣除(DEDUCTED_BEAN) / 6 已扣款。迁移关注 MIG_STATE={2 已冻结, 5 已扣除} | 状态 5 的枚举名就是 DEDUCTED_BEAN（见下条，易与 recordSource 混）[代码验证 ReturnStateEnum] |
| `recordSource`="DEDUCTED_BEAN" | binlog/迁移打标字段：当售后信息命中 return_state=5(已扣除) 时，给冻结记录的 recordSource 置字符串 "DEDUCTED_BEAN"，标识该冻结来源于"已扣除豆"的售后 | `DEDUCTED_BEAN` 一词双用：既是 ReturnStateEnum code=5，又被当作 recordSource 的字符串字面量 [代码验证 BinLogAsfInfoInterceptor / DBTableMapperConfig] |
| `account_group`（dispatchsvc 0/1 映射） | dispatchsvc 迁移专用二值映射：源 `bean_type`=8 → account_group=0，否则 → 1（京采豆账户表 b2b_rebate_cat_brand_aggregate 的字段） | **与 AccountGroupEn(0~4) 不是一回事**：这是 dispatchsvc 迁移层自定义的 0/1 派生值 [代码验证 DBTableMapperConfig.buildUserAccounts] |
| `DEFAULT_SITE`=301 / `JCD_SITE`=301 | dispatchsvc 京采豆迁移默认站点常量 301（青绿迁移收/扣豆也默认 site=301） | jd-sep 侧 site 从豆池配置取，非固定；301 是 dispatchsvc/bmall 迁移硬编码 [代码验证 DBTableMapperConfig.DEFAULT_SITE / BmallConstants.JCD_SITE] |
| `AccountType`=1（硬编码常量） | dispatchsvc 迁移映射中账户流水表 AccountType 列固定写 1 | 迁移固定值，非业务可变 [代码验证 DBTableMapperConfig ColumnMapper("AccountType",1)] |

<!-- 新增术语追加在表格末尾 -->
