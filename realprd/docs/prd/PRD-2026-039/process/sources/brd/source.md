# 【激励】超市卡默认活动新增支持{科技红包}奖品

**文档操作历史**

<table><tr><td rowspan="1" colspan="1">

**版本**


</td><td rowspan="1" colspan="1">

**内容**


</td><td rowspan="1" colspan="1">

**作者**


</td><td rowspan="1" colspan="1">

**日期**


</td></tr><tr><td rowspan="1" colspan="1">

V1.0


</td><td rowspan="1" colspan="1">

新建


</td><td rowspan="1" colspan="1">

苏佳雯


</td><td rowspan="1" colspan="1">

2026/11/12


</td></tr></table>

# **1. 概述**

## **1.1 需求背景（必填）**

> 现状：**【特殊活动类型】=通天塔/超市卡频道页 可以支持科技红包**


> 本期需支持：**【特殊活动类型】=默认活动**


 
**2.业务方**

京东零售-大商超事业部-营销运营部

 


 


## **1.2 业务目标（必填）**

**1.业务体量**

--

**2.期望上线时间**

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/O3UKlhDdm9Bu9mpwHTfU/link)
**3.重要性及优先级**

 _A级项目_ 

 


## **1.3 预期收益ROI（必填）**

 


## **1.4 运营计划（选填）**

--

 


## **1.4 项目上线节奏**

商超1201版本

 


 


# **2.涉及范围（前台产品必填）**

激励、超市卡前台频道页、礼品卡

 


# **3.产品功能**

## **3.1 产品用户（选填）**

<table><tr><td rowspan="1" colspan="1">

**用户角色**


</td><td rowspan="1" colspan="1">

**使用能力**


</td></tr><tr><td rowspan="1" colspan="1">

运营


</td><td rowspan="1" colspan="1">

可在激励后台进行档位的增删改设置，为活动中档位的创建提供前提


</td></tr><tr><td rowspan="1" colspan="1">

采销


</td><td rowspan="1" colspan="1">

可在激励后台针对不同人群设置不同档位


</td></tr><tr><td rowspan="1" colspan="1">

用户


</td><td rowspan="1" colspan="1">

不同用户可在超市卡频道页、通天塔活动入口等看到个人能参加的不同充值送赠金/赠品活动


</td></tr></table>

## **3.2 流程图**

### 3.2.1 业务流程图

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/XT9e5VId8pMQXte5vPqc/link)
 


### 3.2.2. B端流程（不变）


 


### 3.2.3 系统流程图（不变）



- 储值卡数据结构



 


 


## **3.3 涉及相关系统（如有则必填）**

<table><tr><td rowspan="1" colspan="1">

**涉及系统**


</td><td rowspan="1" colspan="1">

**需求（或支持）内容**


</td><td rowspan="1" colspan="1">

**涉及系统对接人**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

激励平台


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

[@苏佳雯](timline://chat?appid=ee&topin=sujiawen1)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

红包


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

[@苏佳雯](timline://chat?appid=ee&topin=sujiawen1)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

售后


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

礼品卡系统


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

商超服务端


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

[@陶颖](timline://chat?appid=ee&topin=taoying22)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

科技支付准入


</td><td rowspan="1" colspan="1">


1. 提供准入接口



</td><td rowspan="1" colspan="1">

[@林胜杰](timline://chat?appid=ee&topin=linshengjie1)


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

科技后返系统


</td><td rowspan="1" colspan="1">


1. 提供科技发奖mq



</td><td rowspan="1" colspan="1">

[@范炜](timline://chat?appid=ee&topin=fanwei26)


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## **3.4 功能列表（必填）**

<table><tr><td rowspan="1" colspan="1">

**产品功能**


</td><td rowspan="1" colspan="1">

**功能简述**


</td><td rowspan="1" colspan="1">

**相关系统**


</td></tr><tr><td rowspan="1" colspan="1">

活动创建与审批


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

红包


</td></tr><tr><td rowspan="1" colspan="1">

活动展示


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

售后、礼品卡、红包


</td></tr><tr><td rowspan="1" colspan="1">

奖品预占与回滚


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

商超服务端、礼品卡系统


</td></tr><tr><td rowspan="1" colspan="1">

奖品发放


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

礼品卡、红包


</td></tr><tr><td rowspan="1" colspan="1">

逆向流程


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

礼品卡、红包、聚宝盆


</td></tr></table>

## **3.5 子功能描述（必填）**

### **3.5.1. 充值返活动设置**

#### 3.5.1.1. 活动新建&amp;审批


1. 需求描述：激励端支持新增设置【**科技赠金**】奖品

<table><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

**原型**


</td><td rowspan="1" colspan="1">

**需求详述**


</td></tr><tr><td rowspan="2" colspan="1">

后台活动创建


</td><td rowspan="1" colspan="1">

**后台活动创建**

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/jwoigTvofkkyFVRGKaNR/link)

</td><td rowspan="1" colspan="1">


1. 涉及玩法：超市卡充值返卡



1. **针对【特殊活动类型】=****《11.11新增》默认活动****，在设置档位奖品的时候，可以支持新增额外的奖品类型：科技赠金（支持到小数点后2位）**


   1. **《11.11新增》针对于奖品类型=科技赠金**



      1. 是否是必赠奖品：默认选【否】



      1. 特殊活动类型：默认活动、超市卡频道页、通天塔



   1. **新增字段：**


<table><tr><td rowspan="1" colspan="1">

**字段名称**


</td><td rowspan="1" colspan="1">

**是否必选/填**


</td><td rowspan="1" colspan="1">

**展示前提**


</td><td rowspan="1" colspan="1">

**默认值**


</td><td rowspan="1" colspan="1">

**组件样式**


</td><td rowspan="1" colspan="1">

**逻辑**


</td></tr><tr><td rowspan="1" colspan="1">

是否加赠科技赠金


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

**【特殊活动类型】=****《11.11新增》默认活动**


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

单选项：

是/否


</td><td rowspan="1" colspan="1">

/


</td></tr><tr><td rowspan="1" colspan="1">

赠送金额


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是否加赠科技赠金=是


</td><td rowspan="1" colspan="1">

/


</td><td rowspan="1" colspan="1">

输入框

+区间值


</td><td rowspan="1" colspan="1">


- 资损卡控：



   1. **《11.11新增》针对于奖品类型=科技赠金**



      1. 特殊活动类型：默认活动、超市卡频道页、通天塔



      1. 修改：针对于科技赠金，区间最大值/本金之比≤20%



- 正整数



- 左区间值默认写死=1



- **《11.11新增》**右区间值：


  - 不变：≤49999.99



  - 需要支持自行填写，而不是默认换算写死



  - 特殊活动类型：默认活动、超市卡频道页、通天塔



</td></tr><tr><td rowspan="1" colspan="1">

单用户参与次数


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是否加赠科技赠金=是


</td><td rowspan="1" colspan="1">

/


</td><td rowspan="1" colspan="1">

输入框


</td><td rowspan="1" colspan="1">


- 正整数



- 活动创建时，调用红包的相关查询接口查询到红包可领上限和单用户参与次数做比对，红包活动可领上限 &gt;=**同红包活动下多档位上的单用户参与次数之和**。否则提醒（须小于等于红包活动上设置的活动可领上限）。需要后端取，返回给前端；


</td></tr><tr><td rowspan="1" colspan="1">

红包活动


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是否加赠科技赠金=是


</td><td rowspan="1" colspan="1">

/


</td><td rowspan="1" colspan="1">

输入框


</td><td rowspan="1" colspan="1">


- 同当前超市卡红包校验一致（eOrderType=3，兑换红包、红包为相对有效期、激励活动与红包活动的时间校验etc）


- 回显下【红包活动可领时间】，在科技红包活动输入框的下方，文案展示——红包活动可领时间：2026-05-26 00:00:00 至 2026-05-30 00:00:00



- 差异点：兑换比例1：100，如果不是1：100则进行toast提示：红包的兑换比例应为1：100


- 如果**奖品类型=超市卡赠金**，则超市卡业务标签（etag）不能存在：**“京东支付加赠”**


- 如果**奖品类型=科技赠金**，则超市卡业务标签（etag）只能存在：**“京东支付加赠”**

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/H0XK0BMxB8n06z4NIgVR/link)

</td></tr><tr><td rowspan="1" colspan="1">

库存


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是否加赠科技赠金=是


</td><td rowspan="1" colspan="1">

/


</td><td rowspan="1" colspan="1">

输入框


</td><td rowspan="1" colspan="1">


- 正整数



- **同红包活动下多档位上的库存之和**≤同红包活动上的剩余库存


</td></tr><tr><td rowspan="1" colspan="1">

是否是必赠奖品


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

是否加赠科技赠金=是


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

单选项：

是/否


</td><td rowspan="1" colspan="1">


- 新增解释文案：用于控制档位的下发，如果是必赠奖品，当本奖品与主利益点（超市卡赠金）任一出现库存/个人参与次数不足，则档位整体不露出；如果不是必赠奖品，始终下发档位本金，只要利益点存在，利益点还有库存/参与次数，利益点都需下发；


</td></tr></table>


   1. 【是否加赠科技赠金】与新增资产的联动：


<table><tr><td rowspan="1" colspan="1">

**原型简单示意**


</td><td rowspan="1" colspan="1">

**产品逻辑**


</td></tr><tr><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/s1j7A4Z4zn9IcKYPI2nB/link)

</td><td rowspan="1" colspan="1">


- 针对**【特殊活动类型】=****《11.11新增》默认活动**


  - 角标展示次数跟随枚举新增：科技赠金



    - 展示前提：默认展示



    - 用户提交档位【保存】时进行校验：如果用户选择了角标展示次数跟随【科技赠金】，但是【是否加赠科技赠金】=否，则阻拦创建，并进行弹窗提示：您的角标跟随逻辑选择了科技赠金，但是并未设置科技红包，请重新检查您的配置！



  - 修改展示【】次的默认文案：需小于等于超市卡赠金/加赠权益/科技赠金设置次数



  - 填写次数≤填写的奖品类型上的个人参与次数。如果不满足，则用户提交档位【保存】时进行提示：角标展示次数需要小于等于奖品上的个人参与次数！



</td></tr></table>


   1. 对于主权益（超市卡红包）的影响：


<table><tr><td rowspan="1" colspan="1">

**原型简单示意**


</td><td rowspan="1" colspan="1">

**产品逻辑**


</td></tr><tr><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/JexCElVIYlaYDgs4zhLE/link)

</td><td rowspan="1" colspan="1">


- 针对**【特殊活动类型】=****《11.11新增》默认活动、超市卡频道页、通天塔**


  - 新增字段：是否是必赠奖品



  - 字段位置：【充值x返y元红包】的下方



  - 组件样式：单选项



  - 默认选项：**设置为【是】**


- 历史逻辑处理：不用回刷



</td></tr></table>


   1. 对于额外加赠权益（优惠券）的影响：


<table><tr><td rowspan="1" colspan="1">

**原型简单示意**


</td><td rowspan="1" colspan="1">

**产品逻辑**


</td></tr><tr><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/JexCElVIYlaYDgs4zhLE/link)

</td><td rowspan="1" colspan="1">


- 针对**【特殊活动类型】=****《11.11新增》默认活动**


  - 加赠赠品权益新增字段：是否是必赠奖品



  - 组件样式：单选项



  - 默认写死【否】且不允许编辑



- 历史逻辑处理：不用回刷



- 限制优惠券单次到账张数=1



  - 影响玩法：超卡市充值返、健康卡充值返（其他运营端不在激励的储值卡玩法，礼品卡系统底层已经进行限制，所有底层


![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/7154JnWiw0ovRmsD19eV/link)

  - 产品逻辑：限制优惠券单次到账张数必须=1，如果不是，则在点击【保存】按钮时进行强制弹窗提示并阻拦创建：请保障优惠单次发放到账数设置为1张！


![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/sCydwereLigwTyu16BFO/link)
 



</td></tr></table>

 



1. 奖品名称：本次需定义不同奖品类型的奖品名称，并在创建成功后进行存储，用于后续c端**充值结果查询接口的**出参进行下发：


   1. 【超市卡红包】&amp;【科技红包】的名称：取红包侧返回的“etag“枚举+中文名称，并将中文名称作为两类红包的名称



      1. 红包侧接口：[@张金魁](timline://chat?appid=ee&topin=zhangjinkui4)


      1. 识别方式：？？？



   1. 【优惠券】的名称：取填写的【优惠券前台文案】


![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/OpjI70g9UTaObfmIADep/link)

1. 提供活动详情查询接口：支持调用方入参激励活动id查询激励活动明细信息



   1. 入参：激励活动id



   1. 出参：



      1. 活动信息：创建人、活动时间、活动名称、特殊活动类型、人群、渠道信息etc



      1. 档位信息+奖品信息：本金金额、奖品类型、奖品活动id、奖品阶梯id、**奖品金额/区间、是否是必赠奖品**


</td></tr><tr><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/CnH1yLf87aPz6uEjHiBy/link)

</td><td rowspan="1" colspan="1">


- 档位奖品设置完成之后，需要在活动页面回显档位设置详情：



  - 新增字段：科技赠金金额（元）



  - 如果有配置则回显金额，如果没有配置则显示【-】



</td></tr><tr><td rowspan="1" colspan="1">

详情页展示


</td><td rowspan="1" colspan="1">

--


</td><td rowspan="1" colspan="1">


1. 位置：活动详情页



1. 是否允许编辑：仅有草稿态允许编辑，本次新增字段都不允许编辑



   1. 不允许追加科技红包的库存



1. 需要在详情页展示所有新增的字段



</td></tr><tr><td rowspan="1" colspan="1">

复制


</td><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">


- 复制时，需要复制本次新增的字段



</td></tr><tr><td rowspan="1" colspan="1">

发奖明细


</td><td rowspan="1" colspan="1">

![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/Sg33gEPHliHvb7qemi13/link)

</td><td rowspan="1" colspan="1">

 



</td></tr></table>

 


#### 3.5.1.2. 复用审批流

 


### 3.5.2 充值返活动前台展示：变更


1. 活动推荐规则【不变】：按照【pin+时间+人群定投/经海路id+特殊活动类型+活动状态（有效）+渠道（非必传）】命中多个活动，但是同一时间只能推荐一个**特殊活动类型的**活动（如果有多个、优先推荐创建最晚的一个）：


   1. **整体逻辑：**如果存在奖品类型=**【科技赠金】**，则激励需**新增调用科技支付侧的{准入接口}**，入参【pin、激励档位信息】等信息，在接受科技侧返回的科技活动命中结果后一同返回给调用方（商超服务端）：


      1. 处理逻辑，识别【是否是必赠奖品】的枚举：



         1. 【是否是必赠奖品】=是，只要存在≥1个必赠奖品出现无库存/个人参与次数不足，则整个档位信息都不下发；


         1. 【是否是必赠奖品】=否，在{1}前提之下，始终下发档位本金，只要利益点存在，利益点还有库存/参与次数，利益点都需下发；

   **【case示例】1：设置了是必赠奖品；0：设置了不是必赠奖品；**

<table><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

超市卡红包


</td><td rowspan="1" colspan="1">

科技红包


</td><td rowspan="1" colspan="1">

优惠券


</td><td rowspan="1" colspan="1">

最终效果


</td></tr><tr><td rowspan="1" colspan="1">

case1


</td><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">


- 超市卡红包：出现无库存/个人参与次数不足，则不管科技红包/优惠券是否是必赠，则整个档位不下发；



- 科技红包：出现无库存/个人参与次数不足，则不管超市红包/优惠券是否是必赠，则整个档位不下发；



- 优惠券：出现无库存/个人参与次数不足，则不管超市红包/科技红包是否是必赠，则整个档位不下发；



</td></tr><tr><td rowspan="1" colspan="1">

case2


</td><td rowspan="1" colspan="1">

0


</td><td rowspan="1" colspan="1">

1


</td><td rowspan="1" colspan="1">

0


</td><td rowspan="1" colspan="1">


- 超市卡红包&amp;优惠券：如果科技红包出现无库存/个人参与次数不足，则不下发整个档位；如果科技红包充足，则档位下发，超市卡和优惠券利益点是否下发取决于其还有库存/参与次数；


- 科技红包：出现无库存/个人参与次数不足，则不管超市红包/优惠券是否是必赠，则整个档位不下发；



</td></tr></table>

 



   1. 与商超服务端的交互[@陶颖](timline://chat?appid=ee&topin=taoying22)：


      1. 涉及接口：[充值送赠金-查询接口(新-返回多活动)](https://joyspace.jd.com/pages/kELclCVDjuV51V08BVkn)


      1. 新增入参：无



      1. 新增出参：（档位）科技活动id、（档位维度）科技侧文案、**奖品类型（类型枚举：科技赠金）、支付工具id；**


   1. 与科技支付准入的交互：从科技支付准入侧拿到【档位+奖品】维度的有效奖品信息，并和激励侧科技红包本身有效性做check；




      1. 科技支付准入侧提供准入接口（需要支持批量）：[@林胜杰](timline://chat?appid=ee&topin=linshengjie1)


      1. 调科技关键入参信息：pin、特殊活动类型**（《11.11新增》默认活动）**、绑赠了科技赠金的档位信息（每个档位的本金金额~~+赠金区间~~）、**场景标（请求维度）；**


      1. 调科技关键回收信息（以档位维度返回以下信息，用户可能同时命中多个档位）：pin、科技活动id、科技侧评估的可命中的档位+可以发放的赠金金额（金额必须是正整数[@林胜杰](timline://chat?appid=ee&topin=linshengjie1)）、科技侧文案、**支付工具id**；


         1. 针对于奖品类型=科技红包，激励需同时校验奖品有效性（库存+个人参与次数都充足）和科技侧返回的结果，只有二者都满足有效性条件，激励才可下发利益点；只要有一方因限制无法参与，就不会给下游下发利益点信息：



         1. case举例：


1、激励有库存&amp;个人参与次数（整体有效），科技侧返回不命中——不下发
2、激励无库存&amp;有个人参与次数（整体无效），科技侧返回命中——不下发
3、激励有库存&amp;个人参与次数（整体有效），科技侧返回命中——下发


      1. 激励兜底逻辑处理：校验返回返回的赠金是否在区间范围之内、以及是否是正整数（如果任一不满足，则需要进行报警+不下发该档位）



      1. 边界场景处理：



         1. 如果科技侧超时或者查询不到活动：



            1. 如果科技红包=必赠奖品，则整个档位及档位上的奖品都不下发



            1. 如果科技红包=非必赠奖品，不应该影响同活动下其他奖品的推荐



         1. 只要科技侧返回了档位+赠金信息，激励侧才返回信息给调用方；反之，如果如果没有返回命中任何一个档位+赠金信息，激励侧认为用户没有命中科技活动且直接不返回任何信息给调用方；

 


### 3.5.3 奖品预占、回滚与发放

#### 3.5.3.1.奖品预占：不变


1. 用户在活动页点击提交充值后，调用**激励预占判断接口**，以判断是否可以预占成功：


   1. 接口：[充值送赠金-提单预占接【新】（顺手充改造）](https://joyspace.jd.com/pages/Da9zr9bXEN9aurR7YI5R)


   1. 已实现：[【激励】外卖品牌卡接入到手价-激励支持批量预占](https://joyspace.jd.com/pages/iXZ7t3OWSDA1UGyEob6U)**需支持传入订单id、单档位id+多奖品id进行预占；**


   1. 调用方：商超服务端



   1. 入参：



      1. **科技活动id**



      1. 判断条件：如果部分档位id预占成功、部分预占失败，则本次请求全部预占失败。



      1. 预占成功后，还是生成一条预占流水id，并记录预占成功后的档位id信息，同时一次扣减多档位上的库存和用户个人参与次数



      1. 如果预占失败，需要在频道页进行提醒[@陶颖](timline://chat?appid=ee&topin=taoying22)


      1. **在预占记录里面关联****（科技活动id）**


1. 预占成功后，接收商超服务端预占更新消息，并更新预占流水中的订单id（未接收该id情况下，预占流水id中订单id为0）：



   1. mq：[超市卡-全都能充-消息](https://joyspace.jd.com/pages/WvN9PTtNEXnpvBwL6i8p)


   1. topic：deduct_recharge_order_completion



   1. 字段：见上述文档


 


#### 3.5.3.2.预占回滚（支持部分奖品回滚）：不变


1. 用户提单失败后预占的取消，商超服务端调激励回滚接口，如果调用失败则给激励发回滚消息：



   1. 优先调激励回滚接口：[充值送赠金-预占取消接口](https://joyspace.jd.com/pages/hO9xwkEON2Bn2COkP3Zh)


   1. **回滚范围（奖品全部回滚）：档位上所有奖品（科技红包、超市卡红包、优惠券）**



1. 提单成功未支付取消，接收到礼品卡订单取消消息（商超服务端先调激励预占、预占后生成礼品卡订单、再执行代扣，代扣成功后发台账消息，礼品卡进行充值）：



   1. **回滚范围（奖品全部回滚）：档位上所有奖品（科技红包、超市卡红包、优惠券）**



1. 【本次新增，具体逻辑见3.4.3.3.】针对科技红包，如果出现以场景，则需要支持部分回滚科技红包的预占（且不回滚其他奖品如【超市卡红包】、【优惠券】的预占）


![](https://apijoyspace.jd.com/v2/pages/cntsN3tsCZDpKf4E3i2Y/files/NQKp8TB6Yuk03FFvJw0h/link)
 


#### 3.5.3.3.奖品发放（不变）：新增异构科技发奖成功mq+回写新增发放状态给礼品卡侧


1. **当前激励已接收礼品卡充值成功mq，本次需新增接收科技侧发奖mq，并异构科技侧数据（不一定长期存在，如果后续活动不举办了，可以前置设计降级方案）；**



   1. 激励在异构科技发奖mq时，需过滤筛选ordertype=33号的充值订单；



   1. 科技侧mq示例，待提供



   1. 礼品卡消息解析：新增解析【新增】奖品类型=科技赠金（复用原来的MQ [超市卡—全都能充—接口文档（三期）](https://joyspace.jd.com/pages/hLS7macXqJFMRAU4oKNA)[超市卡奖品发放mq、回调接口](https://joyspace.jd.com/pages/pxQLDFI70Lb5vT1sCrA6)[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5) ）


    - 如果不存在奖品类型=科技赠金，但是存在其他奖品类型（超市卡红包/优惠券），则调对应资产系统进行发奖；



    - ~~**如果存在**~~~~奖品类型=科技赠金~~~~**，新增check逻辑：比较激励预占信息中科技红包的【科技活动id&amp;发放金额】和礼品卡给到激励的【科技活动id&amp;发放金额】是否一致，如果不一致，则不允许发奖并进行报警**~~


   1. 【场景1】礼品卡比科技侧消息先到：以pin+充值订单id为主键，查询缓存中是否有同订单id的发奖信息



   1. 【场景2】科技侧比礼品卡侧消息先到：先缓存科技的信息，并等待礼品卡的充值成功mq



1. **发奖逻辑判断**：


   1. 不管激励是否接收到科技侧消息，只要接收到礼品卡的消息且其中奖品类型含有=超市卡红包，则需立刻调红包发奖（即：多类奖品的发放不能相互依赖，而是完全平行的多条发奖路径）



   1. 如果奖品类型=科技赠金，侧以pin+充值订单id为主键，激励比对**①礼品卡充值mq** 和**②激励从科技侧拿到发奖**，如果①和②部分数据的【pin+礼品卡充值订单id+科技活动id+发放金额】都一致：


   1. 比对一致，则继续调红包中台发放科技赠金



      1. 比对一致的概念：4个字段都非空+每个字段都可以匹配



   1. 比对不一致，则需要激励：①自己调内部进行预占回滚**科技赠金，②并更新预占流水中的信息（**将回滚部分的奖品信息从预占流水中去除**），③同时回滚激励自身的红包活动库存+个人参与次数，④最后调礼品卡回写发件结果：无须发奖**

**比对不一致的情况包括：**

【pin+礼品卡充值订单id+科技活动id+发放金额】中任一一个字段对不上；

【pin+礼品卡充值订单id+科技活动id+发放金额】中任一一个字段为空；


   1. 如果从科技侧查询不到任何活动信息，如果距激励接收到礼品卡充值mq超过10min，则①自己调内部进行预占回滚**科技赠金，②并更新预占流水中的信息（**将回滚部分的奖品信息从预占流水中去除**）③调礼品卡回写发奖结果：异常无法发奖；如后续再接收到科技侧的消息，激励也不再进行处理；**


1. 激励发奖后直接调礼品卡接口回写（收到发放成功流水之后，礼品卡才会允许用户发起售后；如果发放失败，礼品卡不允许用户发起售后，只能客诉反馈后走单独人工退卡流程），入参信息可见：[超市卡奖品发放mq、回调接口](https://joyspace.jd.com/pages/pxQLDFI70Lb5vT1sCrA6)


   1. 发奖状态（成功/失败）



   1. 礼品卡订单号



   1. 卡号



   1. 用户pin



   1. 活动id



   1. 档位活动id



   1. 赠品1：赠品类型（红包）、发放金额、红包id



1. **除超市红包发奖结果外，需要针对于科技此类【预占且充值但最后不发奖的场景】新增2个状态值回写给礼品卡侧：**



   1. 新增状态值：



      1. **无须发奖：从科技侧查询接收到mq，但是比对结果不一致**



      1. 异常发奖失败：未**从科技侧查询到mq，且已超过10min阈值**


   1. 其他关键信息：激励奖品类型**（【科技赠金】）**


   1. 作用：礼品卡感知后，调激励逆向时不需要该奖品调激励入参；


 


#### 3.5.3.4.**【新增】充值结果查询接口**


1. 接口提供能力：根据调用方提供的pin、充值订单id等信息，查询该订单的发奖详情信息：



   1. 研发提供的接口文档：[充值结果查询接口文档](https://joyspace.jd.com/pages/oK3fvjFgdE1O8wDga9OG)


   1. 调用激励的前台场景：订单详情页



   1. 可支持查询的时间范围：3年



   1. 必要入参：pin、充值订单id、~~卡id（非必须）、卡种（本次only超市卡）~~


   1. 必要出参：



      1. 维度：奖品维度（如果是多个奖品、返回多个list）



      1. 发奖详情：pin、充值订单id、发放奖品明细（有多条）【奖品类型（RechargePriceEnum）、赠金金额、激励活动id、**发奖状态（待发奖/发奖成功/失败/无须发奖/异常无法发奖）**】


         1. 奖品名称：



            1. 优惠券：活动上填写的【优惠券前台文案】



            1. 红包类（超市卡赠金/科技赠金）：取活动上存储的红包etag枚举值中文



         1. 状态值：


<table><tr><td rowspan="1" colspan="1">

 



</td><td rowspan="1" colspan="1">

**是否回写礼品卡**


</td><td rowspan="1" colspan="1">

**是否可以在接口中查询到**


</td><td rowspan="1" colspan="1">

**含义**


</td><td rowspan="1" colspan="1">

**是否可以售后（混合多种奖品场景下，只要一个奖品存在不允许售后，则整笔订单不允许售后）**


</td><td rowspan="1" colspan="1">

**备注**


</td></tr><tr><td rowspan="1" colspan="1">

**待发奖**


</td><td rowspan="1" colspan="1">

否


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

有预占记录，但是不存在发奖成功/失败的记录（未超时）


</td><td rowspan="1" colspan="1">

不可以售后


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**发奖成功**


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

调资产侧发奖成功


</td><td rowspan="1" colspan="1">

可以售后


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**发奖失败**


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

调资产侧发奖失败


</td><td rowspan="1" colspan="1">

可以售后，但是需要加白


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**无须发奖**


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

针对于科技红包，未超过10min，**从科技侧查询接收到mq，但是比对结果不一致**


</td><td rowspan="1" colspan="1">

可以售后


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

**超时无法发奖**


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

是


</td><td rowspan="1" colspan="1">

**科技消息超时10min**


</td><td rowspan="1" colspan="1">

可以售后，但是需要加白


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

 


#### 3.5.3.5. 逆向流程：不变


1. 整体逆向规则——是否不变[@张乃川](timline://chat?appid=ee&topin=zhangnaichuan1)


   1. 如果礼品卡订单发起售后，且券未使用，则激励需要回收券（不管券是否设置了权益价值）



   1. 如果礼品卡订单发起售后，且券已使用：此时为什么不允许售后[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5)


      1. 券未设置权益价值：不扣用户货款



      1. 券已设置权益价值：由礼品卡扣除用户货款



   1. 如果退款失败，券还需要【充正】



   1. 回收时，只要有一个资产回收失败，则本单本金不允许售后；



   1. 如果同时设置优惠券&amp;红包，则二者有任一资产被使用，则按照二者使用金额之和从用户货款中扣除



1. 系统交互逻辑（假设逆向规则不变）


<table><tr><td rowspan="1" colspan="1">

**流程图**


</td><td rowspan="1" colspan="1">

**产品逻辑**


</td></tr><tr><td rowspan="2" colspan="1">

**方案1：**


- **调老接口，激励负责查询订单对应的奖品id（红包id+优惠券id）**



- **激励判断“成功的标准”：有一个回收失败则整体返回****失败****；所有回收成功才返回****成功****；**[【激励】超市卡充值返券支持逆向流程](https://joyspace.jd.com/pages/TtSjr6YVd6Te3KTfJYyL)


**方案2：**


- **调新接口，礼品卡自己拿着订单对应的奖品id（红包id+优惠券id）查询激励**



- **礼品卡判断“成功的标准”：有一个回收失败则整体锁卡****失败****；所有回收成功才****锁卡成功****；**

[【激励】时尚充值送券](https://joyspace.jd.com/pages/swOlHdOFLuBIsCfS50MD)



</td><td rowspan="2" colspan="1">


1. **方案选型：礼品卡本次以【新接口】与激励交互**[@周光伟](timline://chat?appid=ee&topin=zhouguangwei5)[@彭万雨](timline://chat?appid=ee&topin=pengwanyu)


1. **【新增改造】**当前新接口的查询和逆向执行仅兼容多个红包id+1个优惠券id，本次需要在查询和逆向执行阶段同时兼容多个红包id


</td></tr><tr></tr></table>

 


 


 


 


 


 


 


 


 

