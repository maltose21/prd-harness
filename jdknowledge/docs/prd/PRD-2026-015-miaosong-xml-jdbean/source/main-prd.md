# 【主PRD】自营秒送 xml架构升级


1. 适用业务范围：自营秒送（原来称：真自营秒送）



1. 商品关系



   1. B2C销品和O2O销品1:1关系不变，B2C品存在销供不分离、销供分离两种情况



   1. 真自营逻辑：如果relationVo&gt;SkuInfoVo&gt;saleSkuInfo中包含zyoTo=1并且relationVo&gt;SkuInfoVo&gt;compositeMainSkuId不为null，则取compositeMainSkuId 作为skuId



1. XML调整：订单xml主节点商品调整为O2O销品，扩展节点记录出库B2C品，以及O2O销品和出库B2C品关系(现状：主节点记录出库B2C品，扩展节点记录O2O销品)



  - 旧版版



    - 供销未分离：[（真自营秒送O2O）自营秒送（销售品+供应品）+国补 xml示例](https://joyspace.jd.com/pages/59TBRbY49ti7QaOa664I)


    - 供销分离：[http://orderver.jd.com/cartXml.xml?orderId=3652230008671001&amp;ver=0；](http://orderver.jd.com/cartXml.xml?orderId=3652230008671001&ver=0)


  - 新版：[（新版）真自营秒送xml示例（初版，确认后更名）](https://joyspace.jd.com/pages/pNOWlKu0shJuc8Faa1sF)


1. 上线切量方案：交易前按pin切量，交易后订单增加切量标识（商品标识：checkOutTags=zyO2OSingle），原sendpay1348=1保持不变，新订单中包含真自营秒送商品（zyoto），含真自营秒送商品的父子订单都有切量标识


# 背景

自营秒送模式随着业务发展，目前受限于前期的订单类组套XML结构影响，买多赠多、组套等业务无法开展，随着零售一品多供、三单解藕业务发展、系统架构升级，自营秒送业务通过交易、履约、财经三个核心域评估可以复用一品多供的订单XML结构升级为单品结构，统一到系统架构建设的主航道，支持业务更好的发展。

 


# 项目ROI

<table><tr><td rowspan="1" colspan="1">

**业务目标**


</td><td rowspan="1" colspan="1">

**业务结果指标**


</td><td rowspan="1" colspan="1">

**统计口径**


</td><td rowspan="1" colspan="1">

**当前值**


</td><td rowspan="1" colspan="1">

**目标值**


</td><td rowspan="1" colspan="1">

**价值解释**


</td></tr><tr><td rowspan="2" colspan="1">

经营效率与成本收益


</td><td rowspan="1" colspan="1">

买M赠N销售单量、销售额


</td><td rowspan="1" colspan="1">

(项目后ROI - 项目前ROI) /项目前ROI


</td><td rowspan="1" colspan="1">

未实现


</td><td rowspan="1" colspan="1">

可实现


</td><td rowspan="1" colspan="1">

买M赠N带来的销量提升


</td></tr><tr><td rowspan="1" colspan="1">

虚拟组套销售单量、销售额


</td><td rowspan="1" colspan="1">

系统推荐最低价供方成交订单 / 多供订单


</td><td rowspan="1" colspan="1">

未实现


</td><td rowspan="1" colspan="1">

可实现


</td><td rowspan="1" colspan="1">

虚拟组套业务带来的销量提升


</td></tr></table>

# 项目节奏

需求沟通：9.17-10.20

主PRD评审：10.21-10.23

子PRD方案串评&amp;内评：10月底

开发：11月

上线：12月

# 整体说明

## **商品关系**


- B2C销品和O2O销品1:1关系不变



- B2C品存在销供一体和销供分离两种，B2C销品和B2C供品存在1:n的关系



  - 供销一体：现状、未来也还会有



  - 供销分离商品结构：10月中旬开始支持，按照自营业务切量节奏


 



## 主方案说明

**1、本次需求不涉及业务规则调整，纯技术架构升级**

**2、本次需求核心升级/调整内容如下，含上线切量方案**


   1. 采取试金石按pin切量方案切量，由结算中台控制


[高亮块:切量方案架构评估结论]

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/HZIAA0fZr2xIPj8tMTej/link)

   1. 切量期间会同时存在新老xml结构，需要相关系统识别，新xml或相关订单接口提供标识，



   1. 同一订单中真自营秒送商品xml结构保持一致，要不都是新xml结构，要不都是老结构



   1. 交易前与购物中台、结算中台交互的促销、券、价格中台、库存、结算网关、国补资格系统感知商品切量标识；交易后切量信息会在订单xml或者订单相关服务、数据表中体现（有新结构的标识，区分新xml结构、一品多供、销供一体业务场景）



   1. 新xml结构对比老xml结构核心信息调整如下，详见xml示例：



      1. 销售商品-O2O商品：从旧版xml的扩展节点调整到新版xml的主节点



      1. 履约品-B2C销品：从旧版xml的主节点调整到新版xml的扩展节点


## XML示例

<table><tr><td rowspan="1" colspan="1">

**版本**


</td><td rowspan="1" colspan="1">

**商品关系说明**


</td><td rowspan="1" colspan="1">

**XML示例**


</td><td rowspan="1" colspan="1">

**示例订单**


</td></tr><tr><td rowspan="2" colspan="1">

**旧版（已上线）**

 



</td><td rowspan="1" colspan="1">


- **供销未分离**：O2O品（扩展节点）-B2C品（主节点）


</td><td rowspan="2" colspan="1">

[（真自营秒送O2O）自营秒送（销售品+供应品）+国补 xml示例](https://joyspace.jd.com/pages/59TBRbY49ti7QaOa664I)


</td><td rowspan="1" colspan="1">

3630248000477173

[高亮块:供销一体]

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/qHGiJOKjgvEN5BnqgYKA/link)

</td></tr><tr><td rowspan="1" colspan="1">


- **供销分离**：O2O品（扩展节点）-B2C销品（主节点）-B2C供品（扩展节点）


</td><td rowspan="1" colspan="1">

3652230008671001

[高亮块:供销分离]

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/miThF4WofjfBQJMl0niu/link)

</td></tr><tr><td rowspan="1" colspan="1">

**新版（本次方案）**


</td><td rowspan="1" colspan="1">


- **供销未分离**：O2O品（主节点）-B2C品（扩展节点）


- **供销分离**：O2O品（主节点）-B2C销品（扩展节点）-B2C供品（扩展节点）


</td><td rowspan="1" colspan="1">

[真自营组套结构升级 xml 示例](https://joyspace.jd.com/pages/ifeRBu6mI01dLCtfoYmv)


</td><td rowspan="1" colspan="1">

待补充


</td></tr></table>

 


## XML升级变化（调研关注的xml信息）

<table><tr><td rowspan="1" colspan="1">

**核心信息**


</td><td rowspan="1" colspan="1">

**旧版XML**


</td><td rowspan="1" colspan="1">

**新版XML**


</td></tr><tr><td rowspan="1" colspan="1">

cart xml-O2O销品[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/EMORaj0mXu5ULewZX05q/link)

</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/INEdOoTbdLwB7OZsnYGi/link)

</td></tr><tr><td rowspan="1" colspan="1">

cart xml-B2C 供品[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

供销一体

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/dqEXFar1HglAGLGFfMaJ/link)
供销分离

B2C销品

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/dqEXFar1HglAGLGFfMaJ/link)
B2C供品

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/hmM61ZsO7TIArdzSjs2h/link)
 



</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/k4bmas2PyrpCnkygxhOZ/link)

</td></tr><tr><td rowspan="1" colspan="1">

CartXML **库存类型：**

Cart XMLsku扩展节点newstoretype=10，秒送门店类型10；[@赵辉](timline://chat?appid=ee&topin=zhaohui16)


</td><td rowspan="1" colspan="1">

newstoretype=10


</td><td rowspan="1" colspan="1">

取节点vendorSkuList中venderSource

 



</td></tr><tr><td rowspan="1" colspan="1">

CartXML **库存秒送仓ID：**

CartXML sku扩展节点mobileStoreId【站点ID】；[@赵辉](timline://chat?appid=ee&topin=zhaohui16)


</td><td rowspan="1" colspan="1">

mobileStoreId【站点ID】


</td><td rowspan="1" colspan="1">

取节点vendorSkuList中siteId

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/Mkr6MnXuJus0VjSNSBbO/link)

</td></tr><tr><td rowspan="1" colspan="1">

CartXML  **SKU维度siteid：**

CartXML sku扩展节点&lt;SiteId&gt;1016909241&lt;/SiteId&gt;[@赵辉](timline://chat?appid=ee&topin=zhaohui16)


</td><td rowspan="1" colspan="1">

SiteId


</td><td rowspan="1" colspan="1">

取节点vendorSkuList  中shopId

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/uSt4fVpxZdWF1bqUP40w/link)

</td></tr><tr><td rowspan="1" colspan="1">

CartXML **真自营O2O标识**

sku的商品扩展节点&lt;Key&gt;**saleSkuInfo**&lt;/Key&gt;中key&quot;**zyoTo**&quot;=1[@赵辉](timline://chat?appid=ee&topin=zhaohui16)[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/5rhSHKUTQ5BFsZDoIkEL/link)

</td><td rowspan="1" colspan="1">

取主节点下的扩展信息

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/2TpPbbdLiSI0vEp1yG3Y/link)

</td></tr><tr><td rowspan="1" colspan="1">

CartXML **真自营（商仓模式）采购价**

stock_purchasePrice[@赵辉](timline://chat?appid=ee&topin=zhaohui16)


</td><td rowspan="1" colspan="1">

stock_purchasePrice


</td><td rowspan="1" colspan="1">

取节点vendorSkuList中stockPurchasePrice

 



</td></tr><tr><td rowspan="1" colspan="1">

OrderXML中&lt;Key&gt;JDCombineSiteInfo&lt;/Key&gt;节点，siteid字段[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/rvCRZNdolD735PSWkBcE/files/IOREMu0AtIoqeDU9UAs4/link)

</td><td rowspan="1" colspan="1">

节点以及信息不变


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML中&lt;Key&gt;JDCombineSiteInfo&lt;/Key&gt;节点 &quot;storeTagInfo&quot;中的&quot;miaosongcang_type&quot;字段[@赵辉](timline://chat?appid=ee&topin=zhaohui16)

 



</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/rvCRZNdolD735PSWkBcE/files/IOREMu0AtIoqeDU9UAs4/link)

</td><td rowspan="1" colspan="1">

节点以及信息不变（O2O销品的标）


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML中&lt;Key&gt;JDCombineSiteInfo&lt;/Key&gt;节点“outid”=XX，真自营O2O的供品门店[@赵辉](timline://chat?appid=ee&topin=zhaohui16)


</td><td rowspan="1" colspan="1">

无示意图


</td><td rowspan="1" colspan="1">

节点vendorSkuList中siteId

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/EPt3I8L3Jd0K4P1IV6Sy/link)

</td></tr><tr><td rowspan="1" colspan="1">

**** OrderXML **主节点的库存秒送仓ID：**OrderXML中&lt;IdMobileStore&gt;[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/cnLWGDy9N27Hp5P8v6cb/link)

</td><td rowspan="1" colspan="1">

节点以及信息不变


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML **时效打标：**OrderXML中UserChooseBusinessInfoList/UserChooseBusinessInfo节点下，BusinessType=5且SendPayMarkPosition=&quot;171,1&quot;；[@王秀丽](timline://chat?appid=ee&topin=wangxiuli14)[@刘朝永](timline://chat?appid=ee&topin=liuzhaoyong1)[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/v6g6vjfwKa4z92xNwzu9/link)

</td><td rowspan="1" colspan="1">

节点以及信息不变，promise可提供标识是否门店发货订单


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML **自提配送方式场景**&lt;OrderPayShipmentInfo&gt;[@王秀丽](timline://chat?appid=ee&topin=wangxiuli14)[@刘朝永](timline://chat?appid=ee&topin=liuzhaoyong1)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/7JcBjuWW43xBRU8H8VVk/link)

</td><td rowspan="1" colspan="1">

大仓自提业务，目前自营秒送是秒送仓和门店履约，无该场景


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML 国补


</td><td rowspan="1" colspan="1">

skuGovSubsidyList

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/dlBL4NgguZAAfzry0Kyn/link)

</td><td rowspan="1" colspan="1">

节点不变


- “SKUuuid”和“供应品的SKUUuid”不变



- “supplySkuUuid”不写了，取stockDomainSnapshotData节点的vendorSkuList中取对应的供品信息


![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/lLxycoXOG1cWYM29zdsF/link)

</td></tr><tr><td rowspan="1" colspan="1">

OrderXML 支付[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/osoH7TseWae0dPGOidxS/link)

</td><td rowspan="1" colspan="1">

orderxml不变


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML 优惠券[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/OWCk3ctVs9vXCZiGQi73/link)

</td><td rowspan="1" colspan="1">

orderxml支持列表统一调整为销售品节点


</td></tr><tr><td rowspan="1" colspan="1">

OrderXML 扩展节点-运费、资金[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/8LGTA1Ga4ZxgE2gfxwlg/link)

</td><td rowspan="1" colspan="1">

orderxml支持列表统一调整为销售品节点


</td></tr><tr><td rowspan="1" colspan="1">

subsidytype节点信息[@张元](timline://chat?appid=ee&topin=zhangyuan33)--供应商结算关注[@刘紫璠](timline://chat?appid=ee&topin=liuzifan5)


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>

 


 


## 涉及模块/系统

<table><tr><td rowspan="1" colspan="1">

**涉及系统领域/模块**


</td><td rowspan="1" colspan="1">

**涉及系统**


</td></tr><tr><td rowspan="1" colspan="1">

营销领域


</td><td rowspan="1" colspan="1">

促销、优惠券、限购、红包、价格、到手价等


</td></tr><tr><td rowspan="1" colspan="1">

交易&amp;黄流


</td><td rowspan="1" colspan="1">

商品中台&amp;克隆中台、服务标签、购物车、结算页、搜推、订单、售后、退款、评价等


</td></tr><tr><td rowspan="1" colspan="1">

履约&amp;物流


</td><td rowspan="1" colspan="1">

履约、OFC、BIP、退供、内配、内单计费、WMS、DMS等


</td></tr><tr><td rowspan="1" colspan="1">

科技


</td><td rowspan="1" colspan="1">

收银台前置、支付营销、E卡、白条、先享后付、分分卡、订单本地化、金融统一账单等


</td></tr><tr><td rowspan="1" colspan="1">

财经&amp;CHO


</td><td rowspan="1" colspan="1">

支付决策、统一支付、OCS、CCS、价保等


</td></tr><tr><td rowspan="1" colspan="1">

国补


</td><td rowspan="1" colspan="1">

国补推荐、国补资格、方圆、3C业务系统、国补订单核销


</td></tr><tr><td rowspan="1" colspan="1">

风控


</td><td rowspan="1" colspan="1">

价格风控、营销风控、订单&amp;交易风控、赔付风控


</td></tr><tr><td rowspan="1" colspan="1">

数据


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

 


# 功能需求

## 营销

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

促销中台


</td><td rowspan="1" colspan="1">

滕思聪


</td><td rowspan="3" colspan="1">


1. 本次调整促销中台、限购、价格中台系统按照一品多供方案可以适配，无特殊改造



1. 购物车中台[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)、结算页中台[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)对切量商品传参O2O销品+zyoTo（内部确认[@滕思聪](timline://chat?appid=ee&topin=tengsicong)），不用识别商品切量标


1. 国补资格（资格扣减和回滚）：[@滕思聪](timline://chat?appid=ee&topin=tengsicong)按照销品交互，无变化


</td><td rowspan="1" colspan="1">


1. 自营秒送，放开组套结构限制



1. 促销创建是O2O品、促销命中O2O品



1. 促销未感知主子结构不影响促销内部优惠分摊[@刘梦欣](timline://chat?appid=ee&topin=liumengxin.17)


</td></tr><tr><td rowspan="1" colspan="1">

限购


</td><td rowspan="1" colspan="1">

滕思聪


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

价格引擎


</td><td rowspan="1" colspan="1">

滕思聪


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

优惠券中台


</td><td rowspan="1" colspan="1">

梁崇宇


</td><td rowspan="2" colspan="1">


1. 购物车中台[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)、结算页中台[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)对切量商品传参O2O销品


1. 不用识别商品切量标[@梁崇宇](timline://chat?appid=ee&topin=liangchongyu.1)


</td><td rowspan="1" colspan="1">


1. 当前未识别一品多供模型，需要新开发，参照促销改造一致评估



</td></tr><tr><td rowspan="1" colspan="1">

红包


</td><td rowspan="1" colspan="1">

梁崇宇


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

到手价中台


</td><td rowspan="1" colspan="1">

刘梦欣、liunan19


</td><td rowspan="1" colspan="1">

无改造


</td><td rowspan="1" colspan="1">

目前同步销品


</td></tr><tr><td rowspan="1" colspan="1">

结算网关


</td><td rowspan="1" colspan="1">

刘梦欣、liunan19


</td><td rowspan="1" colspan="1">


1. 结算网关入参从销品&amp;供品&amp;标，需要改成传销品[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)是否还有其他系统？


1. 需要购物车中台、结算页中台提供商品切量标识[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)

 



</td><td rowspan="1" colspan="1">

1、目前传主子品以及标，需要改成传销品

2、依赖购物车中台、结算前台提供切量识别标

3、促销未感知主子结构是否影响促销内部优惠分摊@滕思聪 --不关注，无影响


</td></tr><tr><td rowspan="1" colspan="1">

商卡


</td><td rowspan="1" colspan="1">

赵博一


</td><td rowspan="1" colspan="1">

无影响，联调测试


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

通天塔


</td><td rowspan="1" colspan="1">

张越

 



</td><td rowspan="1" colspan="1">

目前使用O2O销品，初步评估无变化，需要联调

1、促销、优惠券：无变化

2、库存：是否无库存--确认：无变化[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)

3、限购：包销品，真自营业务没有该业务


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

通天塔商品补全


</td><td rowspan="1" colspan="1">

向延玮(Vivi)


</td><td rowspan="1" colspan="1">

无影响，联调测试

1、促销、优惠券：无变化

2、库存：是否无库存--确认：无变化[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)

3、限购：包销品，真自营业务没有该业务


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

plus会员


</td><td rowspan="1" colspan="1">

何琪、谭阳


</td><td rowspan="1" colspan="1">

待评估


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

 


## 交易&amp;黄流

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

服务标签


</td><td rowspan="1" colspan="1">

董鹏飞


</td><td rowspan="1" colspan="1">

无影响


</td><td rowspan="1" colspan="1">

目前与商详中台、购物中台交互是使用O2O商品查询，在c端展示和订单xml中记录


</td></tr><tr><td rowspan="1" colspan="1">

商品中台、服务商品、克隆中台


</td><td rowspan="1" colspan="1">

王楠


</td><td rowspan="1" colspan="1">


1. 增加O2O商品克隆商品标签：如五粮液转机构，详细标签待补充[@齐腾玲](timline://chat?appid=ee&topin=qitengling)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

库存中台、逻辑批次、库存出管


</td><td rowspan="1" colspan="1">

林银碧


</td><td rowspan="1" colspan="1">


1. 真自营秒送库存查询



   1. 与购物车中台、结算页中台的交互调整：**不识别切量标识**，切量商品从类组套结构升级为单品（O2O销品）+销售门店（已有信息，销售门店来源：11）结构


   1. 库存定位后，返回秒送仓：10，京超：3  


   代办：


  - 确认供品取节点vendorSkuList中venderSource（10，3）确认是否转[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)


  - 主节点newstoretype---确认：取venderSource（10，3）；[@张元](timline://chat?appid=ee&topin=zhangyuan33)[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)


  - vendorSkuList是否还有记录11的字段（履约确定不使用）[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)


   1. 其他系统查询商品库存接口是否变化：如通天塔查询门店商品是否无货-无变化



   1. 客服赔付场景@许丽梅 ：库存提供接口入参O2O销品（给用户补发商品，与销售订单保持一致），需要查询商品库存，目前人工处理使用B2C品（一期没有支持补件，先评估改造）；

   代办：


  - 需要经分损益评估影响[@许丽梅](timline://chat?appid=ee&topin=xulimei7)


  - 需要按原单门店下单[@许丽梅](timline://chat?appid=ee&topin=xulimei7)[@齐腾玲](timline://chat?appid=ee&topin=qitengling)需要与业务沟通 ---确认了结论：确认本次不支持，保持现状（涉及O2O下品补单下单门店问题）


1. 本次xml记录库存相关部分核心变化



   1. 增加是否切换一品多供标(目前使用skurelationlist节点是否有值判断)---结算页增加



   1. 增加供销一体标（supplytype）---已有，非供销一体销品key值?[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)[@张元](timline://chat?appid=ee&topin=zhangyuan33)


   1. 与订单中台交互：库存信息记录升级，库存系统写skuRelation这个节点，下游OFC、财经、返利等系统识别



1. 出管：不改变出管的写数规则、结构



1. 逻辑批次：没有变化



1. 订单拆分、订单出库需要调整，是否支持改地址[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)


</td><td rowspan="1" colspan="1">


1. 下游影响评估



- 结算：是指哪个系统，赔付财务核算？[@许丽梅](timline://chat?appid=ee&topin=xulimei7)


- 核算、仓报价、B帐：本次均无影响



1. 订单后修改



1. 真自营、秒送仓、京超业务，不涉及改仓、改地址即不涉及修改xml



</td></tr><tr><td rowspan="1" colspan="1">

商卡


</td><td rowspan="1" colspan="1">

赵博一


</td><td rowspan="1" colspan="1">

无影响


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

黄流-商详前台


</td><td rowspan="1" colspan="1">

范仔洁


</td><td rowspan="1" colspan="1">

无影响


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

黄流-商详中台


</td><td rowspan="1" colspan="1">

BP：那云浩、产品：金洪影


</td><td rowspan="1" colspan="1">

无影响，需要联调


</td><td rowspan="1" colspan="1">

1、与促销、券交互仍然是销品


</td></tr><tr><td rowspan="1" colspan="1">

购物车中台


</td><td rowspan="1" colspan="1">

杨雪晴


</td><td rowspan="1" colspan="1">


1. 控制自营秒送xml切量计划，按pin切量，切量pin的自营秒送商品按照新方案与下游相关系统交互，未切量部分不变


切量标是否需要存储：商品、库存，加车环节获取，后续结算不再查询[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)


   1. 按切量加车，然后从实验组移除提单



   1. 购物车中存量商品



   1. 不同端商品加车



1. 感知切量变化的系统交互



   1. 与促销中台、限购[@滕思聪](timline://chat?appid=ee&topin=tengsicong)、券中台[@梁崇宇](timline://chat?appid=ee&topin=liangchongyu.1)交互：切量pin的真自营秒送商品按O2O品交互，非切量商品仍按照现状交互（O2O品、B2C品、自营秒送商品标）


   1. 与库存中台的交互变化[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)：切量自营秒送商品，从类组套结构升级为单品结构


   1. 结算网关：切量商品入参从销品&amp;供品&amp;标，需要改成传销品[@刘梦欣](timline://chat?appid=ee&topin=liumengxin.17)


   1. 与结算中台交互：切量pin按新xml结构提供标给结算页中台，直接给单品是否可以[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


   1. 京配履约和时效：是否只同步销品[@王秀丽](timline://chat?appid=ee&topin=wangxiuli14)[@齐腾玲](timline://chat?appid=ee&topin=qitengling)


</td><td rowspan="1" colspan="1">

与各系统交互信息确认：


1. 库存查询交互：销品@林银碧 ；



1. 履约-销品交互@王秀丽 



1. gis-销品交互@赵恒真 



1. 限购-入参O2O销品@滕思聪 



1. 服务品-销品，服务标签（@董鹏飞）-销品



1. 商品池（[@赵博一](timline://chat?appid=ee&topin=zhaoboyi3) -销品


1. 激励（sujiawen1）--不支持激励业务


参照一期：https://joyspace.jd.com/pages/cWqimWOtXNgvhRXrRZeV


</td></tr><tr><td rowspan="1" colspan="1">

~~小程序-购物车（不按照端切量）~~


</td><td rowspan="1" colspan="1">

~~叶伟红~~


</td><td rowspan="1" colspan="1">

~~不影响，无变化~~


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

黄流-购物车前台


</td><td rowspan="1" colspan="1">

BP：那云浩、产品：陈晓雯


</td><td rowspan="1" colspan="1">

不影响，无变化


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

黄流-结算页前台


</td><td rowspan="1" colspan="1">

郭倩钰


</td><td rowspan="1" colspan="1">

不影响，无变化


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

~~小程序-结算页（不按照端切量）~~


</td><td rowspan="1" colspan="1">

~~何朝宁~~


</td><td rowspan="1" colspan="1">

~~不影响，无变化~~


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

~~外卖APP（不按照端切量）~~


</td><td rowspan="1" colspan="1">

~~辛沐森~~


</td><td rowspan="1" colspan="1">

~~不影响，无变化~~


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

运费/服务费中台


</td><td rowspan="1" colspan="1">

张宏云


</td><td rowspan="1" colspan="1">

运费计算：从主子分别计算运费调整按O2O品计算，外部系统调用方式不变

待评估：调用方可能需要增加识别切量标[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)

 



</td><td rowspan="1" colspan="1">

运费中台与下面系统交互


- 商详中台-销品[@金洪影](timline://chat?appid=ee&topin=jinhongying2)


- 门详-销品



- 购物车中台一期同步2个品，只使用销品



- 结算页中台-



- 搜推中台-



- 运费促销、空车-现状不感知sku信息[@朱康辉(Hey)](timline://chat?appid=ee&topin=zhukanghui.hey)


</td></tr><tr><td rowspan="1" colspan="1">

结算页中台


</td><td rowspan="1" colspan="1">

张宏云


</td><td rowspan="1" colspan="1">


1. 识别切量标识：与购物车中台、库存交互，识别切量标识，按购物车中台切量标与相关系统交互，没有切量的保持不变[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)


   1. 与优惠券中台、红包、限购、促销中台交互变化：切量商品同步O2O销品获取券促信息，不需要切量标，非切量商品保持不变；[@梁崇宇](timline://chat?appid=ee&topin=liangchongyu.1)[@滕思聪](timline://chat?appid=ee&topin=tengsicong)


   1. 与方圆系统交互：增加真自营商品切量标，按照O2O销品交互[@齐霁](timline://chat?appid=ee&topin=qiji)


   1. 与库存中台的交互变化：切量商品从类组套结构升级为单品结构，**不识别切量标识**；[@林银碧](timline://chat?appid=ee&topin=linyinbi.1)


   1. 与卡中台调用保持不变：（调用链路：结算中台-&gt;卡中台@[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)-&gt;E卡[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5)：识别O2O品和B2C品（B2C销售品）

      待办：需要卡中台评估需要哪些信息 [@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)以及研发单独沟通


   1. 与企业余额交互：需要结算页评估，调用是否变化，目前结算页调用使用O2O销品@王瑄(Freya)



   1. 调用京东白条（白条交易）&amp;先享后付[@宋丹丹](timline://chat?appid=ee&topin=songdandan9)：同步了B2C销品和O2O品（关注O2O销品）


   1. 调用收银台前置：研发[@谢传威](timline://chat?appid=ee&topin=xiechuanwei1)调用入参与写xml结构保持一致


   1. 调用与结算网关：入参从销品&amp;供品&amp;标，需要改成传O2O销品，**不识别切量标识**@刘梦欣


   1. 调用订单交易风控：需要结算页同步B2C品(B2C销品，B2C供品）[@路圆梦](timline://chat?appid=ee&topin=luyuanmeng1)[@翁家丽](timline://chat?appid=ee&topin=wengjiali1)

   待办：需要卡中台评估需要哪些信息[@路圆梦](timline://chat?appid=ee&topin=luyuanmeng1)[@翁家丽](timline://chat?appid=ee&topin=wengjiali1)[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


   1. 与统一支付的交互：入参增加切量标识[@于渺(Yumi)](timline://chat?appid=ee&topin=yumiao.128)


1. 提单：按切量方案生成真自营秒送商品订单，并在订单总增加标识、调整业务节点信息变化：



   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都需要，客服系统[@刘洋](timline://chat?appid=ee&topin=liuyang804) ofc[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)等系统需要识别

      待办：1、切量标是啥(sendpay?商品标？)  2、同店真自营和B2C履约可选商品混单拆单放在哪个系统（交易拆分系统、ofc）[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)


   1. 增加一品多供识别标识(不同于B2C，O2O和B2C品之间本来就是一层组套关系，有相应的sku relation节点） ofc[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)等系统需要识别


   1. 增加供销一体标（supplytype）



   1. 依据外部系统同步信息，同步调整记录xml中节点及信息



1. 结算中台内部处理逻辑升级



</td><td rowspan="1" colspan="1">

1、切换期间需有商品切量标识别是否切换，建议使用新的商品标（非zyoto）
2、需要上游购物车中台提供标识，同步库存记录在订单xml中
3、税费（@高忠州）：一期是按销品入参，命中拆分都是销品,
4、与库存中台的交互变化：从类组套结构升级为单品结构
5、xml需要有切量标，客服系统新老订单展示需要@刘洋
6、订单交易风控：需要结算页同步B2C品信息@路圆梦
7、调用链路：结算中台-&gt;卡中台（@崔兆明）-&gt;E卡（@周光伟）：识别O2O品和B2C品（B2C销售品）；红包无类似的场景，使用O2O品交互@梁崇宇
8、与企业余额交互：需要结算页评估，调用是否变化，目前结算页调用使用O2O销品？@王瑄(Freya)
9、结算网关入参从销品&amp;供品&amp;标，需要改成传销品@刘梦欣

10、切量标

1）识别商品标，xml切量，组套结构怎么识别，保护切换一致

2）增加自营秒送xml切量标 客服[@刘洋](timline://chat?appid=ee&topin=liuyang804)[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)等系统

3）增加是否切换一品多供标(目前使用skurelationlist节点是否有幼值判断)

4）增加供销一体标（supplytype）


</td></tr><tr><td rowspan="1" colspan="1">

订单中台（-订单中台、订单中间件（tob）、订单消息）


</td><td rowspan="1" colspan="1">

张宏云


</td><td rowspan="1" colspan="1">

1、与结算中台交互变化：从类组套结构升级为单品结构
2、订单记录变化：识别自营秒送切换后的xml结构生成订单
3、给下游b端、c 端系统提供的订单查询服务是否有变化，如在线客服查询订单商品入参（c端服务，目前是O2O销品）在线客服-@李艳明

待办：需要明确接口，没有适配---确认订单中心服务，与订单中间件无关@李艳明 



</td><td rowspan="1" colspan="1">

1、与结算中台、库存中台交互变化：从类组套结构升级为单品结构
2、订单记录变化：识别自营秒送切换后的xml结构生成订单
3、给下游b端、c 端系统提供的订单查询服务是否有变化@张宏云，如在线客服查询订单商品入参（c端服务，目前是O2O销品）@李艳明
4、客服赔付场景@许丽梅：库存@林银碧、通用下单@张宏云 提供接口入参数商品：给用户补发商品，需要查询商品库存，目前使用B2C供品；一期没有支持补件，先评估改造；


</td></tr><tr><td rowspan="1" colspan="1">

订单中台（订单中心）


</td><td rowspan="1" colspan="1">

 隋佳琦(Jackey) 、朱君


</td><td rowspan="1" colspan="1">


1. 需要识别新xml结构的切量标



1. 识别新xml结构，调整内部记录信息，下游系统不用改造



</td><td rowspan="1" colspan="1">


1. 价保列表展示[@崔晋铭](timline://chat?appid=ee&topin=cuijinming1)


</td></tr><tr><td rowspan="1" colspan="1">

黄流-订单前台


</td><td rowspan="1" colspan="1">

@刘慧@王斌(Nick)


</td><td rowspan="1" colspan="1">

新增xml切量标，需要评估是否调整，之前评估如果是sendpay 1348的话会有调整，依赖标[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

交易-售后中台


</td><td rowspan="1" colspan="1">

@郭爽 韩雨晴


</td><td rowspan="1" colspan="1">


1. 识别订单xml切量标识，对切量部分按如下规则处理，未切量部分保持不变



   1. 售后服务单、售后退款-O2O销品[@罗姗](timline://chat?appid=ee&topin=luoshan.23)，售后中枢-B2C销品；


   1. 拆包、物流下单是B2C销品和B2C供品（没供品传B2C销品）@王传龙


   1. 星盘、售后政策销品和供品都关注：二期修改展示，增加B2C销品



   1. 对ocs商品依赖：@于渺(Yumi) ,目前提供主节点商品（O2O销品）查询服务，如果是其他sku需要转换后查询ocs




</td><td rowspan="1" colspan="1">


1、退款申请退款（二期改成：O2O销品）、售后服务单记录B2C销品和供品
3、备件库拆包&amp;物流下单（二期：调整商品取“B2C供品”-依赖@王传龙计算，需要B2C销品和B2C供品）、闪电退款使用供品-出库履约品
4、国补资格@滕思聪：二期--扣减与回滚、售后风控使用O2O销品：二期-无依赖
5、赠品售后：二期主赠一起切量
6、星盘、售后政策销品和供品都关注：二期修改展示，增加B2C销品
2、一品多供：备件库拆包&amp;物流下单（二期：调整商品取“B2C供品”-依赖@王传龙 计算，需要B2C销品和B2C供品）、闪电退款使用供品-出库履约品
3、对ocs商品依赖：@于渺(Yumi) ,目前提供主节点商品（O2O销品）查询服务，如果是其他sku需要转换后查询ocs
4、售后服务单：供应商结算使用B2C履约商品，ocs记录O2O销售品，售后服务单记录B2C销品和供品@韩雨晴@任猛
5、物流备件库系统是否涉及查询订单中间件 ----如果售后给的是销品用的是订单+销品，如果售后给的是供品用的是订单+供品@白江鹏


</td></tr><tr><td rowspan="1" colspan="1">

交易-售后前台


</td><td rowspan="1" colspan="1">

韩雨晴


</td><td rowspan="1" colspan="1">


1. 识别订单xml切量标识，前台展示O2O销品需要适配改造



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

财经-退款中台


</td><td rowspan="1" colspan="1">

罗姗


</td><td rowspan="1" colspan="1">

无影响


1. 不识别xml 不感知切量过渡，现状ocs是主节点B2C销品分摊，未来是O2O销品，售后申请申请使用sku与ocs分摊使用sku一致就无需改造@韩雨晴@于渺(Yumi)


1. 赔付系统依赖@许丽梅 ：退款O2O销品（提供：查询接口目前是B2C商品）


1. 价保系统@崔晋铭：价保查询退款中台使用的是主节点品，需要从原B2C品改成O2O销品，价保内部转化


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

内容-评价中台


</td><td rowspan="1" colspan="1">

骆启明


</td><td rowspan="1" colspan="1">

1、评价前台：展示O2O销品，无变化
2、识别新xml切换标识
3、识别切量xml中的O2O品、B2C履约品、销售门店ID

4、获取ocs、退款完成消息中的供品需要转化成O2O销品，上下游系统适配，无需改动


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

黄流-支付前置、收银台


</td><td rowspan="1" colspan="1">

BP：那云浩、产品：黄茜曼(Namix)、李雪亮


</td><td rowspan="1" colspan="1">

1、识别新xml切换标识，识别新的xml结构，读取O2O销品、B2C品（供销互换逻辑判断）
2、结算中台给的入参数compositeProductInfoList（O2O销品），同步科技收银台前置调整



</td><td rowspan="1" colspan="1">

1、国补节点：暂时评估未使用需要测试验证@黄茜曼(Namix) 
2、对统一支付交互依赖：无影响，会调用支付明细，无商品信息交互[@于渺(Yumi)](timline://chat?appid=ee&topin=yumiao.128)
3、支付分堆信息（fundsTradeData）：无变化[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td></tr></table>

## 履约&amp;物流

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

零售Promise（时效重算）


</td><td rowspan="1" colspan="1">

王秀丽


</td><td rowspan="1" colspan="1">

无影响

对加购物车中台调用是否有变化

**目前使用b2c销品**


</td><td rowspan="1" colspan="1">

1、商详中台、结算中台、搜索、门详获取时效，入参：O2O商品+库存定位的O2O销品门店+ZYO2O
2、后置：订单后流程无调整

 



</td></tr><tr><td rowspan="1" colspan="1">

OFC


</td><td rowspan="1" colspan="1">

郑博瑞


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 增加一品多供识别标识(不同于B2C，O2O和B2C品之间本来就是一层组套关系，有相应的sku relation节点）



   1. 增加供销一体标（supplytype）



1. 识别新的xml结构后内部逻辑调整，适配物流履约出库



1. 评估一品多供是否切换使用一套xml结构影响，如健康一品多码场景需关注@郑博瑞（曾评估的履约司正隆和拆分刘诏，财经）--可以支持


1. 供应商结算依赖 @刘紫璠：目前自营秒送是写的B2C品，一品多供写的B2C供品


1. 逻辑批次表是否有变化：无变化



1. 京超场景：以销定采，销供分离场景下采的商品是否有调整-无调整


待办：国补撞库使用B2C出库履约品[@任少伟](timline://chat?appid=ee&topin=renshaowei)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

流水倒扣、内配


</td><td rowspan="1" colspan="1">

雷占清


</td><td rowspan="1" colspan="1">

无影响


</td><td rowspan="1" colspan="1">

1、内配场景推送给结算的应付单据，商品查询是B2C、O2O、供品中的哪个sku@刘紫璠 ，自营秒送目前给结算推送数据，只有大件业务
2、流水倒扣结算，是否使用销品？-目前未推送数据


</td></tr><tr><td rowspan="1" colspan="1">

BIP（


</td><td rowspan="1" colspan="1">

@薛飞


</td><td rowspan="1" colspan="1">

无影响


</td><td rowspan="1" colspan="1">


1. 供应商结算使用B2C 品（有供写供，无供写销）



1. bip采购场景推送给结算的应付单据，商品查询是B2C、O2O、供品中



1. 以销定采：调用方，采购单类型，需要评估是否有变化@郑博瑞


</td></tr><tr><td rowspan="1" colspan="1">

退供


</td><td rowspan="1" colspan="1">

@孙丽丽


</td><td rowspan="1" colspan="1">

无影响


</td><td rowspan="1" colspan="1">

推供场景推送给结算的应付单据，商品查询是B2C品


</td></tr><tr><td rowspan="1" colspan="1">

逆向履约中心


</td><td rowspan="1" colspan="1">

@王传龙


</td><td rowspan="1" colspan="1">

无改造，需要联调

1、依赖BIP、退供系统， 与供应商结算、展示，RMA@孙丽丽政策是B2C商品（B2C销品、B2C供品）
2、与售后中台交互，需要B2C销品和B2C供品[@韩雨晴](timline://chat?appid=ee&topin=hanyuqing9)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

商家端-售后直通车


</td><td rowspan="1" colspan="1">

@张梦


</td><td rowspan="1" colspan="1">

无影响（由客服售后，商家不参与售后）


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

WMS


</td><td rowspan="1" colspan="1">

宋兹全


</td><td rowspan="1" colspan="1">

无影响，需要联调

OFC与国补撞库商品同步：B2C出库履约品


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

预分拣


</td><td rowspan="1" colspan="1">

宋兹全


</td><td rowspan="1" colspan="1">

@宋兹全拉群待确认

需要联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

物流-备件库


</td><td rowspan="1" colspan="1">

宋兹全、白江鹏、 孔春飞


</td><td rowspan="1" colspan="1">

无影响，需要联调



</td><td rowspan="1" colspan="1">

1、物流备件库系统是否涉及查询订单中间件 ----如果售后给的是销品用的是订单+销品，如果售后给的是供品用的是订单+供品@王传龙
2、自营秒送业务上目前不涉及维修


</td></tr><tr><td rowspan="1" colspan="1">

物流-维修中心@任佳伟


</td><td rowspan="1" colspan="1">

宋兹全、任佳伟


</td><td rowspan="1" colspan="1">

目前没有维修业务，不涉及


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## 本地

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

订单平台层


</td><td rowspan="1" colspan="1">

房云昊


</td><td rowspan="1" colspan="1">


1. 识别切换的新老xml标



1. 需要改造，识别供销品变化


 



</td><td rowspan="1" colspan="1">

场景：

1、运营查询订单异构数据：

2、时销平台异构订单数据


</td></tr><tr><td rowspan="1" colspan="1">

订单前端


</td><td rowspan="1" colspan="1">

房云昊


</td><td rowspan="1" colspan="1">

无影响，需要联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

JDSmart（订单生成之后）


</td><td rowspan="1" colspan="1">

陆萌


</td><td rowspan="1" colspan="1">

无影响（一品多供），需要联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

DMS（订单生成之后）


</td><td rowspan="1" colspan="1">

周浩（五星、3c、家电）


</td><td rowspan="1" colspan="1">

无影响，需要联调


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## 科技

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

收银台前置


</td><td rowspan="1" colspan="1">

方案：@崔爱利；产品@李根；

研发：@谢传威 /lishujie8


</td><td rowspan="1" colspan="1">

研发评估无影响，透传信息，联调测试

需要再二次明确：感知切量标，如入参o2o销品+B2C销品，结算页中台调用入参与写xml结构保持一致   ----确认结论：现状是O2O品，没有B2C品，本次保持不变[@张元](timline://chat?appid=ee&topin=zhangyuan33)


</td><td rowspan="1" colspan="1">

支付前置从订单xml、黄流结算页前置获取sku等信息，并透传给支付营销、各支付工具（企业余额、白条等）等下游系统，查询可用支付工具和营销 [@齐腾玲](timline://chat?appid=ee&topin=qitengling)


</td></tr><tr><td rowspan="1" colspan="1">

支付网关


</td><td rowspan="1" colspan="1">

方案：@崔爱利；产品：@李根，研发：@覃杨阳 


</td><td rowspan="1" colspan="1">

研发评估无影响，透传信息，联调测试

与研发沟通回复结论：确认无影响[@崔爱利](timline://chat?appid=ee&topin=cuiaili)


</td><td rowspan="1" colspan="1">

支付后，网关查询白条、白分期免息、营销中台获取sku信息，写台账+限品类营销通知ocs会使用sku [@齐腾玲](timline://chat?appid=ee&topin=qitengling)


</td></tr><tr><td rowspan="1" colspan="1">

企业余额


</td><td rowspan="1" colspan="1">

方案：@崔爱利；产品：@王瑄(Freya)研发：@刘二巍 


</td><td rowspan="1" colspan="1">

需要结算页评估，调用是否变化，目前结算页调用使用O2O销品？@张宏云


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

京东支付营销


</td><td rowspan="1" colspan="1">

高志元、产品-@赵洁， 研发-@贾晓磊

 



</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



1. 根据系统逻辑识别新xml结构信息，包含不限以下信息



   1. “compositeMainSkuUuid-O2O销品”改成取主节点sku uuid



   1. “cart xml saleSkuInfo-zyoto”仍然保留标，取主节点商品信息


待办：国补费用项（运费、服务费）分堆场景叠加一品多供的场景报文补充[@张元](timline://chat?appid=ee&topin=zhangyuan33)


1. 根据xml结构变化调整系统内部规则



</td><td rowspan="1" colspan="1">

1、京东白条（息费营销、本金营销）@宋丹丹 ：是否关注B2C供品？，如果需要从扩展节点取值--不关注
2、真自营场景compositeMainSkuUuid-O2O销品是否还有数据@张元@齐腾玲报文，
3、结算中台需要按照新结构同步O2O品和切量标@张宏云目前使用cart xml saleSkuInfo-zyoto识别

4、搜索、推荐前台交互不变
5、取主节点的商品解析营销元素
6、商详使用O2O子品与本系统交互
7、自营秒送目前使用O2O销品创建券促@张同浩确认，按照类目圈品


</td></tr><tr><td rowspan="1" colspan="1">

科技营销结算、支付本金、统一分摊


</td><td rowspan="1" colspan="1">

@董小华(Grace)  研发：游斌平、张学君


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 包含不限以下信息：依赖orderxml，国补节点信息变化后需要明确从哪取，需要：O2Osku uuid，B2C销品uuid，B2C供品uuid（结算使用），取主节点商品的Uuid[@齐腾玲](timline://chat?appid=ee&topin=qitengling)[@张元](timline://chat?appid=ee&topin=zhangyuan33)补充到示例


1. 根据xml结构变化调整系统内部逻辑



</td><td rowspan="1" colspan="1">

1、依赖orderxml，国补节点信息变化后需要明确从哪取，需要：O2Osku uuid，B2C销品uuid，B2C供品uuid（结算使用），参考“skuRelation”节点信息[@齐腾玲](timline://chat?appid=ee&topin=qitengling)
2、切量过渡：需要感知


</td></tr><tr><td rowspan="1" colspan="1">

京东白条（白条交易）


</td><td rowspan="1" colspan="1">

宋丹丹、魏一冉 研发：@蔡祥胜 @张尧 @胡汇鑫


</td><td rowspan="1" colspan="1">


1.  _识别订单新增标识和信息记录节点变化，新结构标识_  _@张宏云_ 


   1.  _xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有_ 



   1. “compositeMainSkuUuid-O2O销品”改成取主节点sku



1. 根据新xml结构信息变化调整系统内部逻辑



</td><td rowspan="1" colspan="1">

1、订单前结算中台同步：同步了B2C销品和O2O品（关注O2O销品），需要评估是否修改[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)
2、订单后识别xml中O2O销品同步白条风控@宁琦(Nydia)，与现状一致，O2O销品



</td></tr><tr><td rowspan="1" colspan="1">

京东白条（息费营销、本金营销、信用卡分期） 


</td><td rowspan="1" colspan="1">

宋丹丹、何立勇

研发：@何庆伟 


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. “compositeMainSkuUuid-O2O销品”改成取主节点sku



1. 根据新xml结构信息变化调整系统内部逻辑



</td><td rowspan="1" colspan="1">

1、切量过渡：需要感知，从xml取O2O销品；消2、息费金融依赖@叶浩(Storv)  ：对销品和供品都有依赖，透传信息
3、京东支付营销：是否关注B2C供品，如果需要从扩展节点取值  --不关注@赵洁


</td></tr><tr><td rowspan="1" colspan="1">

京东白条（白条风险）、白条保


</td><td rowspan="1" colspan="1">

宋丹丹、@宁琦(Nydia)


</td><td rowspan="1" colspan="1">

无改造


</td><td rowspan="1" colspan="1">

现状目前展示的是O2O销品，目前白条交易@宋丹丹需要提供什么商品-与现状一致，O2O销品


</td></tr><tr><td rowspan="1" colspan="1">

先享后付


</td><td rowspan="1" colspan="1">

宋丹丹、吴田田，研发：@翟春龙 


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化、新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. “compositeMainSkuUuid-O2O销品”改成取主节点sku



1. 根据新xml结构信息变化调整系统内部逻辑



</td><td rowspan="1" colspan="1">

1、订单前结算中台同步：同步了B2C销品和O2O品（关注O2O销品），需要评估是否修改[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)
2、订单后识别xml中O2O销品同步白条风控@宁琦(Nydia) 



</td></tr><tr><td rowspan="1" colspan="1">

分分卡


</td><td rowspan="1" colspan="1">

赵向丽


</td><td rowspan="1" colspan="1">

无影响，科技市场部对接，没有与商品对接，不用联调


</td><td rowspan="1" colspan="1">

**主站、内场业务**


</td></tr><tr><td rowspan="1" colspan="1">

订单本地化


</td><td rowspan="1" colspan="1">

赵洁，研发：@叶浩(Storv) 


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. “compositeMainSkuUuid-O2O销品”改成取主节点sku uuid



   1. 识别新xml中 skurelation中销品和供品关系信息



1. 根据新xml结构信息变化调整系统内部逻辑


 



</td><td rowspan="1" colspan="1">

1、目前取compositeMainSkuUuid-O2O销品，改为主节点sku,订单账单有依赖：@杜亚新
2、切量过渡：需要感知

3、息费金融依赖@宋丹丹 ：对销品和供品都有依赖，透传信息


</td></tr><tr><td rowspan="1" colspan="1">

金融统一账单


</td><td rowspan="1" colspan="1">

@杜亚新，研发：周星灿


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. “compositeMainSkuUuid-O2O销品”改成取主节点sku uuid



1. 根据新xml结构信息变化调整系统内部逻辑



</td><td rowspan="1" colspan="1">

1、依赖订单本地化@叶浩(Storv)，目前取compositeMainSkuUuid-O2O销品，改为主节点sku（product节点？，与订单确认@张宏云，目前正常商品取的skuId路径是：relationVo&gt;SkuInfoVo&gt;productId）
2、切量过渡：需要感知
3、现状感知：订单中台接口com.jd.order.sdk.export.QueryOrderInfoService#queryOrderInfo中
真自营逻辑：如果relationVo&gt;SkuInfoVo&gt;saleSkuInfo中包含zyoTo=1并且relationVo&gt;SkuInfoVo&gt;compositeMainSkuId不为null，则取compositeMainSkuId 作为skuId。


</td></tr></table>

 


## 财经

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

支付决策


</td><td rowspan="1" colspan="1">

于渺


</td><td rowspan="1" colspan="1">

无影响，不涉及改造

结算页中台使用o2o品调用（现状是o2o和b2c品）


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

统一支付


</td><td rowspan="1" colspan="1">

于渺


</td><td rowspan="1" colspan="1">


1. 与结算中台交互：依赖结算中台提供切量标识[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


1. 其他外部系统对统一支付依赖



   1. 台账-不感知商品@罗姗


   1. 内单计费-依赖大数据表@李煜政(Mia) 非标计费@盛贵超 


   1. 返利-不依赖ocs@张文光


   1. 损益-不直接依赖ocs  [@黄坤](timline://chat?appid=ee&topin=huangkun)

       



</td><td rowspan="1" colspan="1">

1、基于老场景调研：上下游系统（台账-不感知商品@罗姗、内单计费-依赖大数据表@李煜政(Mia)、返利-不依赖ocs，@张文光）、损益-依赖订单xml大数据表，需要确认ocs记录变化影响@孙尧、ebs@刘升融
2、根据zyoto=1判断是否有B2C货盘
3、统一支付：希望ocs@于渺(Yumi)记录B2C销品和货品，目前只有B2C销品，下游系统有依赖
4、前端支付@黄茜曼(Namix)@李雪亮---无直接交互
5、结算中台提供切量标识给统一支付


</td></tr><tr><td rowspan="1" colspan="1">

OCS


</td><td rowspan="1" colspan="1">

于渺


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 关注结算页记销品信息，订单xml主节点记录O2O销品（现状是B2C品）



   1. 成本计算时关注O2O销品和B2C供品的关系，从新xml结构的skuRelation节点获取信息



   1. 赠品信息节点变化识别（买赠）



1. 与上下游系统交互



   1. 关于售后：下游售后中台、退款都使用O2O销品交互，提供基于主节点商品-O2O销品查询服务，如下游系统依赖需要自行转化成O2O销品查询ocs



   1. 依赖统一支付：OCS查询统一支付的分摊结果，从现状记录B2C销品改为记录O2O销品



   1. 与国补系统交互：目前是B2C品（数据表变化，原纪录b2c品改成o2o品）[@胡媛](timline://chat?appid=ee&topin=huyuan1)


</td><td rowspan="1" colspan="1">

1、关注结算页记录节点信息-销品信息

2、成本计算时关注O2O销品和B2C供品的关系，从新xml结构的skuRelation节点获取信息；ocs分摊节点是主节点的O2O销品sku，与命中券促的商品一致@滕思聪；需要与研发确认现状是使用O2O品、B2C品命中促销、券@于渺(Yumi)
3、关于售后


- 需要退款@罗姗、售后@杨雪晴(Kaia)、ofc@郑博瑞依赖ocs的是O2O销售品；目前提供主节点sku查询服务（原来是B2C销品现更改为O2O销品），如果是其他sku需要转换后查询ocs


- 售后服务单记录：O2O销品@韩雨晴

4、赠品

已补充赠品xml信息：赠品记录在O2O销品的扩展节点，有相应的数量以及与B2C履约品的关系
5、ocs依赖统一支付[@于渺(Yumi)](timline://chat?appid=ee&topin=yumiao.128)：不识别真自营商品切量标与结算中台有单独的切量标识（已有），ocs查询统一支付的分摊结果，从现状记录B2C销品改为记录O2O销品、@于渺(Yumi)


</td></tr><tr><td rowspan="1" colspan="1">

[CCS](mailto:CCS@B账)


</td><td rowspan="1" colspan="1">

于渺


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 一品多供识别标识以及节点商品信息



1. 成本分摊计算



- 供销一体：退款中台@罗姗查询ccs使用的是主节点的O2O品，成本分摊记录在B2C销品，无变化；


- 供销分离：取B2C供品分摊，数据中会同时记录O2O销品和B2C供品，成本分摊记录在B2C销品，无变化；



1. 价保 



- 从ccs获取数据使用O2O销品（目前是B2C品） ，在供销分离场景下，B2C供品、O2O销品都会有记录@崔晋铭


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

价保


</td><td rowspan="1" colspan="1">

产品：@崔晋铭@毛子琛
运营：@顾静；


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 一品多供识别标识以及节点商品信息



   1. 赠品信息节点变化识别



1. 与外部系统交互



   1. 查询价退款中台：使用的是主节点品，需要从原B2C品改成O2O销品@罗姗


   1. 查询CCS系统：入参使用O2O销品（目前是B2C品）；在供销分离场景下， B2C供品、B2C销品、O2O销品都会记录，从B2C销品改成使用O2O销品交互@于渺(Yumi)


   1. 赔付系统查询请求：O2O销品，保持不变@许丽梅


   1. 国补：关注销品，不变[@胡媛](timline://chat?appid=ee&topin=huyuan1)


   1. 待办：区分供销一体：supply type，需要确认真自营是否有使用B2C供品交互的上下游 研发@刘江帆  结论：与产品直接沟通

   待办：上下游是否有影响[@齐腾玲](timline://chat?appid=ee&topin=qitengling)：[价保依赖服务梳理（真自营秒送项目价保调整）](https://joyspace.jd.com/sheets/rf883hIdbTk5siy192RB)


</td><td rowspan="1" colspan="1">

1、使用O2O销品价保，真自营切换过渡需要有识别标识
2、区分供销一体：supply type，需要确认真自营是否有使用B2C供品交互的上下游@刘江帆
3、已补充赠品xml信息：赠品记录在O2O销品的扩展节点，有相应的数量以及与B2C履约品的关系
4、赔付系统查询请求@许丽梅的商品是否有变化，目前是O2O销品--价保对外提供的是销品，没有变化
5、一品多供场景：价保查询退款中台@罗姗使用的是主节点品，需要从原B2C品改成O2O销品
6、国补场景关注什么信息？--销品
7、价保 从ccs获取数据使用O2O销品（目前是B2C品）@于渺(Yumi)；在供销分离场景下，B2C供品、O2O销品都会记录@于渺(Yumi)是取B2C供品、还是O2O销品

8、关注切量过度


</td></tr><tr><td rowspan="1" colspan="1">

销售统计


</td><td rowspan="1" colspan="1">

王齐钰


</td><td rowspan="1" colspan="1">

依赖ocs、价保系统 调整


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

B账


</td><td rowspan="1" colspan="1">

王齐钰


</td><td rowspan="1" colspan="1">

依赖ocs、价保系统调整


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

发票中台


</td><td rowspan="1" colspan="1">

高钟州


</td><td rowspan="1" colspan="1">

不涉及，联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

C端发票


</td><td rowspan="1" colspan="1">

高钟州


</td><td rowspan="1" colspan="1">

不涉及，联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

京豆、卡中台


</td><td rowspan="1" colspan="1">

崔兆明


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 一品多供识别标识以及节点商品信息



1. 基于新xml结构中商品节点信息变化，调整下单返豆逻辑（流水上写的O2O销品，计费需要B2C供品）



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

E卡


</td><td rowspan="1" colspan="1">

周光伟


</td><td rowspan="1" colspan="1">

无影响，联调测试


1. 与卡中台调用保持不变：（调用链路：结算中台-&gt;卡中台@[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)-&gt;E卡[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5)：识别O2O品和B2C品（B2C销售品）；


</td><td rowspan="1" colspan="1">

1、现状：使用卡时关注O2O品和B2C品，两个品都支持使用卡时才能生效
2、调用链路：结算中台-&gt;卡中台-&gt;E卡：识别O2O品和B2C销售品@张宏云


</td></tr><tr><td rowspan="1" colspan="1">

返利计费结算


</td><td rowspan="1" colspan="1">

产品：马永康、李永光

张文光


</td><td rowspan="1" colspan="1">

无影响，联调


1. 返利依赖逻辑批次批次表无变化，表里目前使用的O2O品，返利使用的o2o品（销品/供品都有），追溯使用B2C出库品的供应商、成本/采购价



1. 经分损益依赖返利：目前结算&amp;与供应商回收使用O2O品；损益需要O2O销品@黄坤


</td><td rowspan="1" colspan="1">

1、返利不消费xml,关注逻辑出库表，表里目前使用的O2O品，返利使用的B2C出库品（销品/供品都有）
2、逻辑出库表原来记录的是销品信息，在一品多供项目中增加了B2C品信息
3、返利和损益都是使用的逻辑出库表
4、对统一支付[@于渺(Yumi)](timline://chat?appid=ee&topin=yumiao.128)有什么依赖：自营不涉及计费，无依赖
5、经分损益@黄坤依赖返利：目前结算&amp;与供应商回收使用O2O品；@张文光损益需要什么品，业务使用什么品收返利-O2O品收@张同浩取数据链路：出管消息-》销售统计-》逻辑批次-》返利-》损益


</td></tr><tr><td rowspan="1" colspan="1">

仓报价


</td><td rowspan="1" colspan="1">

[@韩东宇](timline://chat?appid=ee&topin=handongyu8)


</td><td rowspan="1" colspan="1">

无影响

仓报价依赖的出管无变化


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## CHO

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

供应商结算


</td><td rowspan="1" colspan="1">

@朱军利 ；产品：刘紫璠


</td><td rowspan="1" colspan="1">

无影响，联调

 



</td><td rowspan="1" colspan="1">

1、xml结构改造对结算无影响
2、结算目前关注信息
1）xml：关注subsidytype节点信息（主要是时尚业务，流水倒扣且百补业务，影响与供应商结算金额）@张元
2）出管表：关注wareid信息--无改造
3、赔付财务核算、损益（记录在B2C销品）是否有变化@许丽梅

4、BIP推送给结算的应付单据，商品查询是B2C、O2O、供品，如采购单、内配、退供---**目前自营秒送是写的B2C品，一品多供写的B2C供品**@郑博瑞
5、台帐、计费对统一支付@陈何钰骁有什么依赖
流水倒扣场景是否依赖O2O销品@马永康待确认：@刘紫璠
6、给供应商展示哪些商品信息@马永康待确认：@刘紫璠


</td></tr><tr><td rowspan="1" colspan="1">

经分/损益


</td><td rowspan="1" colspan="1">

经分：王晋玥明
产品：@黄坤


</td><td rowspan="1" colspan="1">

无影响，上游系统已经适配，需要联调，

1、返利使用是O2O销品@黄坤
2、BIP推送给结算的应付单据，是B2C商品还是O2O商品查询，如采购、内配--**损益依赖数据部分，无业务服务依赖**[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)
3、赔付财务核算、损益（记录在B2C销品）：--**损益依赖数据部分**，**无业务服务依赖**@许丽梅


</td><td rowspan="1" colspan="1">

1、依赖交易数据模型@孙尧变化，关注item_sku_id-O2O销品：交易模型中的item_sku_id：现状记录的是B2C销品，新方案会改为记录O2O销品（同流量埋点侧的sku），并且现有的pf_sku_id上不再记录O2O销品信息
2、依赖@张韦乐经分数据模型是否变化，关注：item_sku_id-O2O销品--不做调整
3、依赖返利：O2O品不变返利@张文光


</td></tr><tr><td rowspan="1" colspan="1">

EBS


</td><td rowspan="1" colspan="1">

收入核算：@刘颖（Icy）业务：黄帅克、王艺博
产品：订单收入-**@刘升融**，逆向库存：@刘泉亮， 大库库存-@张晓宇，库存核算-@于全杰


</td><td rowspan="1" colspan="1">

无影响，订单部分测试参与测试联系@刘升融

ocs、ccs、价保有取数据


</td><td rowspan="1" colspan="1">


1. 出库库存：无影响@张晓宇


1. 不关注切量@刘升融


1. 订单：已经适配一品多供，关注O2O销品，出库（vendorSkuList）：B2C销品&amp;B2C供品@刘升融


</td></tr><tr><td rowspan="1" colspan="1">

CFO-财务发票

（线上验证）


</td><td rowspan="1" colspan="1">

杨光


</td><td rowspan="1" colspan="1">


1. 与国补资格系统交互[@杨光](timline://chat?appid=ee&topin=yangguang13)：获取SN，使用O2O销品[@任少伟](timline://chat?appid=ee&topin=renshaowei)


      1. 发票名称：o2o销品[@杨光](timline://chat?appid=ee&topin=yangguang13)


      1. 其他发票信息（SN码、69码，规格型号）：目前是b2c销品改成主节点商品O2O销品[@杨光](timline://chat?appid=ee&topin=yangguang13)


1. 开发票、获取O2O品品名使用O2O销品



</td><td rowspan="1" colspan="1">


1. 正向开票：国补要求开票名称和销售品名称保持一致，商品名称使用销售品名称进行开票



1. 逆向开票：消费退款，价保，赔付消息时，使用供品或销品ID进行兼容，获取逆向信息



1. 目前使用什么商品开发票？，需要决策克隆商品是否打标（开票机构）[@齐腾玲](timline://chat?appid=ee&topin=qitengling)


1. 是否依赖ocs商品@于渺(Yumi)


1. 发票从国补拿sn(之前是O2O 品)@杨光


</td></tr><tr><td rowspan="1" colspan="1">

内单计费


</td><td rowspan="1" colspan="1">

王艺博、移动仓内配：@李煜政(Mia) 非标计费@盛贵超 


</td><td rowspan="1" colspan="1">

秒送非标计费@盛贵超： 依赖评估@宋兹全[@许成楠(Coco)](timline://chat?appid=ee&topin=xuchengnan.1)


</td><td rowspan="1" colspan="1">

1、移动仓内配@李煜政(Mia)：物流没有变动即没影响

2、秒送非标计费@盛贵超： 依赖评估@宋兹全[@许成楠(Coco)](timline://chat?appid=ee&topin=xuchengnan.1)依赖数据部分，需要通过数据评估后推测是否有影响[@张韦乐](timline://chat?appid=ee&topin=zhangweile)


</td></tr></table>

 


## 国补   

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

国补推荐服务


</td><td rowspan="1" colspan="1">

沈天义


</td><td rowspan="1" colspan="1">

无影响，本次无调整，需要联调


1. 与结算中台交互：[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


   1. 不识别切量标，切量后仅提供O2O销品和zyoTo标识（现状是供销品都提供，但是不识别b2c品信息）



1. 与购物车中台交互：[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)


   1. 识别切量标，切量后仅提供O2O销品和zyoTo标识（现状是供销品都提供）



1. 到手价[@刘梦欣](timline://chat?appid=ee&topin=liumengxin.17)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

方圆系统-以旧换新

 



</td><td rowspan="1" colspan="1">

齐霁、周蓓蓓


</td><td rowspan="1" colspan="1">

待办：工具是否识别xml信息[@周蓓蓓](timline://chat?appid=ee&topin=zhoubeibei10)


1. 与结算中台交互：[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


   1. 识别切量标，切量后仅提供O2O销品和zyoTo标识（现状是供销品都提供）



1. 与购物车中台交互：[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)


   1. 识别切量标，切量后仅提供O2O销品和zyoTo标识（现状是供销品都提供）



1. 到手价[@刘梦欣](timline://chat?appid=ee&topin=liumengxin.17)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

国补资格平台


</td><td rowspan="1" colspan="1">

齐霁、周蓓蓓


</td><td rowspan="1" colspan="1">


1. 与结算中台交互：[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


   1. 支付立减命中场景，查询参与国补活动时识别切量标，切量后仅提供O2O销品和zyO2O标识（现状是供销品都提供）



   1. 识别切量标后，国补订单xml的国补节点不写“supplySkuUuid”信息



1. 与国补订单核销系统交互：O2O销品[@胡媛](timline://chat?appid=ee&topin=huyuan1)


1. SN码交互不变，使用销品（链路：出库-国补资格平台-发票）[@任少伟](timline://chat?appid=ee&topin=renshaowei)[@杨光](timline://chat?appid=ee&topin=yangguang13)


</td><td rowspan="1" colspan="1">

目前交互场景如下：
1、结算页查询是否有国补活动，目前提供销品和供品，后续只提供销品
2、结算页提供标识别新功能业务-识别国补节点

3、方圆原来识别zyoto标，结算两个商品都提供了
4、按照商品标还是商品结构，待评估改造


</td></tr><tr><td rowspan="1" colspan="1">

国补订单核销

（只能线上验证）、出库、回传sn、撞库等


</td><td rowspan="1" colspan="1">

胡媛


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云



   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 关注原XML节点信息变化：“skuGovSubsidyList”节点不变，没有了“supplySkuUuid”信息从[@任少伟](timline://chat?appid=ee&topin=renshaowei)的表里关联、“saleSkuInfo（zyoto标识）”取主节点SKU上的标识[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)、“compositeMainSkuId”取主节点SKU


1. 基于新的xml信息级别内部系统逻辑做相应调整(按照普通单品方案处理）



   1. 与资格系统交互：使用O2O销品[@齐霁](timline://chat?appid=ee&topin=qiji)[@周蓓蓓](timline://chat?appid=ee&topin=zhoubeibei10)


   1. 与出库系统交互：参照一品多供，照片和出库都使用O2O销品[@任少伟](timline://chat?appid=ee&topin=renshaowei)


   1. 与OCS和售后、退款目前都是使用供品交互，都需要改成按O2O销品[@于渺(Yumi)](timline://chat?appid=ee&topin=yumiao.128)（数据表依赖）[@韩雨晴](timline://chat?appid=ee&topin=hanyuqing9)[@罗姗](timline://chat?appid=ee&topin=luoshan.23)


   1. 价保系统交互：使用O2O销品[@崔晋铭](timline://chat?appid=ee&topin=cuijinming1)


</td><td rowspan="1" colspan="1">

1、关注skuGovSubsidyList 、saleSkuInfo、compositeMainSkuId
2、需要供品和销品
3、新增标区分新老xml结构[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)
4、发票从国补拿sn(之前是O2O 品)[@杨光](timline://chat?appid=ee&topin=yangguang13)、照片@杨光[@胡媛](timline://chat?appid=ee&topin=huyuan1)、价保( 目前使用供品）、售后( 目前使用供品）、ocs( 目前使用供品）、退款出库（(目前使用供品）

 


 


 



</td></tr><tr><td rowspan="1" colspan="1">

3C业务系统（出库、拍照）


</td><td rowspan="1" colspan="1">

任少伟


</td><td rowspan="1" colspan="1">


1. 识别订单新增标识和信息记录节点变化，新结构标识@张宏云


   1. xml切量标识：与B2C品混合父单&amp;自营秒送O2O子单、纯自营秒送O2O品订单都有



   1. 一品多供识别标识以及节点商品信息



1. 基于新的xml信息级别内部系统逻辑做相应调整



   1. OFC调用撞库：目前是B2C供品，不变(国补系统内部转化成o2o销品)[@郑博瑞](timline://chat?appid=ee&topin=zhengborui3)[@任少伟](timline://chat?appid=ee&topin=renshaowei)


   1. 与订单核销系统交互：参照一品多供，拍照和出库都使用O2O销品[@胡媛](timline://chat?appid=ee&topin=huyuan1)


   1. 与发票交互：发票系统获取SN[@周蓓蓓](timline://chat?appid=ee&topin=zhoubeibei10)，订单+O2O查询接口[@杨光](timline://chat?appid=ee&topin=yangguang13)


      1. 发票名称：o2o销品[@杨光](timline://chat?appid=ee&topin=yangguang13)


      1. 其他发票信息（SN码、69码，规格型号）：目前是b2c销品改成主节点商品O2O销品[@杨光](timline://chat?appid=ee&topin=yangguang13)


   1. 与wms、DMS使用b2c品（有供取供无供取销）：3c业务系统适配后，下游系统无变化


       



</td><td rowspan="1" colspan="1">

1、新增标区分新老xml结构[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)
2、是否有影分身商品--无@王屾@刘佳
3、发票传备注：订单+O2O查询接口，徐凯@任少伟
4、依赖秒送仓一品多供项目：已上线@王屾

 


 


 



</td></tr></table>

## 客服

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

客服中台


</td><td rowspan="1" colspan="1">

产品：@逄群 运营@孙颖


</td><td rowspan="1" colspan="1">

无影响，需要联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

自助服务


</td><td rowspan="1" colspan="1">

产品：**@张炜佳(Ted)**
运营：@辛春@张慧


</td><td rowspan="1" colspan="1">


1. 依赖订单中间件需要适配：



   1. 新老订单结构识别



   1. 依赖订单中间件查询服务适配改造[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)[@隋佳琦(Jackey)](timline://chat?appid=ee&topin=suijiaqi.1)

（服务：com.jd.order.sdk.domain.vo.orderlist.OrderListInfo#attachedOrderWareInfos）


1. 订单中心依赖：订单中心适配无需调整[@隋佳琦(Jackey)](timline://chat?appid=ee&topin=suijiaqi.1)

 


 



</td><td rowspan="1" colspan="1">

1、不取订单xml
2、目前使用订单中心查询服务，取O2O销品信息---取得字段（com.jd.order.sdk.domain.vo.orderlist.OrderListInfo#attachedOrderWareInfos）：需要与[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)[@隋佳琦(Jackey)](timline://chat?appid=ee&topin=suijiaqi.1)确认
3、新老结构方式识别，建议订单中心适配
4、提需求联系运营：@辛春
5、c端订单查询需要中台适配查询O2O品


</td></tr><tr><td rowspan="1" colspan="1">

在线客服


</td><td rowspan="1" colspan="1">

产品：李艳明


</td><td rowspan="1" colspan="1">

无影响，需要联调


1. 依赖订单中间件需要适配



   1. 新老订单结构识别



   1. 依赖订单中心查询服务适配改造[@隋佳琦(Jackey)](timline://chat?appid=ee&topin=suijiaqi.1)


1. 对下游系统内部适配，下游系统无需调整



</td><td rowspan="1" colspan="1">

1、依赖订单列表-订单中台[@隋佳琦(Jackey)](timline://chat?appid=ee&topin=suijiaqi.1)，查询入参商品确认-O2O销品；
2、c端展示O2O销品，对客服下游系统（无人、小智、官方客服）同步O2O销品，不会调整


</td></tr><tr><td rowspan="1" colspan="1">

无人客服


</td><td rowspan="1" colspan="1">

产品：@李俊红@王波
运营：@诸清


</td><td rowspan="1" colspan="1">

无影响，依赖在线客服无改造适配，联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

客服工作台


</td><td rowspan="1" colspan="1">

产品：刘洋（804）
运营：@王丁可


</td><td rowspan="1" colspan="1">


1. 新老订单展示区分：新增标区分新老xml结构@张宏云


1. 需要基于新xml结构识别销售O2O 品、B2C品（供销分离场景：B2C品取B2C供品）进行展示，sendpay 1348，门店标识



</td><td rowspan="1" colspan="1">

1、现状：识别销售O2Osku进行展示，sendpay 1348，门店标识
2、新老订单展示区分：新增标区分新老xml结构@张宏云
3、历史订单会有客户咨询，老逻辑不下线
4、需要运营提需求@王丁可


</td></tr><tr><td rowspan="1" colspan="1">

平台路由


</td><td rowspan="1" colspan="1">

产品：刘雨帆
运营：@梁强


</td><td rowspan="1" colspan="1">


1. 识别了真自营订单类型，需要运营@梁强判断业务规则是否变化


1. 依赖订单中台确认图片中的商品@张宏云，O2O销品、B2C供品/B2C销品（服务：com.jd.order.sdk.domain.vo.RelationVo，attachedSkulnfoVos）


</td><td rowspan="1" colspan="1">

1、识别了真自营订单类型，需要运营@梁强判断业务规则是否变化
2、依赖订单中台确认图片中的商品@张宏云，O2O销品、B2C供品/销品？

[高亮块:目前取数]

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/q4GT4m5sgEvROF0UJPx7/link)
![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/kjDuBIxseStzLrOaCgJq/link)
 



</td></tr><tr><td rowspan="1" colspan="1">

赔付


</td><td rowspan="1" colspan="1">

产品：许丽梅
运营：@陈泽成(Colin)
业务：李禹泽、郑韩露


</td><td rowspan="1" colspan="1">


1. 新老订单展示区分：新增标区分新老xml结构，识别xml中信息@张宏云


1. 外部系统依赖



   1. 退款（提供：查询接口目前是B2C商品）：按O2O销品@罗姗


   1. 价保（被查询：现状入参O2O销品）：价保对外提供的是销品，没有变化@崔晋铭


   1. 赔付财务核算、损益 ：记录在B2C销品 @黄坤


      1. 对外提供的查询接口：目前是B2C销品，改成O2O销品



   1. 客服补单：需要与业务沟通，业务是否支持，明确下单门店/仓库--本次业务也不支持，但是需要与库存中台沟通，不做改造影响[@许丽梅](timline://chat?appid=ee&topin=xulimei7)

       



</td><td rowspan="1" colspan="1">

1、依赖xml和订单中台变化做改造
2、依赖退款@罗姗（提供：查询接口目前是B2C商品，需要确认是否变化）
3、价保（被查询：查询接口目前是O2O销品，需要确认是否变化）@崔晋铭，价保对外提供的是销品，没有变化
4、赔付财务核算、损益（记录在B2C销品）
5、库存@林银碧、通用下单@张宏云提供接口入参数商品：给用户补发商品，需要查询商品库存，目前使用B2C供品；一期没有支持补件，先评估改造；库存支持O2O销品和B2C销品查询
6、需要有切换识别标@林银碧


</td></tr></table>

 


## 风控

代办：1104与风控产研同学沟通影响范围

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

价格风控


</td><td rowspan="1" colspan="1">

产品：陈思瀚，业务：陈梦馨，业务@赵玉琼 


</td><td rowspan="1" colspan="1">

目前识别扩展节点的O2O品，需要调整


</td><td rowspan="1" colspan="1">

目前识别扩展节点的O2O品，需要调整


</td></tr><tr><td rowspan="1" colspan="1">

营销风控


</td><td rowspan="1" colspan="1">

张含，@陈方媛(Murphy) 


</td><td rowspan="1" colspan="1">

无影响，不涉及改造


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

售后风控​


</td><td rowspan="1" colspan="1">

梁利刚、王翔宇；产品：yangsu


</td><td rowspan="1" colspan="1">

订单：1348=1，子单


</td><td rowspan="1" colspan="1">

1、现状：关注O2O销品，数据源从xml取
2、xml切换过渡期需要识别标识
代办：运营@王翔宇与产品核实确认@杨粟


</td></tr><tr><td rowspan="1" colspan="1">

订单、交易风控


</td><td rowspan="1" colspan="1">

路圆梦、张保开、马彦哲；产品：翁家丽


</td><td rowspan="1" colspan="1">

无影响，需要联调测试


</td><td rowspan="1" colspan="1">

无影响，需要联调测试；@齐腾玲
1、需要通知用户配置商品（销品、供品），盘点业务运营动作
2、本系统已支持，需要结算页同步B2C品信息即可@张宏云


</td></tr><tr><td rowspan="1" colspan="1">

赔付风控


</td><td rowspan="1" colspan="1">

杨迪


</td><td rowspan="1" colspan="1">

无影响，不涉及改造


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## 数据

<table><tr><td rowspan="1" colspan="1">

**涉及系统/模块**


</td><td rowspan="1" colspan="1">

**产品负责人**


</td><td rowspan="1" colspan="1">

**需求内容**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

流量数据


</td><td rowspan="1" colspan="1">

石桃桃（产品）、孙文博（数据）


</td><td rowspan="1" colspan="1">

埋点不变，不涉及变化


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/RYnfDtYKMJmxbIxZOQVP/link)
 



</td></tr><tr><td rowspan="1" colspan="1">

流量数据（数据归因）


</td><td rowspan="1" colspan="1">

孙文博（数据）、袁荷鑫（产品）


</td><td rowspan="1" colspan="1">

依赖交易数据罗维一（产品）、孙尧

1、如果cydmark 不记录按一品多供方案支持，不涉及改动，如不是，则涉及调整

2、购物车中台发出的mq消息是否有变化，通过埋点上报曝光的信息[@李海利](timline://chat?appid=ee&topin=lihaili20)


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/RYnfDtYKMJmxbIxZOQVP/link)

</td></tr><tr><td rowspan="1" colspan="1">

搜推数据


</td><td rowspan="1" colspan="1">

张学敏、邓旺文（数据）


</td><td rowspan="1" colspan="1">

依赖交易数据罗维一（产品）、孙尧 gdm.gdm_jdr_sch_d04_trade_xml_ext_snapshot

**无需调整，需要验证数据**


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/XeCiGX3HK0nxkhaT9xEy/file/RYnfDtYKMJmxbIxZOQVP/link)

</td></tr><tr><td rowspan="1" colspan="1">

财务损益数据


</td><td rowspan="1" colspan="1">

张韦乐（产品）[@钱泽宇](timline://chat?appid=ee&topin=qianzeyu)[@赵晨阳](timline://chat?appid=ee&topin=zhaochenyang15)（数据）


</td><td rowspan="1" colspan="1">

无影响，需要联调

[@李永光](timline://chat?appid=ee&topin=liyongguang)提醒关注：销售统计下游、损益上游，已确认


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

线下数据


</td><td rowspan="1" colspan="1">

李晨曦


</td><td rowspan="1" colspan="1">

取b2c品和o2o品，需要改造，新xml识别标确定后改造


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

国补数据


</td><td rowspan="1" colspan="1">

王恩武


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

交易数据


</td><td rowspan="1" colspan="1">

罗维一（产品）、孙尧（数仓）


</td><td rowspan="1" colspan="1">

调整数据：
1、交易模型中的item_sku_id：现状记录的是B2C销品，新方案会改为记录O2O销品（同流量埋点侧的sku），并且现有的pf_sku_id上不再记录O2O销品信息
2、销品信息：现状记录在pf_sku_id，新方案item_sku_id（流量跟单逻辑如果有兼容这两个字段，本次应该不涉及调整）
3、供品信息：需要使用供品信息的重点关注！现状记录在item_sku_id，新方案会切到vender_sku_list，同之前的一品多供方案
4、gdm_jdr_sch_d04_trade_xml_ext_snapshot使用同上，item_sku_id新方案记录销品，供品信息从vender_sku_list获取

5、需要[@罗维一](timline://chat?appid=ee&topin=luoweiyi9)识别下业务相关的改动，比如采销，依赖损益（现状：销品）：无影响，数据仓已适配


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

库存供应链数据


</td><td rowspan="1" colspan="1">

彭伟


</td><td rowspan="1" colspan="1">

xml中门店获取节点变化，需要识别，需要取得具体节点

需要调整识别新xml结构信息


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

平生数据


</td><td rowspan="1" colspan="1">

吴磊


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

平台营销数据


</td><td rowspan="1" colspan="1">

产品：曾西、张琳


</td><td rowspan="1" colspan="1">

交易数据仓库已经适配，无需改造，联调测试


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

体验客服&amp;售后数据


</td><td rowspan="1" colspan="1">

杨鹏飞


</td><td rowspan="1" colspan="1">

无影响，需要联调


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

即时零售履约数据


</td><td rowspan="1" colspan="1">

李晨曦、 @程育琳


</td><td rowspan="1" colspan="1">

取b2c品和o2o品，需要改造，新xml识别标确定后改造


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

即时零售看板产品


</td><td rowspan="1" colspan="1">

李晨曦、韩志颖、左俊杰


</td><td rowspan="1" colspan="1">

xml中门店获取节点变化，需要识别，需要取得具体节点

1、需要调整识别新xml结构信息

2、取b2c品和o2o品，需要改造，新xml识别标确定后改造


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

# 相关文档


1. 项目文档


[自营秒送xml架构升级影响评估](https://joyspace.jd.com/sheets/uq86MNZUWuLwAc700TAt)


1. 项目梳理参照文档


[库存字段影响xml梳理](https://joyspace.jd.com/sheets/5yYvOGEo2btvyIJp9chE)

[CartXML数据现状梳理-指数](https://joyspace.jd.com/sheets/sn1dxCfElbTkIjd8m1kb)

[秒送仓关注XML信息](https://joyspace.jd.com/pages/rvCRZNdolD735PSWkBcE)

[秒送仓履约模式介绍](https://joyspace.jd.com/pages/CUD2eo73aXXrxZQBpwPk)
