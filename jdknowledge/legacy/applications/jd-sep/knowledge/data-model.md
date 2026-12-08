# jd-sep 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层。来源：16-jd_sep.md §5/§8 + jd-sep 源码确认。
> **jd-sep 不持有京豆余额台账**——京豆余额/明细/有效期记账在京豆服务侧（marketingbeans/JPOS）。本仓数据模型聚焦：兑换单、积分操作状态、渠道路由配置、京豆调用配置（DUCC）。

## 状态机

### 兑换单生产状态机 ProduceStatusEnum

[ProduceStatusEnum.java:12-49,80-82]

| 状态值 | 名称 | 说明 |
|--------|------|------|
| 1 | 兑换中 WAIT_PRODUCE | 初始态 |
| 2 | 兑换成功 | **终态** |
| 3 | 兑换失败 | **终态** |
| 4 | 兑换失败-库存已回滚 | **终态** |
| 5 | 取消中 | 过渡态 |
| 6 | 已取消 | — |
| 7 | 待支付 | — |
| 8 | 兑换完成-核销过期 | — |
| 9 | 已发货 | — |

> 终态判定：成功(2)/失败(3)/库存已回滚(4) 为 final。[:80-82]

### 积分扣减状态机 ScoreOptStatusEnum

[ScoreOptStatusEnum.java:12-41,60-62]

| 状态值 | 名称 | 说明 |
|--------|------|------|
| 0 | 无需扣减 | — |
| 1 | 待扣减 | — |
| 2 | 扣减失败 | — |
| 3 | 已扣减 | 扣减成功 |
| 4 | 待回滚 | 兑换失败/取消后置入 |
| 5 | 已回滚 | 回滚成功终态 |
| 6 | 无需回滚 | PLUS 权益过期不回滚 |

> 流转：已扣减(3) → 待回滚(4) → 已回滚(5)。[ExchangeServiceImpl.java:440；ScoreRollBackHandler.java:163-164]
> 可取消判定：已扣减(3) 或 无需扣减(0)。[:60-62]

## 枚举（京豆相关）

| 枚举 | 取值 | 来源 |
|------|------|------|
| 积分渠道适配 ScoreChannelSupplierEnum | 1 http / 2 jsf / 3 积分中台 / 4 积分中台(新) / 5 互动工坊 / **6 京豆(jingDouSupplier)** | ScoreChannelSupplierEnum.java:10-38 |
| 积分操作类型 OperationTypeEnum | 1 扣减 / 2 增加 / 3 回滚（各带独立"二级业务编号 key"） | OperationTypeEnum.java:6-19 |
| 积分使用场景 ScoreSceneEnum | 1 默认 / 2 积分兑换 / 3 营销发放 / 4 营销扣减 / 5 积分计划发放 / 6 积分计划扣减 / 7 运营手动发放 / 8 运营手动扣减 | ScoreSceneEnum.java:13-37 |
| 取消回滚类型 RollBackTypeEnum | 0 回滚积分+作废权益 / 1 只回滚积分不作废权益 / -1 未知（允许值仅 {0,1}） | RollBackTypeEnum.java:12-18 |
| 积分回滚有效期类型 ScoreRollbackTypeEnum | 1 统一有效期 / 2 原有效期 | ScoreRollbackTypeEnum.java:11-14 |
| 可兑换商品类型 ExchangeWareTypeEnum | 30+ 类型；**京豆=18**（绑定 SEND_JING_BEAN、不可取消 CANNOT_CANCEL、落 se_ware_custom） | ExchangeWareTypeEnum.java:15-63,49 |
| 任务类型 TaskTypeEnum | 37 种（业务码 1-34 连续 + saas 变体 51 + 测试/探针 999/1000）；京豆相关 SEND_JING_BEAN(22)/SCORE_ROLLBACK(10)/DEAL_EXCHANGE_RESULT(5)/STOCK_ROLLBACK(3) | TaskTypeEnum.java:14-170 |

## 配置 / 数据结构（非余额台账）

### 京豆多租户配置 JingBeansConfigInfo（DUCC，非表）

京豆链路核心配置源，按业务组取扣减/发放/回滚参数。[JingBeansConfigInfo.java:15-24；消费见 SevenFreshSupplier.java:194-212；SepConfig.java:265-266,1628-1632]

| 字段 | 含义 |
|------|------|
| businessGroup | 业务组标识（匹配键） |
| param.callerId / businessId / topBusinessId | 调用方编号 / 业务编号 / 顶级业务编号 |
| param.secondBusinessId | 正向二级业务编号 |
| param.rollBackSecondBusinessId | **回滚专用二级业务编号**（与正向台账区分） |
| param.site / key / domain | 站点 / 签名密钥 / 域 |
| param.platformSource / accountGroup / pointsType / tenantId | 平台来源 / 账户组 / 豆类型 / 租户 |
| param.userVisible | "我的京豆"是否可见 |

### 京豆商品扩展 se_ware_custom（表）

[doc/sql/jingbean.sql:1-3；消费 SendJingBeanHandler.java:122,127]

| 字段 | 含义 |
|------|------|
| ext_param | 豆池配置 JSON |
| per_ware_number | 每件商品发豆数 |

### 豆池信息 JingBeanPool（查询返回 DTO，真相在京豆服务侧）

[JingBeanPool.java:11-27]

| 字段 | 含义 |
|------|------|
| businessId | 豆池业务ID |
| isMarketing | 营销豆标识 |
| effectiveDays | 有效期天数 |
| startDate / endDate | 生效/失效日 |
| issueNumber | 发行量 |
| balance / totalBalance | 当前/总余额 |

### 京豆请求体 JPeasRequest（对外 DTO）

[JingBeanFacadeServiceImpl.java:58-80]

pin / amount / sn(uuid) / orgId / businessBill1(兑换单ID) / businessBill2(商品业务ID) / signature / secondBusinessId 等。

> 兑换主数据表 se_ware / se_ware_coupon / se_ware_custom 为标准 CRUD，本知识库不展开。
> **京豆余额、交易明细、过期分桶不在本仓**——查京豆域（marketingbeans data-model.md：marketing_bean / marketing_bean_detail / UserAccounts 分桶）。
