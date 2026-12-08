# PRD: 兑换流程优化

## 1. 背景与动机
积分商城用户兑换失败率偏高。

## 3. 功能需求
### 3.1 兑换请求幂等性保障
- 调用 PointExchangeService.doExchange() 方法处理兑换 [from:jd-sep代码]
- 接口返回 HTTP 200 表示成功，500 表示服务异常
- 查询 exchange_order 表确认订单状态
- 查询 stock_append_task 表确认任务状态
- ExchangeStrategy 接口定义兑换策略
- CouponFacadeProvider 透传权益信息
- 通过 /api/v1/exchange/submit 提交兑换请求
- StockShardService 进行库存预占
- ExchangeWareTypeEnum 定义商品类型
- 入参：String pin, Long wareId, Integer num
- 撤销为软删，不物理删除
- Saga 状态机由 worker 处理，失败后发 MQ 通知，经 JSF 查询 Redis 缓存

## 4. 验收标准
- doExchange 返回 ExchangeResultDO 对象
