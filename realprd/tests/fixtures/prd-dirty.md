# PRD: 充值流程优化

## 1. 背景与动机
卡平台用户充值失败率偏高。

## 3. 功能需求
### 3.1 充值请求幂等性保障
- 调用 IGiftCardQueryService.queryVirtualCard() 方法查询卡信息 [from:代码]
- 接口返回 HTTP 200 表示成功，500 表示服务异常
- 查询 card_recharge_order 表确认订单状态
- BrandCardSumInfo 存储品牌卡汇总信息
- 通过 /api/v1/recharge/submit 提交充值请求
- 幂等键使用 pin + uuid，并通过分布式锁和去重表防重复提交
- 返回 memberId 和 vendorId 给前端拼接跳转链接
- 转赠 claim/revoke 时复用英文动作标识
- 失败后发 MQ 消息，并读取 DUCC 配置决定重试次数
- RechargeActivityTypeEnum 定义充值活动类型

## 4. 验收标准
- queryVirtualCard 返回 BrandCardSumInfo 对象
