# PRD: 京豆发放流程优化

## 1. 背景与动机
京豆发放延迟率偏高。

## 3. 功能需求
### 3.1 发放幂等性保障
- 调用 IncomeJfDomainService.doIncome() 方法处理发放 [from:代码]
- 接口返回 HTTP 200 表示成功，500 表示服务异常
- 查询 jpos_income_log 表确认发放状态
- BeanWriteService 接口定义写入策略
- 通过 /api/v1/bean/income 提交发放请求
- BeanQueryService 进行余额查询

## 4. 验收标准
- doIncome 返回 IncomeResultDO 对象
