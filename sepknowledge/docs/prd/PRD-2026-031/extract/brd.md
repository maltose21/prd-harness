# 【BRD】积分结算跳转PLUS兑换完成页逻辑调整

> 来源：https://joyspace.jd.com/pages/sQ1NdBKo6EizOMNk8bXZ
> 读取日期：2026-11-12。以下正文保留读取内容；原文示例中的 `&amp;` 是 Markdown 导出的 HTML 转义，PRD 示例会恢复为 `&`。

# 一、需求背景

生活服务包于11.6上线复购专项改造功能，其中包括PLUS兑换成功页改造，改造新增sku名称、sku兑换时间以及PLUS通过sku信息展示对应下发复购券权益

技术方案为调用积分中台接口返回sku信息，上线后发现由于接口缓存无法及时返回sku信息，导致线上兑换成功页sku相关信息不展示

因此提需通过URL新增参数透传sku相关信息

期望上线时间：越快越好

# 二、需求内容

**一句话概括：跳转的链接就是returnUrl内链接+3个额外所需参数**

## 1、PLUS跳转到积分中台的时候提供回跳链接

整个链路为从PLUS生活服务包商详跳转积分结算页完成结算后返回PLUS展示兑换成功页

后续PLUS新增returnUrl字段拼参跳转到积分结算页，积分跳转回PLUS链接即为returnUrl字段

示例：

PLUS跳转积分结算：（红色部分为新增参数）

https://m-sep.jd.com/Settlement?businessGroup=7007&amp;businessType=118502&amp;activityId=1413805&amp;skuId=100088689258&amp;sourceCode=zszicon&amp;returnUrl=urlEncode(https://plus.m.jd.com/page/oss/rights/points/success?exchangeScore=3&amp;linePrice=5900&amp;categoryId=331702)

积分跳转PLUS兑换完成页：

https://plus.m.jd.com/page/oss/rights/points/success?exchangeScore=3&amp;linePrice=5900&amp;categoryId=331702

## 2、回跳时新增拼接所需参数

积分中台回跳plus url时需要拿到returnUrl的值，再拼接积分中台有的参数：

业务订单id，兑换时间，兑换单id

示例：https://plus.m.jd.com/page/oss/rights/points/success?exchangeScore=3&amp;linePrice=5900&amp;categoryId=331702&amp;exchangeTime=xxx&amp;orderId=xxx&amp;exchangeId=xxxx
