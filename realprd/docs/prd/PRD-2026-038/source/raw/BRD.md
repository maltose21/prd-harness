# BRD-外卖APP 1分钱月卡即买即用链路

**文档修订记录**

<table><tr><td rowspan="1" colspan="1">

**版本**


</td><td rowspan="1" colspan="1">

**内容**


</td><td rowspan="1" colspan="1">

**作者**


</td><td rowspan="1" colspan="1">

**日期**


</td></tr><tr><td rowspan="1" colspan="1">

V0.1


</td><td rowspan="1" colspan="1">

新建


</td><td rowspan="1" colspan="1">

王泽


</td><td rowspan="1" colspan="1">

2024/8/1


</td></tr></table>

[插件:@jd/jsmf-plugin-cangjingge](https://joyspace.jd.com/partial?app=plugin&pageId=KddHVEdC7G43WIDIZhHd&mfName=%40jd%2Fjsmf-plugin-cangjingge&payload=%7B%22bizId%22%3A424448%2C%22routeName%22%3A%22reviewDetail%22%7D)

 


行云： 


 


## 1. 需求背景


- **现状**：目前外卖app新用户1分钱买月卡能力已经上线，方式是打开app首页弹窗引导进入月卡频道页1分钱开卡，累计购卡用户数12w，累计核销用户数3.3w。


- **痛点**：外卖新客当前需先花钱盲买月卡→才能看到权益内容，&quot;先掏钱再知道买了什么&quot;引发抵触和客诉。


- **机会**：复用主站已跑通的即买即用链路，在外卖APP门详页/结算页直接透传1分钱月卡SKU，让新客在下单场景中顺手开卡，消除盲买摩擦。

## 2. 目标


- **北极星**：外卖新客月卡开卡转化率提升


- **一期目标**：10月14日版本上线外卖APP 1分钱月卡即买即用链路，新客在门详页/结算页可见1分钱SKU并完成开卡。

## 3. 收益

**① 用户侧 · 消除盲买（以核销率度量）**即买即用后用户在下单场景开卡、权益即时可用，核销率目标从 27.5% 提升至**50%**。

**② 业务侧 · 带动APP首单转化（核心价值，用户后端视角）**

> **首单转化净增 ≈ 外卖App新客月均规模 × 开卡渗透率增量 × 首日下单率提升**


<table><tr><td rowspan="1" colspan="1">

参数


</td><td rowspan="1" colspan="1">

取值


</td><td rowspan="1" colspan="1">

依据


</td></tr><tr><td rowspan="1" colspan="1">

外卖App新客月均规模


</td><td rowspan="1" colspan="1">

**7.5w**


</td><td rowspan="1" colspan="1">

周报App端新访客 17,517/周 × 4.3


</td></tr><tr><td rowspan="1" colspan="1">

现状开卡渗透率


</td><td rowspan="1" colspan="1">

~8%


</td><td rowspan="1" colspan="1">

按12w累计购卡/历史新客基数粗估


</td></tr><tr><td rowspan="1" colspan="1">

即买即用后开卡渗透率


</td><td rowspan="1" colspan="1">

**10%**（+2pp）


</td><td rowspan="1" colspan="1">

下单场景顺手开卡，曝光转化增强


</td></tr><tr><td rowspan="1" colspan="1">

首日下单率提升系数


</td><td rowspan="1" colspan="1">

**+15pp**（预估）


</td><td rowspan="1" colspan="1">

切量实测+22pp，下调防高估


</td></tr></table>

> **净增结果：月净增首单 ≈ 7.5w × 2% × 15% ≈ 225单/月**


**③ 业务侧 · 带动50元超级月卡核销（引流钩子）**1分钱月卡是引流钩子，真实收益锚点=它带动的50元超级月卡核销增量。假设开卡率、1分钱→50元升级转化率各提升10%（待A/B验证），两段漏斗相乘，**复合带动50元月卡月核销数净增 ≈ 21%**（1.1×1.1−1）。

**④ 长期 · 渗透率与会员池**月卡渗透率（开卡新客÷新客总数）提升，沉淀会员用户池，反哺后续露出/氛围/续费优化底盘。

## 4. 项目节奏

<table><tr><td rowspan="1" colspan="1">

阶段


</td><td rowspan="1" colspan="1">

时间


</td><td rowspan="1" colspan="1">

内容


</td></tr><tr><td rowspan="1" colspan="1">

预期上线时间


</td><td rowspan="1" colspan="1">

11月24日


</td><td rowspan="1" colspan="1">

外卖APP灰度→全量


</td></tr></table>

## 5. 模块与负责人

<table><tr><td rowspan="1" colspan="1">

模块


</td><td rowspan="1" colspan="1">

能力边界


</td><td rowspan="1" colspan="1">

负责人


</td><td rowspan="1" colspan="1">

排期


</td><td rowspan="1" colspan="1">

备注


</td></tr><tr><td rowspan="1" colspan="1">

月卡SOA


</td><td rowspan="1" colspan="1">

用户身份识别：需同时满足&quot;外卖app新客&quot;+&quot;月卡新客&quot;双重条件；渠道隔离：仅外卖APP渠道可见1分钱SKU


</td><td rowspan="1" colspan="1">

[@康杙](timline://chat?appid=ee&topin=kangyi.12)


</td><td rowspan="1" colspan="1">

1208必保


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

购物车中台


</td><td rowspan="1" colspan="1">

价格透传：将1分钱SKU价格传递到门详页和结算页

需要透传appkey和渠道值给卡中台


</td><td rowspan="1" colspan="1">

[@杨雪晴(Kaia)](timline://chat?appid=ee&topin=yangxueqing.kaia)


</td><td rowspan="1" colspan="1">

联调，1208高优


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

门详页前台


</td><td rowspan="1" colspan="1">

新客标签/气泡展示：识别到目标用户后展示1分钱月卡入口+气泡从plus会员尊享优惠改为新客专享


</td><td rowspan="1" colspan="1">

[@莫诚语(Simon)](timline://chat?appid=ee&topin=mochengyu.1)


</td><td rowspan="1" colspan="1">

不涉及开发


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

结算页前台


</td><td rowspan="1" colspan="1">

月卡楼层展示：复用主站已有结算页月卡勾选能力

**前台样式：从一单回本改为新客专享**


</td><td rowspan="1" colspan="1">

[@康杙](timline://chat?appid=ee&topin=kangyi.12)


</td><td rowspan="1" colspan="1">

1208高优


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

结算页中台


</td><td rowspan="1" colspan="1">

为了资损防控，月卡soa这里会把当前用户命中的sku身份下发给结算，需要结算中台提单的时候记在xml展节点里


</td><td rowspan="1" colspan="1">

[@张宏云](timline://chat?appid=ee&topin=zhanghongyun7)


</td><td rowspan="1" colspan="1">

1208


</td><td rowspan="1" colspan="1">

 



</td></tr><tr><td rowspan="1" colspan="1">

卡中台


</td><td rowspan="1" colspan="1">

当购物车和结算请求月卡权益下发时，给月卡soa透传特殊渠道值

![](https://apijoyspace.jd.com/v2/pages/KddHVEdC7G43WIDIZhHd/file/MNlW4PTpHPGFEfzriQ8l/link)

</td><td rowspan="1" colspan="1">

[@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)


</td><td rowspan="1" colspan="1">

1124


</td><td rowspan="1" colspan="1">

 



</td></tr></table>

## 5.1 原涉及页面的线上样式图

 


![](https://apijoyspace.jd.com/v2/pages/KddHVEdC7G43WIDIZhHd/file/k60NAinfKlkEmx4ocOEH/link)
![](https://apijoyspace.jd.com/v2/pages/KddHVEdC7G43WIDIZhHd/file/OEiH0Jdk7wFpzaaRgHwz/link)
![](https://apijoyspace.jd.com/v2/pages/KddHVEdC7G43WIDIZhHd/file/rndYqM2E1oMIw7yVVJCl/link)
 

