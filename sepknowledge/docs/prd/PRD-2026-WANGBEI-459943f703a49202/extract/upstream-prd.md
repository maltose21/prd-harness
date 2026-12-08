# 【PRD】汪贝加价购：人群定投和身份专享角标

# 背景

汪贝加价购 需要支持定向人群策略，满足特定身份的人群才可以兑换，定向精准转化。

# 需求

<table><tr><td rowspan="1" colspan="1">

**功能**


</td><td rowspan="1" colspan="1">

**说明**


</td></tr><tr><td rowspan="1" colspan="1">

前台样式


</td><td rowspan="1" colspan="1">


 


**标签来源于积分中台配置项：** [@崔兆明](timline://chat?appid=ee&topin=cuizhaoming1)


- 积分中台接口下发生效中活动及相关字段：商品、抵钱+汪贝、人群包id、兑换限制类型、不可兑标题（文案）、不可兑描述（文案）、设置库存


 



1. 人群包id数量上限：**5个**


- 按下发商品顺序取前5个人群包id，超过不取



- 品的数量不限，只限人群包id


 


**TODO：实时标签生产流程**


1. 人群包id的运营物料：[@任茜](timline://chat?appid=ee&topin=renqian19)


- 新客专享



- PLUS专享



- xxx



</td></tr><tr><td rowspan="1" colspan="1">

后台配置&amp;数据透传


</td><td rowspan="1" colspan="1">


**1，积分中台配置人群包限制**

> 积分中台地址：[https://sep.shop.jd.com/sep/?code=0m7LCqZv5W56Sscq2i3U9olTZPDXYFb5ULuX8qmUU_U&amp;state=iLu665q68ttzRZegOgjSk68Vrl5vbiBGKGH1DtRbcTI#/integralManage](https://sep.shop.jd.com/sep/?code=0m7LCqZv5W56Sscq2i3U9olTZPDXYFb5ULuX8qmUU_U&state=iLu665q68ttzRZegOgjSk68Vrl5vbiBGKGH1DtRbcTI#/integralManage)


> 接口文档：


![](https://apijoyspace.jd.com/v2/pages/9MS8HP65Q4Q3OC4CDIfe/file/KnVkso7PJ2DGn9azHmf4/link)

- 不可兑标题：新客专享、PLUS专享


**2，前台过滤策略**


- 命中人群包id，前台正常展示商品



- 未命中人群包id，前台过滤商品，不展示



- 兜底策略（无法判断时），前台过滤商品，不展示


**3，CMS水滴后台配置**

> 京东超市频道-福利页-福利页Feeds配置 [https://channel-cms.jd.com/iframe/cn_retail_jdsupermarket/50011579](https://channel-cms.jd.com/iframe/cn_retail_jdsupermarket/50011579)


![](https://apijoyspace.jd.com/v2/pages/9MS8HP65Q4Q3OC4CDIfe/file/BxoFFcQfUAXwyuE2r56M/link)

- Tab名称：汪贝抵钱



- Tab顺序：1



- Tab图标：



  - 未选中：[https://img10.360buyimg.com/laojiujianzhen/jfs/t1/274099/13/18226/2799/67f8d04aFd5c8eaac/6035285a55a5b7da.png](https://img10.360buyimg.com/laojiujianzhen/jfs/t1/274099/13/18226/2799/67f8d04aFd5c8eaac/6035285a55a5b7da.png)


  - 选中：[https://img10.360buyimg.com/laojiujianzhen/jfs/t1/271365/39/18862/2931/67f8d048Fe984320c/e7040754566e1ad5.png](https://img10.360buyimg.com/laojiujianzhen/jfs/t1/271365/39/18862/2931/67f8d048Fe984320c/e7040754566e1ad5.png)


- 数据来源：积分中台店铺



- 素材ID：116901 （积分中台店铺——商户编码）


![](https://apijoyspace.jd.com/v2/pages/9MS8HP65Q4Q3OC4CDIfe/file/cG9GcBu9QRDbIYtVULEX/link)

</td></tr></table>

# 埋点

暂无

 


