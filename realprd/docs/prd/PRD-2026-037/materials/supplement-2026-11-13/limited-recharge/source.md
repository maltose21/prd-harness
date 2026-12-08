# 【PRD-已评待排】订单列表跳转超市卡限时充值

#### 需求背景


- 需求背景：订单列表展示品牌卡&amp;品类卡利益点，超市卡精细化前台展示文案



- BRD：[订单引导条×超市卡权益](https://joyspace.jd.com/pages/Gx5R04pswc7xisld1juU)


- 行云：[@张乃川](timline://chat?appid=ee&topin=zhangnaichuan1)

#### 系统交互


- 前端链路




- 后端链路：




- 订单列表前台展示方案


[高亮块:订单列表前台展示方案]

<table><tr><td rowspan="1" colspan="4">

**订单引导条推卡逻辑**

**推卡前提：当前订单内有商品可用品牌购物卡、品类卡才会推荐。**


</td><td rowspan="1" colspan="1">

**超市卡详细规则**

卡中台下发


</td></tr><tr><td rowspan="1" colspan="2">

**场景**


</td><td rowspan="1" colspan="1">

**推卡逻辑**


</td><td rowspan="1" colspan="1">

**文案**


</td><td rowspan="1" colspan="1">

**如命中超市卡，则规则为**


</td></tr><tr><td rowspan="2" colspan="1">

**品类卡有余额**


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



- **P1-如用户触发限时充任务**



  - **文案：恭喜您获得****充X赠Y****限时加磅优惠**


  - **按钮：去充值&gt;**



- P2-如有72H内新到账的本金or赠金，金额≥1元，且还未使用



  - 文案：您有X元超市卡新到账



  - 按钮：去使用&gt;



- P3-如用户是超市卡充值高价值用户或者小金库历史最高持仓金额分段≥1000元



  - 文案：超市存钱罐充值享3%赠金比例



  - 按钮：去充值&gt;



- P4-如账户中有超市卡余额



  - 文案：您有X元超市卡余额待使用



  - 按钮：去使用&gt;



</td></tr><tr><td rowspan="1" colspan="1">

多张品类卡有余额


</td><td rowspan="1" colspan="1">

优先推荐SKU所属事业部的品类购物卡，跳转至该品类购物卡充值页面。

如订单内商品跨事业部，推荐SKU归属事业部数量最多的品类卡。


</td><td rowspan="1" colspan="1">

文案：您的家装卡/图书卡/健康卡/~~超市卡~~余额还剩XX元。   

按钮：去使用 &gt;


</td></tr><tr><td rowspan="2" colspan="1">

 


**品类卡都无余额**


</td><td rowspan="1" colspan="1">

商家同时有品牌卡和品类卡


</td><td rowspan="1" colspan="1">

优先推荐优惠力度大的购物卡。


</td><td rowspan="1" colspan="1">

文案：品牌购物卡/家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

按钮：去充值 &gt;


</td></tr><tr><td rowspan="1" colspan="1">

商家无品牌购物卡充值活动，有单个品类卡


</td><td rowspan="1" colspan="1">

优先推荐品类购物卡，跳转至品类购物卡充值页面。


</td><td rowspan="1" colspan="1">

文案：家装卡/图书卡/健康卡/~~超市卡~~充XX送XX，随充随用。   

按钮：去充值 &gt;


</td><td rowspan="1" colspan="1">

【超市卡无余额】


- **P0-如用户触发限时充任务**



  - **文案：恭喜您获得****充X赠Y****限时加磅优惠**


  - **按钮：去充值&gt;**



- P1-如用户是超市卡充值高价值用户或者小金库历史最高持仓金额分段≥1000元



  - 文案：超市存钱罐充值享3%赠金比例



  - 按钮：去充值&gt;



- P2-如用户为商超L1用户且历史未充值超市卡



  - 文案：碰好运！点击抽至高50元超市卡



  - 按钮：去抽奖&gt;



- P3-如用户无余额



  - 文案：充X赠Y，先充再买更优惠



</td></tr></table>


- 涉及系统


<table><tr><td rowspan="1" colspan="1">

**平台**


</td><td rowspan="1" colspan="1">

**涉及内容**


</td><td rowspan="1" colspan="1">

**对接人**


</td><td rowspan="1" colspan="1">

**进度**


</td></tr><tr><td rowspan="1" colspan="1">

订单列表


</td><td rowspan="1" colspan="1">

前台展示，系统联调


</td><td rowspan="1" colspan="1">

[@叶阳(Young)](timline://chat?appid=ee&topin=yeyang.young)


</td><td rowspan="1" colspan="1">

配合联调


</td></tr><tr><td rowspan="1" colspan="1">

卡中台


</td><td rowspan="1" colspan="1">

调用超市限时加赠接口，排序文案


</td><td rowspan="1" colspan="1">

[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)


</td><td rowspan="1" colspan="1">

10.14版本推进


</td></tr><tr><td rowspan="1" colspan="1">

风控


</td><td rowspan="1" colspan="1">

限时加赠风控（已接入，联调）


</td><td rowspan="1" colspan="1">

[@李冠良](timline://chat?appid=ee&topin=liguanliang1)

[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5)


</td><td rowspan="1" colspan="1">

配合联调


</td></tr><tr><td rowspan="1" colspan="1">

激励


</td><td rowspan="1" colspan="1">

激励限时加赠接口（已接入）


</td><td rowspan="1" colspan="1">

[@苏佳雯](timline://chat?appid=ee&topin=sujiawen1)


</td><td rowspan="1" colspan="1">

配合联调


</td></tr></table>

#### 需求详情

<table><tr><td rowspan="2" colspan="1">

 


**需求详情**


</td><td rowspan="1" colspan="1">

**示意图**


</td><td rowspan="1" colspan="1">

**需求详情**


</td></tr><tr><td rowspan="1" colspan="1">

订单列表前台展示

![](https://apijoyspace.jd.com/v2/pages/2DBBzLgHCbOrOTW3YlwF/files/zSqJEhdMEujhbHIjmCnd/link)
水滴后端配置

![](https://apijoyspace.jd.com/v2/pages/2DBBzLgHCbOrOTW3YlwF/files/Z2ZqhKfgsz5alH2relOJ/link)

</td><td rowspan="1" colspan="1">


1. 超市卡侧链路：卡中台→超市卡→营销风控&amp;激励



   1. 超市先调用营销风控（同账户页营销风控）


      1. 命中风控返回空



      1. 未命中调用激励



   1. 超市再识别公域调用+参数拆分数据，匹配水滴固定公域项目id（模拟通天塔项目id）+激励活动id，查询激励活动档位



      1. 频控：用户已充值过同一活动顺延下个档位



      1. 活动有效性：激励/水滴活动有效，无效返回空


      1. 库存：无库存顺延下个档位，所有档位无库存，返回空



1. 配置项：新增**水滴固定公域项目id（模拟通天塔项目id）**


1. 超市侧提供接口给订单列表，支持查询（具体以研发实现为准[@任冲冲](timline://chat?appid=ee&topin=renchongchong.5)）


   1. 接口入参：PIN、公域渠道ID



   1. 接口出参：



      1. 返回空，则前台过滤该限时加赠场景，顺延下个优先级场景



      1. 返回超市卡限时加赠档位，本金金额&amp;赠金金额，拼接文案「充XX赠XX」给卡中台



   1. 若存在同一个用户下发多个充值档位，超市返回卡中台前台展示仅**第一个排序**的限时加赠档位（11.13新增）


   1. **上游接口性能QPS**：[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)待定


1. 异常场景：**超时阈值、熔断等场景，返回空**


1. 备注：超市侧[@张乃川](timline://chat?appid=ee&topin=zhangnaichuan1)给订单跳转链接：[https://pro.m.jd.com/mall/active/3KehY4eAj3D1iLzFB7p5pb68qXkT/index.html?babelChannel=ttt266&amp;forceCurrentView=1&amp;hideAnchorBottomTab=1&amp;showhead=no](https://pro.m.jd.com/mall/active/3KehY4eAj3D1iLzFB7p5pb68qXkT/index.html?babelChannel=ttt266&forceCurrentView=1&hideAnchorBottomTab=1&showhead=no)


</td></tr><tr><td rowspan="1" colspan="1">

**数据需求**


</td><td rowspan="1" colspan="2">

数据拆分：通过不同渠道的通天塔项目id拆分数据，业务拆分新的**渠道链接**给到对应公域


</td></tr><tr><td rowspan="1" colspan="1">

**客服报备**


</td><td rowspan="1" colspan="2">

新增场景从订单列表跳转超市卡账户页限时充值，**边界场景档位无库存导致内外档位不一致**[@张乃川](timline://chat?appid=ee&topin=zhangnaichuan1)


</td></tr><tr><td rowspan="1" colspan="1">

**涉及端**


</td><td rowspan="1" colspan="2">

APP端（ios、android、鸿蒙）


</td></tr></table>
