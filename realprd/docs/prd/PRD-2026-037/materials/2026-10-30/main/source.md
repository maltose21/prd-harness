# 订单引导条×超市卡权益

购物卡整体策略：[【BRD】订单列表页增加品牌卡&amp;品类卡](https://joyspace.jd.com/pages/kqgdHTbZBegSNDsn1u1M)

跳转链接：[https://pro.m.jd.com/mall/active/3KehY4eAj3D1iLzFB7p5pb68qXkT/index.html?babelChannel=ttt266&amp;forceCurrentView=1&amp;hideAnchorBottomTab=1&amp;showhead=no](https://pro.m.jd.com/mall/active/3KehY4eAj3D1iLzFB7p5pb68qXkT/index.html?babelChannel=ttt266&forceCurrentView=1&hideAnchorBottomTab=1&showhead=no)

超市卡背景色：00BB80

![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/nixYMOSb7G4QuPVbW5Yx/link)
示意图： 


<table><tr><td rowspan="1" colspan="5">

**订单引导条推卡逻辑**


</td><td rowspan="1" colspan="1">

**超市卡详细规则**

卡中台下发


</td></tr><tr><td rowspan="1" colspan="5">

**推卡前提：当前订单内有商品可用品牌购物卡、品类卡才会推荐。**


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="3">

**场景**


</td><td rowspan="1" colspan="1">

**推卡逻辑**


</td><td rowspan="1" colspan="1">

**文案**


</td><td rowspan="1" colspan="1">

**如命中超市卡，则规则为**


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


</td><td rowspan="1" colspan="1">

/


</td></tr><tr><td rowspan="1" colspan="1">

多张品牌卡有余额


</td><td rowspan="1" colspan="1">

优先推荐品牌购物卡，跳转至品牌购物卡列表页。（参考店铺会员中心资产页）


</td><td rowspan="1" colspan="1">

文案：您的品牌购物卡总余额还剩XX元。   

按钮：去使用 &gt;


</td><td rowspan="1" colspan="1">

/


</td></tr><tr><td rowspan="2" colspan="1">

品类卡有余额

（品牌卡无余额）


</td><td rowspan="1" colspan="1">

单张品类卡有余额


</td><td rowspan="1" colspan="1">

优先推荐品类购物卡，跳转至品类购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/~~超市卡~~余额还剩XX元。   

按钮：去使用 &gt;


</td><td rowspan="3" colspan="1">

【超市卡有余额】


- P0-如有48H内即将过期的赠金，且金额≥1元



  - 文案：您有X元超市卡赠金即将到期


  - 按钮：去使用&gt;



  - 示意图：


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/nixYMOSb7G4QuPVbW5Yx/link)

- P1-如用户触发限时充任务



  - 文案：恭喜您获得充X赠Y限时加磅优惠


  - 按钮：去充值&gt;



  - +限量说明


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/zSqJEhdMEujhbHIjmCnd/link)

- P2-如有72H内新到账的本金or赠金，金额≥1元，且还未使用



  - 文案：您有X元超市卡新到账


  - 按钮：去使用&gt;


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/rdlDgoLjBxg3J4sbhoQa/link)

- P3-如用户是超市卡充值高价值用户或者小金库历史最高持仓金额分段≥1000元



  - 文案：超市存钱罐充值享3%赠金比例


  - 按钮：去充值&gt;


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/t7b0PH0XlRfjVB9VBTrx/link)

- P4-如账户中有超市卡余额



  - 文案：您有X元超市卡余额待使用


  - 按钮：去使用&gt;


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/gEuetzVshSWKHgEWkRFx/link)

</td></tr><tr><td rowspan="1" colspan="1">

多张品类卡有余额


</td><td rowspan="1" colspan="1">

优先推荐SKU所属事业部的品类购物卡，跳转至该品类购物卡充值页面。

如订单内商品跨事业部，推荐SKU归属事业部数量最多的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/~~超市卡~~余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="5" colspan="1">

 


品牌卡品类卡都无余额


</td><td rowspan="1" colspan="1">

商家同时有品牌卡和品类卡


</td><td rowspan="1" colspan="1">

优先推荐优惠力度大的购物卡。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡/家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

商家有单个品牌购物卡充值活动


</td><td rowspan="1" colspan="1">

优先推荐品牌购物卡，跳转至品牌购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td><td rowspan="1" colspan="1">

/


</td></tr><tr><td rowspan="1" colspan="1">

商家有多个品牌购物卡充值活动


</td><td rowspan="1" colspan="1">

优先推荐优惠力度大的品牌购物卡，跳转至品牌购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡充XX送XX，随充随用。   

按钮：去充值 &gt;


</td><td rowspan="1" colspan="1">

/


</td></tr><tr><td rowspan="1" colspan="1">

商家无品牌购物卡充值活动，有单个品类卡


</td><td rowspan="1" colspan="1">

优先推荐品类购物卡，跳转至品类购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

按钮：去充值 &gt;


</td><td rowspan="4" colspan="1">

【超市卡无余额】


- P0-如用户触发限时充任务



  - 文案：恭喜您获得充X赠Y限时加磅优惠


  - 按钮：去充值&gt;


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/zSqJEhdMEujhbHIjmCnd/link)

- P1-如用户是超市卡充值高价值用户或者小金库历史最高持仓金额分段≥1000元



  - 文案：超市存钱罐充值享3%赠金比例


  - 按钮：去充值&gt;


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/t7b0PH0XlRfjVB9VBTrx/link)

- P2-如用户为商超L1用户且历史未充值超市卡



  - 文案：碰好运！点击抽至高50元超市卡


  - 按钮：去抽奖&gt;


![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/9EuXp4UhZJaQAMKU3zNX/link)

- P3-如用户无余额



  - 文案：充X赠Y，先充再买更优惠

![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/zO1RIj7TpfJ8qZ77QJgI/link)

</td></tr><tr><td rowspan="1" colspan="1">

商家无品牌购物卡充值活动，有多个品类卡


</td><td rowspan="1" colspan="1">

优先推荐SKU所属事业部的品类购物卡，跳转至该品类购物卡充值页面。

如订单内商品跨事业部，推荐SKU归属事业部最多的品类卡。


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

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

文案：家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

订单内SKU归属多个事业部


</td><td rowspan="1" colspan="1">

优先推荐SKU归属事业部最多的品类卡


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="2" colspan="1">

多张品类卡都有余额


</td><td rowspan="1" colspan="1">

订单内SKU归属1个事业部


</td><td rowspan="1" colspan="1">

优先推该事业部的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/~~超市卡~~余额还剩XX元。   

按钮：去使用 &gt;


</td><td rowspan="3" colspan="1">

同上【超市卡有余额】的策略

 



</td></tr><tr><td rowspan="1" colspan="1">

订单内SKU归属多个事业部


</td><td rowspan="1" colspan="1">

推荐SKU归属事业部最多的品类卡


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/~~超市卡~~余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

只有1个品类卡有余额


</td><td rowspan="1" colspan="1">

—


</td><td rowspan="1" colspan="1">

优先推有余额的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/~~超市卡~~余额还剩XX元。   

按钮：去使用 &gt;


</td></tr></table>

附：订单列表页规范

![](https://apijoyspace.jd.com/v2/pages/Gx5R04pswc7xisld1juU/file/deHrbGFJj6nrtxfFSgJJ/link)
 


购物卡[@朱铭](timline://chat?appid=ee&topin=zhuming86)前台配置化实现，看卡中台和挽单中台节奏。根据relay确认文案（仅支持1个地方标红，比如充X得Y，只有一个数可以标红）。拆开提需求

 


 


激励后返[@苏佳雯](timline://chat?appid=ee&topin=sujiawen1)

（抽免单）

（超市卡消费挑战赛）

 


 


历史订单通栏需求整合进来：[【BRD】超市卡订单列表顶部通栏接入](https://joyspace.jd.com/pages/67LyDUSCi3VmaqS7DHok)

 

