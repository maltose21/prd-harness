# PaaS 接口定义快照

- 来源：http://paas.jd.com/web/methodextend/76384?interId=13203
- 采集日期：2026-10-27（上海时间）
- 读取方式：Zero 浏览器读取页面，展开输入对象、返回包装和京豆活动信息对象。
- 证据范围：接口文档定义，未实际调用生产接口，不据此断言生产实现或全部业务场景已支持。

## 页面定位

- 分类：营销域 / 积分 / 京豆池接口。
- 方法名称：查询豆池信息(多)。
- 英文方法名：queryBeanPoolInfoExt。
- 调用示例：JingBeanPoolJsfFacade.queryBeanPoolInfoExt(jPeasPoolInfoRequest)。

## 输入定义

| 字段 | 类型 | 是否必须 | 页面描述 |
|---|---|---|---|
| JPeasPoolInfoRequest | JPeasPoolInfoRequest | 是 | 京豆活动信息查询构造实体 |
| site | Integer | 是 | 站点 |
| businessId | Integer | 是 | 豆池Id |

## 与本需求相关的返回定义

| 字段 | 类型 | 是否必须 | 页面描述 |
|---|---|---|---|
| Result<JingBeanPoolInfo> | Result | 是 | 返回结果数据 |
| code | String | 是 | 返回状态码，返回码描述见接口文档中码表 |
| msg | String | 是 | 返回结果信息 |
| JingBeanPoolInfo | JingBeanPoolInfo | 否 | 京豆活动信息类 |
| businessId | Long | 是 | 豆池Id（业务编号） |
| isMarketing | Integer | 是 | 是否是营销豆 1：营销豆 |
| effectiveDays | Integer | 否 | 京豆有效期 |
| startDate | Date | 否 | 活动开始时间 |
| endDate | Date | 否 | 活动结束时间 |

## 文档缺口

- “接口文档”“业务逻辑”均显示空文档提示。
- 页面未说明有效期的完整规则类型、非天单位、发放入参自定义模式、空值语义与实际起算方式。
- 页面入参 businessId 写 Integer，但示例传字符串；本需求不调整输入契约，此差异仅留在内部证据中供研发核对。
