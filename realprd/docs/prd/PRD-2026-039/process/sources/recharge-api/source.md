# 超市卡—全都能充—接口文档（三期）

# 一、环境信息

```markup
POM
   <groupId>com.jd.giftcard</groupId>       <artifactId>giftcard.soa.purchase-client</artifactId>   <version>0.0.54-SNAPSHOT</version>
```

### 预发别名

风控、下单预发别名：PREPUB

**限流：JSF限流1500**

# 二、接口信息

## 1.1  营销风控接口

接口类型：JSF

接口作用：营销风控接口

接口：com.jd.giftcard.soa.purchase.client.service.SafeCertificationService

别名：

```sql
廊坊：WEB-LF汇天：WEB-HTmarketSubmitOrder2000mspromotionRisk600msqueryStorageCardByPin500ms
```

Result&lt;Boolean&gt; promotionRisk(PromotionRiskParam promotionRiskParam);

参数信息PromotionRiskParam：

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

是否可为空


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

price


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

档位金额


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

userIp


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

用户ip


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

eid


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

eid


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

orderType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

订单类型，默认电子卡：33


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

channelType


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

渠道 1.pc 2.h5，枚举类


</td><td rowspan="1" colspan="1">

com.jd.giftcard.soa.purchase.client.dict.ChannelType


</td></tr><tr><td rowspan="1" colspan="1">

riskScene


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

风控场景：

1、超市储值卡

2、时尚购物卡

3、外卖卡

4、健康卡

5、家装卡

6、京东图书购物卡

7、京东健康品牌购物卡

8、品牌饭卡


</td><td rowspan="1" colspan="1">

com.jd.giftcard.common.risk.bind.RiskSceneEnum

分配


</td></tr><tr><td rowspan="1" colspan="1">

extendMap


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

sceneTag 

充值活动场景标签，1:营销活动（日常活动），2:月卡会员，3:日常兜底活动

6: 激励抢购活动 外卖送券需求

代我充场景：


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

baseParam


</td><td rowspan="1" colspan="1">

BaseParam


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

BaseParam

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

是否必传


</td><td rowspan="1" colspan="1">

说明


</td></tr><tr><td rowspan="1" colspan="1">

securityKey


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

密钥key（礼品卡侧分配）


</td></tr><tr><td rowspan="1" colspan="1">

systemName


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

请求系统名称


</td></tr><tr><td rowspan="1" colspan="1">

serverIp


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

请求服务器IP


</td></tr><tr><td rowspan="1" colspan="1">

userIp


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

请求用户IP(没有默认服务器ip)


</td></tr><tr><td rowspan="1" colspan="1">

operator


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

操作者（可以填系统名称）


</td></tr><tr><td rowspan="1" colspan="1">

channel


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

渠道来源（礼品卡侧分配）超市卡 28


</td></tr><tr><td rowspan="1" colspan="1">

remark


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

Result

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

success


</td><td rowspan="1" colspan="1">

Boolean


</td><td rowspan="1" colspan="1">

是否成功


</td><td rowspan="1" colspan="1">

请求是否成功


</td></tr><tr><td rowspan="1" colspan="1">

resultCode


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

信息编码


</td><td rowspan="1" colspan="1">

CODE_SUCCESS(0, &quot;成功&quot;),

CODE_FAIL(999, &quot;服务异常&quot;),

CODE_PARAM_ERROR(100, &quot;参数错误&quot;),

~~CODE_NORESULT~~~~(~~~~101~~~~,~~ ~~&quot;查无结果&quot;~~~~),~~

AUTHENTICATION_ERROR(102,&quot;鉴权失败&quot;),

CODE_DEMOTE(200,&quot;已降级&quot;),

CODE_FREQUENTLY(201,&quot;请求过于频繁&quot;)

CODE_MISS_STRATEGY(201, &quot;未命中策略，请求放过&quot;)


</td></tr><tr><td rowspan="1" colspan="1">

errorMsg


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

消息


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

value


</td><td rowspan="1" colspan="1">

Boolean


</td><td rowspan="1" colspan="1">

数据


</td><td rowspan="1" colspan="1">

风控校验是否通过


</td></tr></table>

## 1.2  下单接口（超市卡、购物卡、外卖卡）

接口文档：[https://j-api.jd.com/fe-app-view/demandManage/22599?interfaceType=3&amp;methodId=665852&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/22599?interfaceType=3&methodId=665852&type=1)

接口类型：JSF

接口作用：超市卡、购物卡下单

别名：

```sql
廊坊：WEB-LF汇天：WEB-HT
```

接口：com.jd.giftcard.soa.purchase.client.service.PurchaseService

Result&lt;MarketSubmitOrderResp&gt; marketSubmitOrder(MarketSubmitOrderReqmarketSubmitOrderReq);

入参：

MarketSubmitOrderReq

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

storageSubmitOrderReq


</td><td rowspan="1" colspan="1">

储值卡入参


</td><td rowspan="1" colspan="1">

Object


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

充值页返回


</td></tr><tr><td rowspan="1" colspan="1">

channel


</td><td rowspan="1" colspan="1">

渠道


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

渠道枚举：[前台页面链接参数说明（终端、入口、订单来源等）](https://joyspace.jd.com/pages/1G8NfeaPXNSM0rKJwmU1)

<table><tr><td rowspan="1" colspan="1">

渠道


</td><td rowspan="1" colspan="1">

值


</td><td rowspan="1" colspan="1">

枚举文档


</td></tr><tr><td rowspan="1" colspan="1">

超市落地页


</td><td rowspan="1" colspan="1">

SUPER_MARKET_LD


</td><td rowspan="5" colspan="1">

[E卡/购物卡—充值来源记录](https://joyspace.jd.com/pages/QkxTrT4iIiPYQqpmrbwQ)


</td></tr><tr><td rowspan="1" colspan="1">

超市组件


</td><td rowspan="1" colspan="1">

SUPER_MARKET_ZJ


</td></tr><tr><td rowspan="1" colspan="1">

退款充超市卡


</td><td rowspan="1" colspan="1">

SUPER_MARKET_TK


</td></tr><tr><td rowspan="1" colspan="1">

保险充超市卡


</td><td rowspan="1" colspan="1">

SUPER_MARKET_BX


</td></tr><tr><td rowspan="1" colspan="1">

商详半弹层


</td><td rowspan="1" colspan="1">

SUPER_MARKET_SX


</td></tr></table>

com.jd.giftcard.soa.purchase.client.dict.PurchaseChannelEnum

SECKILL(&quot;seckill&quot;,&quot;秒杀跳转&quot;),SEARCH_SKU(&quot;searchSku&quot;,&quot;通过sku跳转&quot;),STORE_PURCHASE_PD(&quot;storepurchasePd&quot;,&quot;储值卡频道页&quot;),GIFTCARD_PD(&quot;giftcardPd&quot;,&quot;pc礼品卡频道页&quot;),STORAGE_SHOP(&quot;storageShop&quot;,&quot;商家后台生成的链接&quot;),BUSINESS_DETAILS(&quot;BusinessDetails&quot;,&quot;商详活动楼层&quot;),SUPER_MARKET_LD(&quot;SUPER_MARKET_LD&quot;,&quot;超市储值卡落地页&quot;),SUPER_MARKET_ZJ(&quot;SUPER_MARKET_ZJ&quot;,&quot;超市储值卡组件&quot;),

SHOPPINGCARD(&quot;SHOPPINGCARD&quot;,&quot;时尚购物卡&quot;),

MEALCARD(&quot;MEALCARD&quot;,&quot;外卖卡&quot;)

SHOPPING_HEALTH_CARD(&quot;SHOPPING_HEALTH_CARD&quot;,&quot;健康卡&quot;)

HOME_IMPROVEMENT_CARD(&quot;HOME_IMPROVEMENT_CARD&quot;,&quot;家装卡&quot;)

BOOK_CARD(&quot;BOOK_CARD&quot;,&quot;京东图书购物卡&quot;)

HEALTH_BRAND_CARD(&quot;HEALTH_BRAND_CARD&quot;,&quot;京东健康品牌购物卡&quot;)

MEAL_BRAND_CARD(&quot;MEAL_BRAND_CARD&quot;,&quot;品牌饭卡&quot;)


</td></tr><tr><td rowspan="1" colspan="1">

business


</td><td rowspan="1" colspan="1">

业务渠道


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

[前台页面链接参数说明（终端、入口、订单来源等）](https://joyspace.jd.com/pages/1G8NfeaPXNSM0rKJwmU1)

com.jd.giftcard.soa.purchase.client.dict.PurchaseBusinessEnum

/** *超市储值卡*/MARKETSTORAGE(&quot;7&quot;,&quot;超市储值卡&quot;)

SHOPPINGCARD(&quot;9&quot;,&quot;时尚购物卡&quot;)

MEALCARD(&quot;10&quot;,&quot;外卖卡&quot;)

HEALTH_CARD(&quot;11&quot;,&quot;健康卡&quot;)

HOME_IMPROVEMENT_CARD(&quot;12&quot;,&quot;家装卡&quot;)

BOOK_CARD(&quot;13&quot;,&quot;京东图书购物卡&quot;) 

HEALTH_BRAND_CARD(&quot;14&quot;,&quot;京东健康品牌购物卡&quot;)

MEAL_BRAND_CARD(&quot;15&quot;,&quot;品牌饭卡&quot;)

GLOBAL_CARD(&quot;16&quot;,&quot;跨境卡&quot;)


</td></tr><tr><td rowspan="1" colspan="1">

baseParam


</td><td rowspan="1" colspan="1">

BaseParam


</td><td rowspan="1" colspan="1">

BaseParam


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

thirdOrderId


</td><td rowspan="1" colspan="1">

第三方订单号


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

channelWithJdv


</td><td rowspan="1" colspan="1">

渠道跟单参数


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

cookie：__jdv，为空不写入


</td></tr><tr><td rowspan="1" colspan="1">

unpl


</td><td rowspan="1" colspan="1">

跟单unpl


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

extMap


</td><td rowspan="1" colspan="1">

扩展参数


</td><td rowspan="1" colspan="1">

Map&lt;String,Object&gt;


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

退款服务单号key：refundRefId，财务退款完成消息 refId

退款标识key： marketOrderSource  1 退款充超市卡

2 保险转充超市卡

5 小金库转充超市卡

激励活动Id：originalPromotionId 无赠品时用于透传

[退款完成消息（RefundFinishMessage）](https://joyspace.jd.com/pages/6cyJyxZFAQaB7EljbRmO)

giver_order_id=&quot;送礼订单号&quot;

giver_order_pin = &#39;送礼人pin&#39;

自定义比例类型：rechargePriceType

Giving money to others

giver_order_pin

自定义比例类型：rechargePriceType = 1  赠金送他人、赠金送自己

赠金临时送自己，赠金送自己

sku名称：skuName

sku图片：skuPic

激励预发活动标识：envProfiles

线上：zh-prod

预发：zh-yf

测试：dev-dev

 


**giftCardChannelInfo**

[promotionGiftRuleList：下单统一活动赠品字段](https://joyspace.jd.com/pages/0HM9OGUKSMAVdxjrKRbt)

 



</td></tr><tr><td rowspan="1" colspan="1">

rechargeType


</td><td rowspan="1" colspan="1">

充值类型


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

1 充值、

3 赠送（赠礼订单）、

5 余额升级（购物卡转移）、

7 余额转移（膨胀金转移）、

9 超市退款充

15 保险转充超市卡

--0717新增---

16 小金库转充超市卡

 


101 普通充值

102 送礼充值（**送礼场景类型：**订单送单人、**订单群送礼**）

103 周期充值

104 周期送礼

105 收礼

106 周期收礼

107 过桥充值

108 过桥充值送礼

**109 外卖卡余额转赠送礼单充值（送礼场景类型：余额送单人、余额群送礼）**

**110 外卖卡送礼收礼单充值，参考 105**

111 品牌饭卡代我充

 


**** **-饭卡群送**（


1. 订单逻辑参考 102 下单，打sendpay和扩展节点参考 102；



1. 路由逻辑参考 5 余额升级（购物卡转移）逻辑，写一条卡转卡的任务


     新增一个任务类型


1. 在platform的任务处理逻辑， 需parentOrderIdThirdOrderId要参考过桥方案


）


</td></tr><tr><td rowspan="1" colspan="1">

sendPayTagSet


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

Set&lt;String&gt;


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

sendPay打标

<table><tr><td rowspan="1" colspan="1">

值


</td><td rowspan="1" colspan="1">

SendPay打标值


</td></tr><tr><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

&quot;996&quot;: &quot;1&quot;


</td></tr><tr><td rowspan="1" colspan="1">

2


</td><td rowspan="1" colspan="1">

&quot;412&quot;: &quot;1&quot;


</td></tr><tr><td rowspan="1" colspan="1">

3


</td><td rowspan="1" colspan="1">

&quot;412&quot;: &quot;1&quot;, &quot;1293&quot;: &quot;1&quot;


</td></tr><tr><td rowspan="1" colspan="1">

4


</td><td rowspan="1" colspan="1">

&quot;1312&quot;: &quot;1&quot;


</td></tr><tr><td rowspan="1" colspan="1">

5


</td><td rowspan="1" colspan="1">

&quot;1344&quot;: &quot;1&quot;


</td></tr></table>


</td></tr><tr><td rowspan="1" colspan="1">

colorRequestParam


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

ColorRequestParam


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

uniformBizInfo


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

UniformBizInfo


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

环境参数，交易四要素


</td></tr><tr><td rowspan="1" colspan="1">

riskExtendMap


</td><td rowspan="1" colspan="1">

透传给风控的参数


</td><td rowspan="1" colspan="1">

Map&lt;String, Object&gt;


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

传参前需要通知礼品卡配置


</td></tr></table>

StorageSubmitOrderReq

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

memberId


</td><td rowspan="1" colspan="1">

品牌会员体系id


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

超市卡：7-9999900001


</td></tr><tr><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

price


</td><td rowspan="1" colspan="1">

价格


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

档位金额


</td></tr><tr><td rowspan="1" colspan="1">

ruleList


</td><td rowspan="1" colspan="1">

参与活动规id


</td><td rowspan="1" colspan="1">

StorageRule


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

eid


</td><td rowspan="1" colspan="1">

设备id


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

fromMemberId


</td><td rowspan="1" colspan="1">

转出购物卡、膨胀卡mid 


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

转出购物卡、膨胀mid 


</td></tr><tr><td rowspan="1" colspan="1">

fromMemberName


</td><td rowspan="1" colspan="1">

转出购物卡、膨胀卡名称


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

rechargeSubType


</td><td rowspan="1" colspan="1">

充值子类型


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

膨胀金转移（rechargeType=7）：

1自充自用，2 赠送-未领，3赠送-已领，4 未赠送未领取

普通充值（rechargeType=101）：

5 充值送礼（群送）过期回充充值单，无需用户付款


</td></tr><tr><td rowspan="1" colspan="1">

expansionPayInfo


</td><td rowspan="1" colspan="1">

膨胀金转移支付信息


</td><td rowspan="1" colspan="1">

ExpansionPayInfo


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

膨胀金转移（rechargeType=7）需传


</td></tr><tr><td rowspan="1" colspan="1">

giftInfo


</td><td rowspan="1" colspan="1">

赠送信息


</td><td rowspan="1" colspan="1">

GiftInfo


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

periodicRecharge


</td><td rowspan="1" colspan="1">

周期性充值信息


</td><td rowspan="1" colspan="1">

PeriodicRecharge


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

sceneTag


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

充值活动场景标签，0:日常兜底活动 1:营销活动（日常活动），2:月卡会员，3:无锡员工，~~4：新人活动，5：加磅活动，~~

6: 激励抢购活动 外卖送券需求


</td><td rowspan="1" colspan="1">

 


外卖月卡新增、


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

insteadRechargeInfo


</td><td rowspan="1" colspan="1">

代我充信息


</td><td rowspan="1" colspan="1">

InsteadRechargeInfo


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**StorageRule**

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

promotionId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

活动ID


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

规档位规则id


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

超市下单赠品类型：1红包；2赠券

兼容方案， 临时加枚举11，兼容购物卡类型


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giveAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

赠品金额

发券时代表券数量，默认1


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giveName


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

赠品名称


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

expireTime


</td><td rowspan="1" colspan="1">

Date


</td><td rowspan="1" colspan="1">

赠金过期时间


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

rechargePriceType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

是否自定义比例类型


</td><td rowspan="1" colspan="1">

充值金额类型 

1 or null 固定本金

2 自定义本金


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

rechargePricePercentage


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

自定义比例

（示例 12.32 含义：12.34%）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giftCardPromotionFlag


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

是否礼品卡活动：

0 or null：激励系统活动；

1：E卡系统内部活动；

2：卡中台红包系统活动


</td><td rowspan="1" colspan="1">

赠金送礼新增


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giveNum


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

赠品数量


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

targetType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

发放对象类型：1 收礼人（pin），2 送礼人（orderPin）

红包不对


</td><td rowspan="1" colspan="1">

仅限群送礼场景

1 送他人

=2 或者为空，送自己：临时三天的送自己都为空


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

receivedGiftType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

类型（10-收礼充值、20-过期返还）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

equityValue


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

权益价值，单位：元


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~优惠券前台文案~~


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~活动抢购标~~


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleExtMap


</td><td rowspan="1" colspan="1">

Map&lt;String,String&gt;


</td><td rowspan="1" colspan="1">

档位扩展信息


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

ExpansionPayInfo

<table><tr><td rowspan="1" colspan="1">

字段


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

必传


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

assetsId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

资产id（卡号/活动id）


</td><td rowspan="1" colspan="1">

Y


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

activityId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

活动id


</td><td rowspan="1" colspan="1">

Y


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

assetsType


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

资产类型


</td><td rowspan="1" colspan="1">

Y


</td><td rowspan="1" colspan="1">

ACTIVITY 活动资产

CARD 卡资产


</td></tr><tr><td rowspan="1" colspan="1">

acceptPin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

绑卡pin


</td><td rowspan="1" colspan="1">

N


</td><td rowspan="1" colspan="1">

绑卡pin


</td></tr><tr><td rowspan="1" colspan="1">

cardStatus


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

卡状态


</td><td rowspan="1" colspan="1">

N


</td><td rowspan="1" colspan="1">

卡资产必传


</td></tr></table>

PeriodicRecharge

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

cycleTime


</td><td rowspan="1" colspan="1">

周期时间


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

cycleType


</td><td rowspan="1" colspan="1">

类型：1：日 2：周 3：月 4：季 5：年


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

whatTime


</td><td rowspan="1" colspan="1">

第几次：从0开始


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

从0开始，

0：第一次


</td></tr></table>

GiftInfo

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

giftGivingSkin


</td><td rowspan="1" colspan="1">

品牌会员体系id


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

默认：JDFP_0


</td></tr><tr><td rowspan="1" colspan="1">

giftGivingRemark


</td><td rowspan="1" colspan="1">

默认寄语


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

默认：送你一张饭卡，吃好喝好心情好


</td></tr><tr><td rowspan="1" colspan="1">

giftGivingTo


</td><td rowspan="1" colspan="1">

收礼人姓名


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

送礼，收礼必传

rechargeType=102、104、105、106


</td></tr><tr><td rowspan="1" colspan="1">

giftGivingToRealName


</td><td rowspan="1" colspan="1">

收礼人姓名


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

~~送礼，收礼必传~~

~~rechargeType=102、104、105、106~~

校验已去除


</td></tr><tr><td rowspan="1" colspan="1">

giftGivingToPin


</td><td rowspan="1" colspan="1">

收礼人pin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giftGivingExpireTime


</td><td rowspan="1" colspan="1">

分享过期时间


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

默认：72小时

单位分钟，送礼、周期送礼需传


</td></tr><tr><td rowspan="1" colspan="1">

orgOrderId


</td><td rowspan="1" colspan="1">

送礼订单号


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

收礼订单需传：rechargeType=105、106


</td></tr><tr><td rowspan="1" colspan="1">

orgOrderAmount


</td><td rowspan="1" colspan="1">

送订单本金金额


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

收礼订单需传：rechargeType=105、106


</td></tr><tr><td rowspan="1" colspan="1">

rechargePin


</td><td rowspan="1" colspan="1">

收礼人pin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

周期送礼，whatTime&gt;=1，必传

rechargeType=104


</td></tr><tr><td rowspan="1" colspan="1">

**giftGivingType**


</td><td rowspan="1" colspan="1">

赠礼类型


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

 **饭卡群送**

rechargeType=102、104、105、106

首先判断giftGivingType =4， 如果不为 4 giftGivingType =1 

其他不处理

![](https://apijoyspace.jd.com/v2/pages/hLS7macXqJFMRAU4oKNA/files/59drSqZhR5R1XYvmzco0/link)

</td></tr><tr><td rowspan="1" colspan="1">

newGiveGiftId


</td><td rowspan="1" colspan="1">

送礼流水号

送礼单号


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

新版 - 送礼流水号

102、109必有


</td></tr><tr><td rowspan="1" colspan="1">

newReceiveGiftId


</td><td rowspan="1" colspan="1">

收礼流水号


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

新版 - 收礼流水号

recharge_type=110  必有


</td></tr><tr><td rowspan="1" colspan="1">

giftGivingFriendsNum


</td><td rowspan="1" colspan="1">

收礼人数


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

**否**


</td><td rowspan="1" colspan="1">

收礼人数，群送礼时必传


</td></tr><tr><td rowspan="1" colspan="1">

giveGiftGiftAmount


</td><td rowspan="1" colspan="1">

送礼的赠金


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

**否**


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

receiveAmount


</td><td rowspan="1" colspan="1">

收礼金额


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

**否**


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

receiveGiftAmount


</td><td rowspan="1" colspan="1">

收礼赠金


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

**否**


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giveGiftExpiredDealWay


</td><td rowspan="1" colspan="1">

送礼过期后的处理方式


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

**否**


</td><td rowspan="1" colspan="1">

1：过期后 未收礼部分模拟送礼人自收礼


</td></tr><tr><td rowspan="1" colspan="1">

mealCardInfo


</td><td rowspan="1" colspan="1">

封闭平台下单外卖卡信息


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**ColorRequestParam**

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

client


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

客户端类型


</td><td rowspan="1" colspan="1">

小程序必填


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

clientVersion


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

客户端版本


</td><td rowspan="1" colspan="1">

小程序必填


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

osVersion


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

OS版本


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

model


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

型号


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

refererUrl


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

refererUrl


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

userAgent


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

userAgent


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

functionid


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

functionId


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

h5sr


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

调用waap接口加固的校验结果，h5sr是H5签名。


</td><td rowspan="2" colspan="1">

h5sr/jdgs（二选一）


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

jdgs


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

jdgs是原生侧签名。


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

appid


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

color接口appId


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

appKey


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

四要素


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**UniformBizInfo**

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

tenantId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

租户


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

buId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 业务单元ID


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

channelId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

渠道


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ua


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

UA


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

bybtTraffic


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

BYBT流量


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

language


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

语言


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

frontendAppKey


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

前端应用


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**InsteadRechargeInfo**

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

serviceAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

服务费金额


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

rechargeAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

实充金额


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

接口返回：

Result

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

success


</td><td rowspan="1" colspan="1">

Boolean


</td><td rowspan="1" colspan="1">

是否成功


</td><td rowspan="1" colspan="1">

true成功


</td></tr><tr><td rowspan="1" colspan="1">

code


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

信息编码


</td><td rowspan="1" colspan="1">

0成功


</td></tr><tr><td rowspan="1" colspan="1">

errorMsg


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

消息


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

data


</td><td rowspan="1" colspan="1">

GiftCardSubmitOrderResp


</td><td rowspan="1" colspan="1">

数据


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**GiftCardSubmitOrderResp**

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

是否可为空


</td><td rowspan="1" colspan="1">

说明


</td></tr><tr><td rowspan="1" colspan="1">

jdOrderId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

京东订单号


</td></tr><tr><td rowspan="1" colspan="1">

thirdOrderId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

第三方订单号


</td></tr><tr><td rowspan="1" colspan="1">

validateUrl


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

实名认证链接


</td><td rowspan="1" colspan="1">

cpin与bpin不同、success=false、code=13/16


</td></tr><tr><td rowspan="1" colspan="1">

operateRealNameUrl


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

操作人实名链接


</td><td rowspan="1" colspan="1">

success=false；code=14


</td></tr></table>

接口错误码：**实名认证确认m端操作**

<table><tr><td rowspan="1" colspan="1">

code


</td><td rowspan="1" colspan="1">

msg


</td><td rowspan="1" colspan="1">

后续操作


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

0


</td><td rowspan="1" colspan="1">

下单成功


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

参数错误/账户异常，请稍后再试或联系客服/主卡价格不符


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

12（卡单）


</td><td rowspan="1" colspan="1">

销售火爆，请稍后再试（购卡风控卡单，固定文案）


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

13（cpin未实名）


</td><td rowspan="1" colspan="1">

因《预付卡管理规定》等法律法规要求，京东需要对您的身份信息进行验证，并从验证方处获取您提供的姓名、身份证号码、手机号码并留存


</td><td rowspan="1" colspan="1">

提示跳转实名链接/pc端跳转实名认证链接


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

14（操作人未实名）


</td><td rowspan="1" colspan="1">

因《预付卡管理规定》等法律法规要求，京东需要对您的身份信息进行验证，并从验证方处获取您提供的姓名、身份证号码、手机号码并留存


</td><td rowspan="1" colspan="1">

提示跳转三要素实名链接/pc弹窗输入信息认证


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

16(bpin未实名)


</td><td rowspan="1" colspan="1">

您的账户存在风险，为保证交易安全，需要您通过PC端购卡并进行企业实名认证，企业实名认证存在审核周期，通过后会有短信提示，给您带来的不便敬请谅解


</td><td rowspan="1" colspan="1">

~~提示跳转实名链接/pc跳转实名认证链接~~

弹框提示


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

17(风控)


</td><td rowspan="1" colspan="1">

> 风控提示（购卡风控卡单，风控返回文案）



</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

18（赠卡风控）


</td><td rowspan="1" colspan="1">

销售火爆，请稍后再试（赠卡风控卡单，固定文案）


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

~~19（风控）~~


</td><td rowspan="1" colspan="1">

~~账号达到采购上限，请勿重复提交订单~~


</td><td rowspan="1" colspan="1">

~~无~~


</td><td rowspan="1" colspan="1">

合入状态17


</td></tr><tr><td rowspan="1" colspan="1">

~~20（风控）~~


</td><td rowspan="1" colspan="1">

~~销售火爆，请稍后再试~~


</td><td rowspan="1" colspan="1">

~~无~~


</td><td rowspan="1" colspan="1">

合入状态17


</td></tr><tr><td rowspan="1" colspan="1">

~~21（风控）~~


</td><td rowspan="1" colspan="1">

~~您的订单审核未通过，请先完成企业实名认证再下单~~


</td><td rowspan="1" colspan="1">

~~跳转bin实名链接~~


</td><td rowspan="1" colspan="1">

合入状态17


</td></tr><tr><td rowspan="1" colspan="1">

22（超过储值上限）


</td><td rowspan="1" colspan="1">

已达到储值上限，先去买点东西吧~


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

28（通下提单超时/失败）


</td><td rowspan="1" colspan="1">

暂不支持该账户下单，请联系4006560055


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

29（通下风控卡单）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

通下风控卡单


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

30（主卡状态异常，如冻结作废）


</td><td rowspan="1" colspan="1">

该账户已冻结暂无法购买，请联系4006560055


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

99


</td><td rowspan="1" colspan="1">

baseParam不合法/鉴权失败


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

999


</td><td rowspan="1" colspan="1">

异常提示


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

1001


</td><td rowspan="1" colspan="1">

下单成功，支付成功（膨胀金转移、购物卡转移）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

1002


</td><td rowspan="1" colspan="1">

下单成功，支付失败（膨胀金转移、购物卡转移）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

1003


</td><td rowspan="1" colspan="1">

余额不足


</td><td rowspan="1" colspan="1">

外卖卡余额送礼场景：则校验余额是否足够并锁定余额；若锁定余额失败，则返回余额不足


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## 1.2.1  超市卡、购物卡下单反查接口

[https://j-api.jd.com/fe-app-view/demandManage/22599?interfaceType=3&amp;methodId=1956048&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/22599?interfaceType=3&methodId=1956048&type=1)

## 1.3  取消订单mq

topic：market_order_cancel_topic

字段：

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

orderId


</td><td rowspan="1" colspan="1">

订单号


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

orderType


</td><td rowspan="1" colspan="1">

订单类型


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

电子卡：33


</td></tr><tr><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

price


</td><td rowspan="1" colspan="1">

金额


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleList


</td><td rowspan="1" colspan="1">

参与活动规id


</td><td rowspan="1" colspan="1">

StorageRule


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

thirdOrderId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

第三方订单号


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

business


</td><td rowspan="1" colspan="1">

业务渠道


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**StorageRule**

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

promotionId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

活动ID


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

规档位规则id


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

赠品类型：1红包；2赠券


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giveAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

赠品金额


</td><td rowspan="1" colspan="1">

是


</td></tr><tr><td rowspan="1" colspan="1">

giveName


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

赠品名称


</td><td rowspan="1" colspan="1">

是


</td></tr></table>

## 1.4 储值卡余额查询接口

接口类型：https

color网关api：storageAmount

接口作用：充值记录查询接口

接口url：[mygiftcard.jd.com/giftcard/storage](http://mygiftcard.jd.com/giftcard/storageRecord)[Amount](https://cf.jd.com/mygiftcard.jd.com/giftcard/storageAmount/market)[/market](https://cf.jd.com/mygiftcard.jd.com/giftcard/storageRecord/market)

接口字段：

<table><tr><td rowspan="1" colspan="1">

字段名称


</td><td rowspan="1" colspan="1">

字段描述


</td><td rowspan="1" colspan="1">

字段类型


</td><td rowspan="1" colspan="1">

是否为空


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

encodeJsonStr


</td><td rowspan="1" colspan="1">

加密参数


</td><td rowspan="1" colspan="1">

string


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

固定加密参数


</td></tr></table>

接口返回：

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

success


</td><td rowspan="1" colspan="1">

Boolean


</td><td rowspan="1" colspan="1">

是否成功


</td><td rowspan="1" colspan="1">

true成功


</td></tr><tr><td rowspan="1" colspan="1">

code


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

信息编码


</td><td rowspan="1" colspan="1">

0成功，1参数错误2未登录999异常


</td></tr><tr><td rowspan="1" colspan="1">

errorMsg


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

消息


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

data


</td><td rowspan="1" colspan="1">

**StorageAmountBean**


</td><td rowspan="1" colspan="1">

数据


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

**StorageAmountBean**

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

是否可为空


</td><td rowspan="1" colspan="1">

说明


</td></tr><tr><td rowspan="1" colspan="1">

balance


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

主卡余额


</td></tr><tr><td rowspan="1" colspan="1">

giftBalance


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

赠卡余额


</td></tr></table>

接口错误码

<table><tr><td rowspan="1" colspan="1">

code


</td><td rowspan="1" colspan="1">

msg


</td><td rowspan="1" colspan="1">

后续操作


</td><td rowspan="1" colspan="1">

充值消费记录


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

0成功


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

参数错误


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

√


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

2


</td><td rowspan="1" colspan="1">

未登陆


</td><td rowspan="1" colspan="1">

跳转登陆


</td><td rowspan="1" colspan="1">

√


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

3


</td><td rowspan="1" colspan="1">

查询失败


</td><td rowspan="1" colspan="1">

无


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

999


</td><td rowspan="1" colspan="1">

发生异常


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td><td rowspan="1" colspan="1">

√


</td></tr><tr><td rowspan="1" colspan="1">

-1


</td><td rowspan="1" colspan="1">

限流降级


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

√


</td><td rowspan="1" colspan="1">

√


</td></tr></table>

# 三、相关接口

复合查询接口

[超市卡余额&amp;充值&amp;消费记录查询](https://joyspace.jd.com/pages/V89RBCtMek2nCbOQeOT1)

### 1.5  JSF储值卡余额查询

[储值卡余额查询](https://joyspace.jd.com/pages/V89RBCtMek2nCbOQeOT1)

### 1.6  奖品发放mq、回调接口

[超市卡奖品发放mq、回调接口](https://joyspace.jd.com/pages/pxQLDFI70Lb5vT1sCrA6)

### 1.7 主卡充值记录查询

[【终版】首充礼金-秒杀-m端接口文档](https://joyspace.jd.com/pages/9YOh8EiheeKfPumKL5DM)

### 1.8 获取收银台地址

Jsf：[https://j-api.jd.com/fe-app-view/demandManage/22599?interfaceType=3&amp;methodId=1049115&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/22599?interfaceType=3&methodId=1049115&type=1)

http：[http://console.paas.jd.com/idt/online/interface/interfaceDetail/1/11279?methodId=154994](http://console.paas.jd.com/idt/online/interface/interfaceDetail/1/11279?methodId=154994)

### 1.9 充值成功mq

TOPIC：giftcard_recharge

```ada
线上：giftcard_recharge预发：giftcard_recharge_pre测试：giftcard_recharge
```

[giftcard_recharge  线上示例](https://joyspace.jd.com/pages/Tr9xxGNfHnY6V3QZOKuJ)

<table><tr><td rowspan="1" colspan="4">

GiftCardRechargeMsg


</td></tr><tr><td rowspan="1" colspan="1">

名称


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

必填


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

orderId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

主卡订单号


</td></tr><tr><td rowspan="1" colspan="1">

giftcardId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

主卡卡号


</td></tr><tr><td rowspan="1" colspan="1">

success


</td><td rowspan="1" colspan="1">

boolean


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

是否成功


</td></tr><tr><td rowspan="1" colspan="1">

rechargeTime


</td><td rowspan="1" colspan="1">

Date


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

充值成功时间（主卡完成）


</td></tr><tr><td rowspan="1" colspan="1">

purchaseOrder


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

充值订单号


</td></tr><tr><td rowspan="1" colspan="1">

amount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

充值金额


</td></tr><tr><td rowspan="1" colspan="1">

orderPin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

pin


</td></tr><tr><td rowspan="1" colspan="1">

channel


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

渠道


</td></tr><tr><td rowspan="1" colspan="1">

extraTagMap


</td><td rowspan="1" colspan="1">

Map&lt;String, String&gt;


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

活动信息key：promotionGiftRuleList

退款服务单号key：refundRefId

退款标识key： marketOrderSource  1 退款充超市卡

2 保险转充超市卡

5 小金库转充超市卡

激励活动Id：originalPromotionId 无赠品时用于透传


</td></tr><tr><td rowspan="1" colspan="1">

orderType


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

订单类型


</td></tr></table>

promotionGiftRuleList

<table><tr><td rowspan="1" colspan="1">

属性名


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

promotionId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

活动ID


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

规档位规则id


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

赠品类型：1红包；2赠券


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

giveAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

赠品金额


</td><td rowspan="1" colspan="1">

是


</td></tr><tr><td rowspan="1" colspan="4">

&quot;promotionGiftRuleList&quot;:&quot;[{\&quot;giveAmount\&quot;:10,\&quot;promotionId\&quot;:27998,\&quot;ruleId\&quot;:\&quot;1206619\&quot;,\&quot;ruleType\&quot;:1},{\&quot;giveAmount\&quot;:1,\&quot;promotionId\&quot;:27998,\&quot;ruleId\&quot;:\&quot;1206620\&quot;,\&quot;ruleType\&quot;:2}]&quot;,


</td></tr></table>

[promotionGiftRuleList：下单统一活动赠品字段](https://joyspace.jd.com/pages/0HM9OGUKSMAVdxjrKRbt)

### 1.10 判断是否开通过超市卡

[校验用户是否购买过储值卡&amp;超市卡接口文档](https://joyspace.jd.com/pages/QdNm5GrChkKKtuLxVC5h)

### 1.11 支付成功消息

测试：GiftCard_PS_Duizhang_Success_ghost_filter

预发：GiftCard_PS_Duizhang_Success_Pre

线上：GiftCard_PS_Duizhang_Success_Online

### 1.12 售后核销红包

```ada
com.jd.jgame.orders.gift.sdk.activity.SupermarketCardService使用了三个方法查询红包余额：queryConsumeHongBao核销红包：consumeHongBao红包冲正：correctHongBao
```

### 1.13 订单取消消息

```plaintext
线上：market_order_cancel_topic预发：market_order_cancel_topic_pre测试：market_order_cancel_topic
```

### **1.14 外卖卡收礼消息**

```plaintext
线上：gift_card_receive_topic_pre预发：gift_card_receive_topic测试：gift_card_receive_topic_test
```

[礼品卡绑卡消息](https://joyspace.jd.com/pages/tXyn80l2TtFD3MqYaUOl)

### **1.15 退款完成消息**

```plaintext
线上：storage_refund_result预发：storage_refund_result_pre测试：storage_refund_result
```

 


```sql
{"requestId":"1",//请求唯一id"id":1,//任务id"businessType":1,//业务类型或身份 1锦礼"realRefundAmount":5,//实退金额"status":1,//退款状态"refundAmount":10,//提交退款金额"type":1,//退款类型1全退2定额退"orders":[123,456]}com.jd.giftcard.common.business.enums.storage.StorageBusinessEnum
```

com.jd.giftcard.common.business.enums.storage.StorageBusinessEnum

```java
    FULI(1,"福粒"),    SHOPPING_CARD(2,"时尚品牌购物卡"),    MEAL_CARD(3,"饭票售后"),    HEALTH_CARD(4,"健康储值卡售后"),    HOME_CARD(5,"家装卡售后")
```

提交退款[https://j-api.jd.com/fe-app-view/demandManage/8277?interfaceType=3&amp;methodId=1983017&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/8277?interfaceType=3&methodId=1983017&type=1)

查询退款状态[https://j-api.jd.com/fe-app-view/demandManage/8277?interfaceType=3&amp;methodId=1983016&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/8277?interfaceType=3&methodId=1983016&type=1)

### **1.16** 批量查询品牌卡余额
com.jd.giftcardsoa.publicsoa.client.service.MyGiftCardComponet#queryBrandCardBalance

[https://j-api.jd.com/fe-app-view/demandManage/24155?interfaceType=3&amp;methodId=1981596&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/24155?interfaceType=3&methodId=1981596&type=1)

 


 


### **1.17 收礼绑卡消息**

topic

测试: gift_card_bind_topic_test

预发: gift_card_bind_topic_pre

生产: gift_card_bind_topic

 


[礼品卡绑卡消息](https://joyspace.jd.com/pages/tXyn80l2TtFD3MqYaUOl)

### **1.18 收礼绑卡消息**

```plaintext
各环境的Topic名称
测试：gift_card_received_gift_event预发：gift_card_received_gift_event_pre生产：gift_card_received_gift_event
```

```json
{  "newGiveGiftOrderId": "string",  // 赠送礼物订单ID  "newReceiveGiftOrderId": "string",  // 接收礼物订单ID  "receivedGiftType": 10,  // 礼物类型，默认10  "newGiveGiftId": long,  // 赠送礼物ID  "newReceiveGiftId": long,  // 接收礼物ID  "rechargeStatus": 10,  // 充值状态，10表示成功  "rechargeFailReason": "",  // 失败原因，成功时为空白  "thirdOrderId": "string",  // 第三方订单ID  "sendPin": "string",  // 送礼人pin  "receivePin": "string",  // 收礼人pin  "timestamp": "date"  // 时间戳}
```

 

