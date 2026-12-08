# 搜索&amp;店铺购物卡新增触点需求BPRD

# **一、业务背景**

购物卡是依托 E 卡底层架构为商家打造的储值营销工具。用户通过充值即可获取赠金优惠，该模式直接对标淘宝购物金，旨在助力商家提升复购率与交易总额（GMV），同时为集团沉淀资金。目前，淘宝购物金已占据店铺交易额的 30%，其面向消费者的触点建设十分完善；相比之下，京东品牌购物卡在消费者触点方面存在显著短板，这不仅削弱了商家的转化效果与投入意愿，也影响了充值用户的消费决策与整体体验。

<table><tr><td rowspan="1" colspan="4">

购物卡


</td></tr><tr><td rowspan="1" colspan="1">

分类


</td><td rowspan="1" colspan="1">

品牌购物卡


</td><td rowspan="1" colspan="1">

品类购物卡


</td><td rowspan="1" colspan="1">

E卡


</td></tr><tr><td rowspan="1" colspan="1">

产品形态


</td><td rowspan="1" colspan="1">

品牌/店铺独立创建的购物卡

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/gitVAMoS8caRCC0cTHYY/link)

</td><td rowspan="1" colspan="1">

事业部维度购物卡，包括超市卡、健康卡、图书卡、家装卡等

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/JVoj7wEhC0yhLhYcbLKc/link)

</td><td rowspan="1" colspan="1">

京东官方发行单用途全品类预付卡

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/o41WORusXq2vAhLD8zxK/link)

</td></tr><tr><td rowspan="1" colspan="1">

覆盖范围


</td><td rowspan="1" colspan="1">

产品2025年12月上线，已覆盖4000+头部商家，商家规模快速增长

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/lNunzc9FadHY3qzr0a1T/link)

</td><td rowspan="1" colspan="1">

超市卡：大商超自营商品

健康卡：京东健康自营+部分POP商品

图书卡：图书自营+部分POP商品

家装卡：家部自营


</td><td rowspan="1" colspan="1">

京东自营+16000家POP店铺


</td></tr><tr><td rowspan="1" colspan="1">

用户规模


</td><td rowspan="1" colspan="1">

370w


</td><td rowspan="1" colspan="1">

超市卡：1000w+

健康卡：70w

图书卡：20w

家装卡：1w


</td><td rowspan="1" colspan="1">

2000W


</td></tr><tr><td rowspan="1" colspan="1">

数据效果


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/DL0skMuFXVG3mmuMo8mW/link)

</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/JbLgLjgtUllrRmNRgwgr/link)

</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/pPAtFGw73FnMgCl1rN4P/link)

</td></tr></table>

 


# **二、需求收益**

新增品牌购物卡触点，提高店铺购物卡充值规模，并帮助店铺提升核销率，预计总收益20亿/年。


- 充值规模增加=预估年充值规模*新触点带动的增长点=100*15%=15亿；



- 核销率提升=预估年充值规模*核销率提升点=100*5%=5亿。


 


# **三、需求内容**

<table><tr><td rowspan="1" colspan="1">

**序号**


</td><td rowspan="1" colspan="1">

**资源位**


</td><td rowspan="1" colspan="1">

**需求描述及示意图**


</td><td rowspan="1" colspan="1">

**展示规则**


</td><td rowspan="1" colspan="1">

**涉及模块**


</td><td rowspan="1" colspan="1">

**排期**


</td></tr><tr><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

**搜后-商卡-店招**

 



</td><td rowspan="1" colspan="1">

商卡的店铺名称前展示有余额的品牌购物卡余额

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/jKg51b9pSHcwAFdK8B5E/link)

</td><td rowspan="1" colspan="1">

展示文案：购物卡余额￥xx。不需要跳转

展示规则：


1. 批量by【cpin+skuid+商家id（venderid）】查询可用的品牌购物卡余额：


   1. step1：查询sku可用卡（可能多张，品牌卡或品牌会员卡）且有余额



      1. 仅品牌购物卡（时尚）



      1. 创建人是商家（采销端不计算）



      1. 当前cpin针对对应卡有余额（本金+赠金）



   1. step2：多张卡中，选择创建人是当前搜索列表的商家id，（也可能有多张，品牌卡或品牌会员卡）



      1. 用展示列表的**商家id**，匹配step1中查询到的卡的创建人对应的**商家id**，保留当前列表展示的商家id创建的卡


   1. step3：存在多张当前商家id创建的卡，优先展示余额多的1张卡



      1. 如果余额相同，则取卡ID小的1张卡（兜底）



1. 购物卡余额不展示小数点。



1. 非品牌购物卡类型不展示。没有余额的购物卡不展示。



1. 不需要判断当前卡的充赠活动状态，即有余额但没有进行中的充赠活动也可正常展示。



1. 本期“购物卡余额￥xx”不需要跳转。



</td><td rowspan="1" colspan="1">

搜索[@金洋(Ocean)](timline://chat?appid=ee&topin=jinyang.51)

阿波罗[@张一飞](timline://chat?appid=ee&topin=zhangyifei74)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

 



</td><td rowspan="1" colspan="1">

性能问题


</td></tr><tr><td rowspan="1" colspan="1">

2


</td><td rowspan="1" colspan="1">

**搜后-店铺-店招**


</td><td rowspan="1" colspan="1">

店铺卡的店铺名称下展示有余额的品牌购物卡余额。

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/puEg1uxSY9PIi8IuhGle/link)

</td><td rowspan="1" colspan="1">

展示文案：购物卡余额￥xx。不需要跳转

展示规则：


1. 批量by【cpin+商家id（venderid）】查询C用户针对当前商家创建的有余额的品牌购物卡：


   1. step1：查询C用户在当前商家id创建的品牌购物卡下有余额可能多张（品牌卡或品牌会员卡）



      1. 仅品牌购物卡（时尚）



      1. 创建人是商家（采销端不计算）



      1. 当前cpin针对对应卡有余额（本金+赠金）



   1. step2：存在多张当前商家id创建的卡，优先展示余额多的1张卡



      1. 如果余额相同，则取卡ID小的1张卡（兜底）



1. 购物卡余额不展示小数点。



1. 非品牌购物卡类型不展示。没有余额的购物卡不展示。



1. 不需要判断当前卡的充赠活动状态，即有余额没有进行中的充赠活动也正常展示。



1. 本期“购物卡余额￥xx”不需要跳转



</td><td rowspan="1" colspan="1">

搜索[@金洋(Ocean)](timline://chat?appid=ee&topin=jinyang.51)

阿波罗[@张一飞](timline://chat?appid=ee&topin=zhangyifei74)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

3


</td><td rowspan="1" colspan="1">

**搜后-商卡-商卡标签**

 



</td><td rowspan="1" colspan="1">

展示有余额的可用品类卡：

超市卡、家装卡、图书卡、健康卡、E卡

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/czuvUGlwpwhH8mTN3V6W/link)

</td><td rowspan="1" colspan="1">

一、展示文案：可用XX卡。不需要跳转

包括：可用超市卡、可用健康卡、可用图书卡、可用家装卡、可用E卡

二、展示规则：


1. 批量by【cpin+skuid】查询可用的有余额的品类卡：


   1. step1：查询sku可用卡，可能多品类卡张 _（如一个sku同时可用E卡、超市卡、图书卡）_ 


      1. 卡范围：超市卡、家装卡、图书卡、健康卡、E卡



      1. 当前cpin针对该卡有余额



   1. step2：多张卡都有余额情况：



      1. **品类卡PK，通过****固定优先级****顺序（****图书卡&gt;家装卡&gt;健康卡&gt;超市卡&gt;E卡****），选择1张品类卡**（follow商详可再享）。此外，每张卡需要过滤最低余额。


    - 超市卡余额≥0.5元



    - 家装卡余额≥10元



    - 图书卡余额≥1元



    - 健康卡余额≥1元



    - E卡余额≥0.5元----目前研发反馈差不多到E卡余额

> 业务前置规则补充：SKU适用多张品类卡的，按照sku原本归属事业部优先露出事业部品类卡，涉及超市卡跟家装卡重叠、超市卡跟健康卡重叠。


> 即：超市卡与家装卡和健康卡重叠的，优先推家装卡和健康卡，因为家装卡和健康卡不会包超市的商品，只有超市卡包家部和健康的商品。


> 此处解决品类卡商品范围冲突问题，主要为超市卡与其他卡冲突场景，如


> 超市卡 VS 图书卡，推图书卡；    


> 超市卡 VS 家装卡，推家装卡；     


> 超市卡 VS 健康卡，推健康卡；



1. 没有余额的卡不展示。



1. 不需要判断当前卡的充赠活动状态，即有余额没有进行中的充赠活动也正常展示。



1. 本期“可用XX卡”不需要跳转



</td><td rowspan="1" colspan="1">

搜推前端[@杨婧可](timline://chat?appid=ee&topin=yangjingke1)

阿波罗[@张一飞](timline://chat?appid=ee&topin=zhangyifei74)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**4**


</td><td rowspan="1" colspan="1">

**店铺-吸底条**

（首页、商卡页）


</td><td rowspan="1" colspan="1">

当前店铺创建的品牌购物卡：

有余额、无余额且有活动，均展示

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/izjHOTaups6mPlzJ33aL/link)

</td><td rowspan="1" colspan="1">

一、展示文案

1、有余额用户：购物卡余额XX。跳转至店铺商卡页。

2、无余额用户且有活动：购物卡充XX赠XX，可叠加优惠。当前页展示充值半弹层。

二、展示规则：


1. 单个by【cpin+商家id（venderid）】查询用户有余额的品牌购物卡：


   1. step1：查询C用户在当前商家创建的品牌购物卡中，是否存在有余额的1张品牌购物卡，可能多张（品牌卡或品牌会员卡）



      1. 仅品牌购物卡（时尚）



      1. 创建人是商家（采销端不计算）



      1. 当前cpin有余额



         1. 有余额的多张卡中，优先展示余额多的1张卡



            1. 余额如果相同，兜底取卡ID小的1张卡



   1. step2：查询C用户在当前商家创建的品牌购物卡中，均无余额，则



      1. 优先展示商家创建的卡中有活动的卡



         1. 如果都有活动，则优先展示非品牌会员购物卡，



            1. 文案：购物卡充XX赠XX，可叠加优惠，档位推荐最低档位。点击跳转到店铺首页



         1. 如果都没有活动，则不推



1. 有余额情况，跳转至店铺商卡页，查搜推过滤当前卡且当前店铺的商品。[@张铮(Zach)](timline://chat?appid=ee&topin=zhangzheng285)[@伊木然·吾麦尔江(Arnold)](timline://chat?appid=ee&topin=yimuranwumaierjiang.1)


1. 无余额有活动情况，打开当前店铺页内的充值半弹层[@刘畅](timline://chat?appid=ee&topin=liuchang196)


</td><td rowspan="1" colspan="1">

店铺[@张铮(Zach)](timline://chat?appid=ee&topin=zhangzheng285)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

搜索

[@伊木然·吾麦尔江(Arnold)](timline://chat?appid=ee&topin=yimuranwumaierjiang.1)

品牌卡充值半弹层[@刘畅](timline://chat?appid=ee&topin=liuchang196)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

暂缓


</td><td rowspan="1" colspan="1">

**搜后-筛选-筛选标签**

（需商卡标签上线后）

 



</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/xrpwVRM0hnDcmbbdHzUL/link)

</td><td rowspan="1" colspan="1">

一、展示文案：可用XX卡

包括：可用超市卡、可用健康卡、可用图书卡、可用家装卡、可用E卡

二、展示规则：

1、针对有余额的用户展示对应筛选标签。

2、根据用户搜索词归属展示对应标签。


- 如搜索词可定位到具体类目，则展示对应类目的购物卡。


举例：当用户搜索‘牛奶’且拥有超市卡余额≥0.5元时，搜索结果页将展示‘可用超市卡’标签，点击后可筛选出所有可用超市卡购买的商品。”


- 如搜索词可定位到具体品牌，则展示对应品牌的购物卡。



- 如搜索词对应的类目及品牌没相应品牌卡或品类卡，则展示E卡。


三、筛选规则：

点击可用XX卡后，筛选展示出对应卡片的可用商品。


</td><td rowspan="1" colspan="1">

搜索[@杨海容（Natty）](timline://chat?appid=ee&topin=yanghairong7)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

5


</td><td rowspan="1" colspan="1">

**商详-店铺卡片**


</td><td rowspan="1" colspan="1">

当前店铺创建的品牌购物卡：

有余额、无余额且有活动，均展示

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/xD6C3uBDPNSQ8bFGNLj3/link)

</td><td rowspan="1" colspan="1">

一、展示文案

1、有余额用户：购物卡余额XX。跳转至店铺首页

2、无余额用户且有活动：购物卡充XX赠XX，可叠加优惠。跳转至店铺首页

二、展示规则：


1. 单个by【cpin+商家id（venderid）】查询用户有余额的品牌购物卡：


   1. step1：查询C用户在当前商家创建的品牌购物卡中，是否存在有余额的1张品牌购物卡，可能多张（品牌卡或品牌会员卡）



      1. 仅品牌购物卡（时尚）



      1. 创建人是商家（采销端不计算）



      1. 当前cpin针对对应卡有余额（本金+赠金）



         1. 有余额的多张卡中，优先展示余额多的1张卡



            1. 如果余额相同，则取卡ID小的1张卡



   1. step2：查询C用户在当前商家创建的品牌购物卡中，均无余额，则



      1. 优先展示商家创建的卡中有进行中活动的卡，



         1. 如果都有活动，则优先展示非品牌会员购物卡，



            1. 文案：购物卡充XX赠XX，可叠加优惠，档位推荐最低档位。点击跳转到店铺首页



         1. 如果都没有活动，则不推。



1. 有余额的情况，不需要判断当前卡的充赠活动状态，即有余额没有进行中的充赠活动也正常展示；



1. 无余额情况，需要判断当前卡的充赠活动状态，有进行中的活动才展示。



</td><td rowspan="1" colspan="1">

店铺[@曾奕](timline://chat?appid=ee&topin=zengyi.55)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**6**


</td><td rowspan="1" colspan="1">

**推荐-mini商详**


</td><td rowspan="1" colspan="1">

当前sku可用且当前店铺创建的品牌购物卡：

有余额、无余额且有活动，均展示

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/haprOSbvrDsHuatmJkmG/link)

</td><td rowspan="1" colspan="1">

一、展示文案

1、有余额用户：购物卡余额XX。跳转至店铺首页

2、无余额用户且有活动：购物卡充XX赠XX，可叠加优惠。跳转至店铺首页

二、展示规则：


1. 批量by【cpin+skuid+商家id（venderid）】查询，是否存在可用的有余额的品牌购物卡：


   1. step1：查询sku可用卡，可能多张（品牌卡或品牌会员卡）



      1. 仅品牌购物卡（时尚）



      1. 创建人是商家（采销端不计算）



      1. 当前cpin针对对应卡有余额（本金+赠金）



   1. step2：多张卡中，选择创建人是当前搜索列表的商家id，（也可能有多张，品牌卡或品牌会员卡）



      1. 用展示列表的**商家id**，匹配step1中查询到的卡的创建人对应的**商家id**，保留当前列表展示的商家id创建的卡


   1. step3：存在多张当前商家id创建的卡，优先展示余额多的1张卡



      1. 如果余额相同，则取卡ID小的1张卡（兜底）



   1. step4：当前C用户在当前商家的可用卡下都没有余额，则



      1. 优先展示当前列表的商家id创建的卡中有进行中活动的1张卡，



         1. 如果都有活动，则优先展示非品牌会员购物卡，



            1. 文案：购物卡充XX赠XX，可叠加优惠，档位推荐最低档位。点击跳转到店铺首页



         1. 如果都没有活动，则不推



</td><td rowspan="1" colspan="1">

读离线表，然后跟阿波罗系统交互，实时校验

店铺[@宋小勇](timline://chat?appid=ee&topin=songxiaoyong.666)

阿波罗[@张一飞](timline://chat?appid=ee&topin=zhangyifei74)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

 


 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**7**


</td><td rowspan="1" colspan="1">

**推荐-商卡**


</td><td rowspan="1" colspan="1">

当前sku可用且当前店铺创建的品牌购物卡：

有余额、无余额且有活动，均展示

![](https://apijoyspace.jd.com/v2/pages/8Ga0XWYtlOvlusIE4Vbq/file/Nm0CMQtWchcuUPNpijzi/link)

</td><td rowspan="1" colspan="1">

一、展示文案

1、有余额用户：购物卡余额XX。跳转至店铺首页

2、无余额用户且有活动：购物卡充XX赠XX，可叠加优惠。跳转至店铺首页

二、展示规则：


1. 批量by【cpin+skuid+商家id（venderid）】查询，是否存在可用的有余额的品牌购物卡：


   1. step1：查询sku可用卡，可能多张（品牌卡或品牌会员卡）



      1. 仅品牌购物卡（时尚）



      1. 创建人是商家（采销端不计算）



      1. 当前cpin针对对应卡有余额（本金+赠金）



   1. step2：多张卡中，选择创建人是当前搜索列表的商家id，（也可能有多张，品牌卡或品牌会员卡）



      1. 用展示列表的**商家id**，匹配step1中查询到的卡的创建人对应的**商家id**，保留当前列表展示的商家id创建的卡


   1. step3：存在多张当前商家id创建的卡，优先展示余额多的1张卡



      1. 如果余额相同，则取卡ID小的1张卡（兜底）



   1. step4：当前C用户在当前商家的可用卡下都没有余额，则



      1. 优先展示当前列表的商家id创建的卡中有进行中活动的1张卡，



         1. 如果都有活动，则优先展示非品牌会员购物卡，



            1. 文案：购物卡充XX赠XX，可叠加优惠，档位推荐最低档位。点击跳转到店铺首页



         1. 如果都没有活动，则不推



</td><td rowspan="1" colspan="1">

读离线表，然后跟阿波罗系统交互，实时校验

店铺[@宋小勇](timline://chat?appid=ee&topin=songxiaoyong.666)

阿波罗[@张一飞](timline://chat?appid=ee&topin=zhangyifei74)

卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

 



</td><td rowspan="1" colspan="1">

 



</td></tr></table>
