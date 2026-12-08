# 超市卡奖品发放mq、回调接口

## 变更记录

<table><tr><td rowspan="1" colspan="1">

时间


</td><td rowspan="1" colspan="1">

内容


</td><td rowspan="1" colspan="1">

修改人


</td></tr><tr><td rowspan="1" colspan="1">

2022.09.29


</td><td rowspan="1" colspan="1">

init


</td><td rowspan="1" colspan="1">

顾书宽


</td></tr><tr><td rowspan="1" colspan="1">

2023.09.12


</td><td rowspan="1" colspan="1">

全都能充


</td><td rowspan="1" colspan="1">

苏明磊


</td></tr></table>

## 1、发红包MQ

topic:

线上：giftcard_send_award

预发MQ：giftcard_send_award_pre

测试：giftcard_send_award_test

消息体

<table><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

参数


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

必填


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

Remark


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

channel


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

1:激励中台消费


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

一致


</td><td rowspan="1" colspan="1">

memberId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

业务id


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

orderId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

充值订单（可做唯一键值）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

orderAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

充值金额


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

pin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

充值pin


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

orderPin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

订单pin


</td><td rowspan="1" colspan="1">

order上


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

promotionId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

礼品卡活动id/激励活动id


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

giftcardId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

超市卡卡号


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

awardType


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

超市卡奖励类型：1红包；2赠券

购物卡类型透传下单入参

时尚卡特殊类型（11 红包）


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

awardAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

奖励金额


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

dateSubmit


</td><td rowspan="1" colspan="1">

Date


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

提单时间


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

expireTime


</td><td rowspan="1" colspan="1">

Date


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

赠金过期时间


</td><td rowspan="1" colspan="1">

购物卡赠红包有


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

rechargeType


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

订单业务来源：1 充值、3 赠送 

5 充值-余额升级（购物卡转移）、

7 充值-余额转移（膨胀金转移）

101 普通充值

102 送礼充值

103 周期充值

104 周期送礼

105 收礼

106 周期收礼

107 过桥充值

108 过桥充值送礼

109 外卖卡余额转赠送礼单充值

110 外卖卡送礼收礼单充值

111 代我充


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

子单


</td><td rowspan="1" colspan="1">

rechargeSubType


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

充值子类型


</td><td rowspan="1" colspan="1">

膨胀金转移（rechargeType=7）：1自充自用，2赠送-未领，3赠送-已领，4 未赠送未领取


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~subplayType~~


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~110 外卖群送礼（送礼系统送礼、走送礼收礼）~~

~~外卖送单人（走送礼系统）~~

 



</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/pxQLDFI70Lb5vT1sCrA6/files/HzkzqQw2YvaVpvTMNJht/link)

</td></tr><tr><td rowspan="1" colspan="1">

一致


</td><td rowspan="1" colspan="1">

cardBrandId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

卡品牌


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

一致


</td><td rowspan="1" colspan="1">

business


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

7,&quot;超市储值卡&quot;

9,&quot;时尚购物卡&quot;

10,&quot;外卖卡&quot;

11,&quot;健康卡&quot;

12,&quot;家装卡&quot;

13,&quot;京东图书购物卡&quot;

14,&quot;京东健康品牌购物卡&quot;

15,&quot;品牌饭卡&quot;


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~extId~~


</td><td rowspan="1" colspan="1">

~~String~~


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

~~激励活动id~~ 


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~skuId~~


</td><td rowspan="1" colspan="1">

~~Long~~


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

~~卡skuId~~


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

~~hbActivityId~~


</td><td rowspan="1" colspan="1">

~~String~~


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

~~红包活动id，券id~~


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

ruleId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

规档位规则id


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

thirdOrderId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

第三方订单号


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

refundRefId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

~~是~~


</td><td rowspan="1" colspan="1">

售后服务单号


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

parentOrderId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

父单（送礼单）订单号


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

parentOrderPin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

父单（送礼单）下单人


</td><td rowspan="1" colspan="1">

原始订单：识别逻辑


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

父单


</td><td rowspan="1" colspan="1">

parentOrderDateSubmit


</td><td rowspan="1" colspan="1">

Date


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

父单提单时间


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

giveNum


</td><td rowspan="1" colspan="1">

Integer


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

赠品数量


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

receiveMessageExtMap


</td><td rowspan="1" colspan="1">

Map&lt;String,String&gt;


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

收礼消息扩展字段


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

```java
public class ReceivedGiftMsg {    /**     * 礼品卡订单号（送礼订单号）     */    private String newGiveGiftOrderId;    /**     * 收礼订单号     */    private String newReceiveGiftOrderId;    /**     * 类型（10-收礼充值、20-过期返还）、     */    private Integer receivedGiftType;    /**     * 送礼流水号     */    private Long newGiveGiftId;    /**     * 收礼单流水号     * 若 receivedGiftType=10（收礼充值） 则该字段不为null     * 若 receivedGiftType=20（过期返还） 则该字段为null     */    private Long newReceiveGiftId;    /**     * 收礼单充值状态 TODO 具体枚举值待定义     * 10-充值成功/返还成功     * 40-充值失败/返还失败     */    private Integer rechargeStatus;    /**     * 充值失败/返还失败原因     * 若 rechargeStatus = 40 则为返还失败时不为null     */    private String rechargeFailReason;    /**     * 消息发送时间戳     */    private Date timestamp;}
```

 


## 2、发红包回调jsf

maven:

<table><tr><td rowspan="1" colspan="1">

&lt;groupId&gt;com.jd.giftcard&lt;/groupId&gt;
&lt;artifactId&gt;giftcard.soa.promotion-client&lt;/artifactId&gt;
&lt;version&gt;0.0.40-SNAPSHOT&lt;/version&gt;


</td></tr></table>

 


jsf:  com.jd.giftcard.soa.promotion.api.IPromotionService # sendAwardBack

别名：PROMOTION-LF-YFB-SUPER-MARKET

入参：

```markup
StorageAwardCmd
```

<table><tr><td rowspan="1" colspan="1">

参数


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

必填


</td><td rowspan="1" colspan="1">

说明


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

```markup
baseParam
```


</td><td rowspan="1" colspan="1">

```markup
BaseParam
```


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

鉴权参数


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

memberId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

业务id


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

orderId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

充值订单


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

`pin`


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

充值pin


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

awardType


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

奖励类型：1红包；2赠券


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

awardAmount


</td><td rowspan="1" colspan="1">

BigDecimal


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

奖励金额


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

sendSuccess


</td><td rowspan="1" colspan="1">

boolean


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

发放是否成功


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

failMsg


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

失败原因


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

hbId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

红包id，券id


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

promotionId


</td><td rowspan="1" colspan="1">

Long


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

活动ID


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

ruleId


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

规则ID（阶梯ID）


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

膨胀金转移（rechargeType=7）：1自充自用，2赠送-未领，3赠送-已领


</td></tr><tr><td rowspan="1" colspan="1">

orderPin


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

订单pin


</td><td rowspan="1" colspan="1">

order上


</td></tr><tr><td rowspan="1" colspan="1">

targetType


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

发放对象类型：1 收礼人（pin），2 送礼人（orderPin）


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

extMap


</td><td rowspan="1" colspan="1">

Map&lt;String,String&gt;


</td><td rowspan="1" colspan="1">

扩展信息


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

BaseParam

<table><tr><td rowspan="1" colspan="1">

变量


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

必填


</td><td rowspan="1" colspan="1">

说明


</td></tr><tr><td rowspan="1" colspan="1">

securityKey


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

密钥key 需申请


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

请求用户IP


</td></tr><tr><td rowspan="1" colspan="1">

operator


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

操作者，没有可以填下单pin


</td></tr><tr><td rowspan="1" colspan="1">

channel


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

渠道来源 需申请


</td></tr><tr><td rowspan="1" colspan="1">

remark


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

出参：Result&lt;Boolean&gt;

<table><tr><td rowspan="1" colspan="1">

参数


</td><td rowspan="1" colspan="1">

类型


</td><td rowspan="1" colspan="1">

必填


</td><td rowspan="1" colspan="1">

说明


</td></tr><tr><td rowspan="1" colspan="1">

isSuccess


</td><td rowspan="1" colspan="1">

boolean


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是否成功


</td></tr><tr><td rowspan="1" colspan="1">

errCode


</td><td rowspan="1" colspan="1">

int


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

errMessage


</td><td rowspan="1" colspan="1">

String


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

 


## 3、发红包批量回调jsf

[https://j-api.jd.com/fe-app-view/demandManage/4875?interfaceType=3&amp;methodId=2340561&amp;type=1](https://j-api.jd.com/fe-app-view/demandManage/4875?interfaceType=3&methodId=2340561&type=1)

 


## 超市发红包扩展节点

```plaintext
"theExtTags": [        {          "val": "5L3SXGWC4FCTMBTRIRINHIMYK3YRLL7YA6VJ4JUQ3MC4NHC2PHWHK7JEL3GY7OKKA72D7N6O2NSINEIZBEEGPA4ZYM",          "key": "eid"        },        {          "key": "InvoicePersonalNameENC"        },        {          "val": "301",          "key": "TRADE-SDK-BUID"        },        {          "key": "mt_ext"        },        {          "val": "RULEID",          "key": "channel"        },        {          "val": "{\"basket\":{\"CombinationBundleRelation_1418724091116314624\":[\"BundleRelation_1418724091267309568\"]},\"bundle\":{\"BundleRelation_1418724091267309568\":[\"1012_1418724090915307524\"]},\"combinationBundle\":{\"$ref\":\"$.basket\"},\"order\":{\"150128819\":[\"CombinationBundleRelation_1418724091116314624\"]}}",          "key": "range"        },        {          "val": "36:3|38:1|8:2|139:1|50:6|435:1|153:1|25:2|154:9|155:6|189:2|61:1|63:2",          "key": "SendPayDict"        },        {          "val": "2",          "key": "isDefaultAddress"        },        {          "val": "{\"totalAmount\":null,\"balanceAmount\":null,\"status\":3}",          "key": "limitBuyResponseInfo"        },        {          "val": "[{\"siteId\":0,\"shopId\":\"1000125422\",\"skuId\":100013359966}]",          "key": "shopIdFlags"        },        {          "val": "100666",          "key": "sdkBussniessTypeId"        },        {          "key": "giveFlag"        },        {          "val": "1",          "key": "newInvoiceVersion"        },        {          "val": "000",          "key": "forceBotTag"        },        {          "val": "[{\"giveAmount\":2,\"promotionId\":15267,\"ruleId\":\"105651\",\"ruleType\":1}]",          "key": "promotionGiftRuleList"        },        {          "val": "00000000000",          "key": "DownLoad_Phone"        },        {          "val": "11.90.140.129",          "key": "sdkServerName"        },        {          "val": "1",          "key": "OFC_UseOfcParentOcsData"        },        {          "val": "[]",          "key": "skuSopJzd"        },        {          "val": "cn_retail_giftcard",          "key": "cjgCode"        },        {          "val": "7-9999900001",          "key": "memberId"        },        {          "val": "1",          "key": "ofcTimeLimitSplitFlag"        },        {          "val": "-29551365~31",          "key": "traceId"        },        {          "key": "orderSource"        },        {          "key": "DownLoad_Pwd"        },        {          "val": "7",          "key": "business"        },        {          "val": "0000000000000000201000000000011500100100000000006300401000000100000000000000000000000000000000000000",          "key": "plusUserFlag"        },        {          "val": "AAT50iRMl+5xFjX10tQfA5TLlQya+7r3ByFjogGzZVON+fskBO7p15NayRHh5ZN8DbCrdR+g",          "key": "addressDetailENC"        },        {          "val": "1800",          "key": "AutoCancelTime"        },        {          "key": "mt_subsite"        },        {          "val": "2",          "key": "splitGiftRelation"        },        {          "val": "{\"isCentUnit\":1,\"couponSortSplitFlag\":1}",          "key": "OrderSplitShuntInfo"        },        {          "val": "{\"apt\":[],\"dpt\":[]}",          "key": "aerfaTime"        },        {          "val": "34510",          "key": "cardBrandId"        },        {          "key": "mt_xid"        },        {          "key": "port"        },        {          "val": "{\"invoiceConsigneeEmail\":null,\"invoiceConsigneeEmailENC\":null,\"invoiceConsigneePhone\":null,\"invoiceConsigneePhoneENC\":null}",          "key": "InvoiceExpend"        },        {          "val": "giftcard.soa.purchase",          "key": "AutoCancelTimeSource"        },        {          "val": "1800",          "key": "AutoShowCancelTime"        },        {          "val": "{\"horizontalTags\":{\"CombinationBundleRelation_1418724091116314624\":[\"core.trade-HTG#jd.cn.jdr.jszt:base\"]},\"orderTagNamespace\":[],\"verticalTags\":{\"CombinationBundleRelation_1418724091116314624\":\"core.trade-VTG#jd.cn.jdr.enterprise:giftCard\"}}",          "key": "basketTag"        },        {          "val": "{\"XPT\":{\"codDate\":\"2024-11-27\",\"promiseType\":\"0001\",\"selectedItem\":1,\"IsNewVersion\":1,\"isWorkerIn\":false,\"isCrssDay\":false,\"Speedhour\":\"-1\",\"stationId\":0}}",          "key": "promiseTime"        },        {          "val": "125919621|direct|-|none|-|1731641572809",          "key": "__jdv"        },        {          "val": "{\"240482\":\"203\",\"990\":\"0\",\"2184360\":\"1\",\"2245550\":\"100\",\"991\":\"0\",\"2184361\":\"0\",\"992\":\"3\",\"2189413\":\"1\",\"995\":\"001\",\"2184362\":\"1\",\"2180326\":\"0\",\"2180327\":\"0\",\"2180328\":\"1\",\"2242836\":\"1\",\"240582\":\"1769615999\",\"255796\":\"100022873091;4,100026196452;4,100015916939;4,100029019138;4,100030303884;4,100030361289;4\",\"31\":\"1\",\"2245561\":\"null\",\"2247735\":\"1\",\"2188838\":\"1\",\"2184359\":\"1\",\"2240707\":\"1\",\"240568\":\"1\",\"2283116\":\"1\",\"2246850\":\"1\",\"251456\":\"1\",\"2289292\":\"1\",\"2187037\":\"00\",\"2239193\":\"1\",\"2239192\":\"V1\",\"2246744\":\"1\",\"968\":\"0\",\"2188535\":\"硬装后期,软装后期,软装前期\",\"2188536\":\"201\",\"2188537\":\"2012\",\"2240126\":\"0\",\"2240125\":\"0\",\"2240127\":\"0\",\"2245536\":\"4\",\"971\":\"10101\",\"973\":\"1\",\"974\":\"1\",\"2188981\":\"0\",\"2242930\":\"4\",\"985\":\"0\",\"986\":\"0\",\"253503\":\"1\"}",          "key": "userFlagTags"        },        {          "key": "promise311tag"        },        {          "val": "SUPER_MARKET_-Unknown-38sKuzsYn8hRjnzze2Qu4WUeABfR",          "key": "purchaseChannel"        },        {          "val": "{'isCalculate':true,'needReCalculate':false,'cancelType':99,'timeOut':1800,'showTimeOut':1800}",          "key": "cancelTimeReply"        },        {          "val": "",          "key": "SOP_VENDER_SENDPAY"        }      ],
```
