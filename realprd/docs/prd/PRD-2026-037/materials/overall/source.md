# 【BRD】订单列表页增加品牌卡&amp;品类卡

# 一、项目背景

基于零售日会卡业务的整体汇报，品牌购物卡&amp;品类购物卡需要持续拓展场景，提升提升充值GMV及集团整体资金沉淀。

![](https://apijoyspace.jd.com/v2/pages/kqgdHTbZBegSNDsn1u1M/file/41N4m82LTYbXcoPXClfC/link)
前置品牌购物卡&amp;品类卡已经上线结算页顺手充、商详权益中心、购物车等场景，接下来希望能上线订单列表页，页面示意如下（以下为品牌购物卡，品类购物卡类似）

![](https://apijoyspace.jd.com/v2/pages/kqgdHTbZBegSNDsn1u1M/file/47N61iJ0fl49C8TGFNy6/link)
 


# 二、项目价值

**测算逻辑：**

订单量：3000万页面曝光UV × 80%品类品牌订单可以引导充品牌卡品类卡 × 2%CTR × 1%CVR = 4800单。

订单金额：订单量 × 笔单价517元，日均GMV248万。

 


# 三、需求内容

<table><tr><td rowspan="1" colspan="5">

**订单列表页推卡逻辑**


</td></tr><tr><td rowspan="1" colspan="5">

**推卡前提：当前订单内有商品可用品牌购物卡、品类卡才会推荐。**


</td></tr><tr><td rowspan="1" colspan="3">

**场景**


</td><td rowspan="1" colspan="1">

**推卡逻辑**


</td><td rowspan="1" colspan="1">

**文案**


</td></tr><tr><td rowspan="9" colspan="1">

订单内只包含1个店铺的商品


</td><td rowspan="2" colspan="1">

品牌卡有余额

（品类卡不管有无余额）


</td><td rowspan="1" colspan="1">

单张品牌卡有余额


</td><td rowspan="1" colspan="1">

优先推荐品牌购物卡，跳转至品牌购物卡用卡页面。


</td><td rowspan="1" colspan="1">

文案：您的品牌购物卡余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

多张品牌卡有余额


</td><td rowspan="1" colspan="1">

优先推荐品牌购物卡，跳转至品牌购物卡列表页。（参考店铺会员中心资产页）


</td><td rowspan="1" colspan="1">

文案：您的品牌购物卡总余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="2" colspan="1">

品类卡有余额

（品牌卡无余额）


</td><td rowspan="1" colspan="1">

单张品类卡有余额


</td><td rowspan="1" colspan="1">

优先推荐品类购物卡，跳转至品类购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/超市卡余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

多张品类卡有余额


</td><td rowspan="1" colspan="1">

优先推荐SKU所属事业部的品类购物卡，跳转至该品类购物卡充值页面。

如订单内商品跨事业部，推荐SKU归属事业部数量最多的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/超市卡余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="5" colspan="1">

 


品牌卡品类卡都无余额


</td><td rowspan="1" colspan="1">

商家同时有品牌卡和品类卡


</td><td rowspan="1" colspan="1">

优先推荐优惠力度大的购物卡。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡/家装卡/图书卡/健康卡/超市卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

商家有单个品牌购物卡充值活动


</td><td rowspan="1" colspan="1">

优先推荐品牌购物卡，跳转至品牌购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

商家有多个品牌购物卡充值活动


</td><td rowspan="1" colspan="1">

优先推荐优惠力度大的品牌购物卡，跳转至品牌购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

商家无品牌购物卡充值活动，有单个品类卡


</td><td rowspan="1" colspan="1">

优先推荐品类购物卡，跳转至品类购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/超市卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

商家无品牌购物卡充值活动，有多个品类卡


</td><td rowspan="1" colspan="1">

优先推荐SKU所属事业部的品类购物卡，跳转至该品类购物卡充值页面。

如订单内商品跨事业部，推荐SKU归属事业部最多的品类卡。


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/超市卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="5" colspan="1">

订单内包含多个店铺的商品


</td><td rowspan="2" colspan="1">

品类卡无余额


</td><td rowspan="1" colspan="1">

订单内SKU归属1个事业部


</td><td rowspan="1" colspan="1">

优先推该事业部的品类卡。


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/超市卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

订单内SKU归属多个事业部


</td><td rowspan="1" colspan="1">

优先推荐SKU归属事业部最多的品类卡


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/超市卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="2" colspan="1">

多张品类卡都有余额


</td><td rowspan="1" colspan="1">

订单内SKU归属1个事业部


</td><td rowspan="1" colspan="1">

优先推该事业部的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/超市卡余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

订单内SKU归属多个事业部


</td><td rowspan="1" colspan="1">

推荐SKU归属事业部最多的品类卡


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/超市卡余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

只有1个品类卡有余额


</td><td rowspan="1" colspan="1">

—


</td><td rowspan="1" colspan="1">

优先推有余额的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/超市卡余额还剩XX元。   

按钮：去使用 &gt;


</td></tr></table>

附：订单列表页规范

![](https://apijoyspace.jd.com/v2/pages/kqgdHTbZBegSNDsn1u1M/file/deHrbGFJj6nrtxfFSgJJ/link)
 


辛苦大家下周内解决完所有待办，8月7日之前完成所有PRD评审，目标跟9.22版本上线。

 


1、超市卡和健康卡也提了接入顶部通栏，待决策接入顶部通栏还是引导条，多个活动在同一个点位做策略。[@张乃川](timline://chat?appid=ee&topin=zhangnaichuan1)[@白杨](timline://chat?appid=ee&topin=baiyang74)

2、品牌卡、家装卡、图书卡正常接人。[@张少华](timline://chat?appid=ee&topin=zhangshaohua8)[@赵立业](timline://chat?appid=ee&topin=zhaoliye3)[@潘加伟](timline://chat?appid=ee&topin=panjiawei14)

3、品牌卡、品类卡的最终推卡策略。[@张少华](timline://chat?appid=ee&topin=zhangshaohua8)

4、卡中台统一收口品类卡和品牌卡的露出策略。[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

5、订单列表页展示的文案由哪个系统返回。[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

6、订单列表页展示的跳转链接由卡中台下发。[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)

7、icon由卡中台下发，订单列表页帮忙设计5种icon：品牌卡、超市卡、健康卡、家装卡、图书卡。[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)[@叶阳(Young)](timline://chat?appid=ee&topin=yeyang.young)

8、有余额情况的文案做优化，周一上午12点之前提供不同场景的引导条文案及button文案，明确哪些文案需要标红。[@朱铭](timline://chat?appid=ee&topin=zhuming86)[@张少华](timline://chat?appid=ee&topin=zhangshaohua8)

（1）无余额：

品牌卡：京东品牌购物卡充XX送XX                  去充值&gt;

超市卡：京东超市卡充XX送XX                         去充值&gt;  

图书卡：京东图书卡充XX送XX                         去充值&gt;

健康卡：京东健康卡充XX送XX                         去充值&gt;

家装卡：京东家装卡充XX送XX                         去充值&gt;

（2）有余额

品牌卡：您的品牌购物卡有余额XX元             去使用&gt;

超市卡：您的超市卡有余额XX元                    去使用&gt;

图书卡：您的图书卡有余额XX元                    去使用&gt;

健康卡：您的健康卡有余额XX元                    去使用&gt;

家装卡：您的家装卡有余额XX元                    去使用&gt;

9、卡中台[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)做主产品。

![](https://apijoyspace.jd.com/v2/pages/kqgdHTbZBegSNDsn1u1M/file/dqav7LyU7WiT15gUnJWz/link)