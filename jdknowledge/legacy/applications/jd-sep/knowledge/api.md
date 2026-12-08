# jd-sep 接口契约（api）

> 单应用真实接口事实层。来源：16-jd_sep.md §3/§7 + jd-sep 源码逐行确认。
> 技术名（类名/方法名/JSF 别名）仅作 file:line 证据；PRD 产出遵循全文业务语言。

## 核心 Service 入口（jd-sep 侧）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| SevenFreshSupplier | 七鲜业务线京豆查/扣/回滚（旧版渠道适配范本） | BR-SEP-001/002/003/004/005 |
| JdGreenScoreServiceImpl | 青绿计划直连京豆查/扣/回滚 | BR-SEP-001/003/004/008 |
| ScoreAdapterNewSupplier | 新版积分中台适配层（京豆 jingDouSupplier 继承） | BR-SEP-023/024 |
| JingDouSupplier | 京豆渠道 Supplier（场景白名单守门） | BR-SEP-009/010 |
| SupplierHolder | 6 渠道路由编排（新旧 Supplier 切换） | BR-SEP-009/011 |
| JingBeanFacadeServiceImpl | 发豆（积分换豆）+ 豆池信息查询 | BR-SEP-006/025/026 |
| JingBeanServiceImpl（web-client） | 青绿端余额/流水/即将过期查询 | BR-SEP-007/008/022 |
| SendJingBeanHandler | 发豆异步任务处理器 | BR-SEP-013/014/015 |
| ScoreRollBackHandler | 积分回滚异步任务处理器 | BR-SEP-018/019 |
| CancelExchangeServiceImpl | 取消兑换 + 回滚类型分流 | BR-SEP-020 |

## 京豆四大操作（消费方核心调用语义）

SEP 作为京豆消费方，对京豆服务（JPOS）只有四个动作，**扣减与发放是两个独立接口**（入参的操作类型枚举在京豆场景下无实际意义）：[SevenFreshSupplier.java:80-81,97-101]

| 动作 | 调用方法 | 成功判定 | 幂等键 |
|------|---------|---------|--------|
| 查余额 | jingBeanJsfFacade.balanceBeans | 返回 0000 且 data 非空 | uuid（随机） |
| 扣减 | jingBeanJsfFacade.consumeBeans | 0000 或 0004 均成功 | 兑换单 uuid（sn） |
| 发放 | jingBeanJsfFacade.incomeBeans | 0000 或 0004 均成功 | 兑换单 uuid（sn） |
| 回滚 | jingBeanJsfFacade.rollbackeBeans | 0000 或 0004 均成功 | 新 uuid，sn 仍=兑换单 uuid |

[SevenFreshSupplier.java:41,45,66,98,100,154；JdGreenScoreServiceImpl.java:39,43,76,117,172]

## 兑换扣减主流程调用链（以七鲜为例）

```
业务线触发兑换（SepExchangeOutService）
  → ExchangeServiceImpl 编排兑换单
  → SupplierHolder 按业务组路由到对应 Supplier（京豆=jingDouSupplier；新旧由 scoreNewSupplier 开关切换）
  → SevenFreshSupplier.operationScore(business, exchange, SUBTRACT)
      → buildRequest：从 DUCC jingBeanTenant 按 businessGroup 匹配豆池配置，
        填 callerId/businessId/secondBusinessId/site/key/pin/amount，
        签名 = MD5(callerId_businessId_pin_key)
      → jingBeanJsfFacade.consumeBeans（JSF → JPOS 京豆扣减）
      → 返回 0000(首次成功) / 0004(幂等成功) 均视为成功
  → 扣减状态置"已扣减"(ScoreOptStatus=3)
```

[SevenFreshSupplier.java:79-124,177-214；ScoreOptStatusEnum.java；SupplierHolder.java:188-195]

## 兑换失败/取消回滚调用链（两步法）

```
兑换失败/取消触发
  → ExchangeServiceImpl：若店铺"是否扣减积分"开启，插积分回滚任务 + 扣减状态置"待回滚"(4)
  → ScoreRollBackHandler 扫描执行：
      ① 前置幂等校验：已回滚(5)直接成功返回；必须处于待回滚(4)态才执行
      ② SevenFreshSupplier.rollBackScore：
         - 先用兑换单 uuid 再扣一次（确认已扣减/命中幂等 0004）
         - 成功后用【新 uuid】调 rollbackeBeans，但 sn 仍设为兑换单 uuid
         - secondBusinessId 替换为配置的 rollBackSecondBusinessId（与正向台账区分）
      ③ 回滚成功 → 扣减状态置"已回滚"(5)；
         若兑换单"取消中"且支付方式为积分 → 同步置"已取消"
```

[ScoreRollBackHandler.java:77-122,159-173；SevenFreshSupplier.java:126-169,199-201]

## 积分换豆（京豆作为商品）发放调用链

```
用户兑换"京豆"商品（ExchangeWareType=18）
  → 生成发豆任务 SEND_JING_BEAN(22)，handler=sendJingBeanHandler
  → SendJingBeanHandler 异步扫描执行：
      - 发豆金额 = 每件发豆数(perWareNumber，se_ware_custom 静态配置)，代码未做 ×件数/×数量 乘法
      - uuid = 兑换单 uuid；businessBill1=兑换单ID、businessBill2=商品业务ID
      - 备注为空时默认"积分兑换京豆"，按 userVisible 控制"我的京豆"可见性
      → JingBeanFacadeServiceImpl.incomeBeans → jingBeanJsfFacade.incomeBeans（JSF → JPOS 发豆）
  → 发豆失败：任务仍标记 SUCCESS（不阻塞），但落一条兑换失败结果任务（PRODUCE_FAILED + FAIL_SEND_JING_BEAN），由结果任务驱动后续库存/积分回滚
```

[SendJingBeanHandler.java:58-82,91-112,120-131；JingBeanFacadeServiceImpl.java:56-94；ExchangeWareTypeEnum.java:49]

## 核心入参出参（业务语言）

**京豆操作请求（消费方→京豆服务）**：
- 入参：用户标识(pin) + 操作金额(amount) + 幂等流水号(sn=兑换单uuid) + 调用方编号(callerId) + 业务编号(businessId/二级业务编号) + 站点(site) + 签名(signature)。回滚另传新流水号 + 回滚专用二级业务编号。
- 出参：操作结果码（0000 成功/0004 幂等成功/其他失败）+ 返回数据（余额/交易号）。

**积分换豆发放请求**：
- 入参：用户标识 + 发豆金额(每件发豆数 perWareNumber，无乘法) + 兑换单uuid + 兑换单ID + 商品业务ID + 备注 + 可见性。
- 出参：发放结果 + 错误码。

**即将过期查询请求**：
- 入参：用户标识 + 业务类型（映射豆类型）+ 固定租户上下文(tenantId=1024/buId=301)。
- 出参：即将过期京豆明细列表 + 过期总额。

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 青绿计划端（小程序/H5） | UserController（web-client） | 查积分/流水/过期 | UserController.java:102,148,260 |
| 各业务线（七鲜/伊藤/PLUS/店铺会员） | SepExchangeOutServiceImpl | 触发兑换→扣/发京豆 | SepExchangeOutServiceImpl.java |
| 运营端（shop/man） | WareCustomAddHandler | 配置京豆商品触发豆池校验 | WareCustomAddHandler.java:470-476 |

发起（作为调用方，全部 JSF）：
| 调用方(jd-sep) | 被调方 | 场景 | 来源 |
|---------------|--------|------|------|
| SevenFreshSupplier / JdGreenScoreServiceImpl | 京豆服务（JPOS）京豆操作接口 | 查/扣/发/回滚 | SevenFreshSupplier.java:66,98,100,154 |
| JingBeanFacadeServiceImpl | 京豆服务 豆池查询接口（带 token） | 豆池信息/余额 | JingBeanFacadeServiceImpl.java:96-130 |
| JingBeanServiceImpl | 京豆服务 过期积分查询接口 | 即将过期明细 | JingBeanServiceImpl.java:160-215 |
| ScoreAdapterNewSupplier | 积分中台 积分适配服务 | 新渠道查/扣/发/回滚 | ScoreAdapterNewSupplier.java:75-216 |

> **3 个物理豆池 / 4 个 JSF 接入点**（dou 与 jingBeanPool 同映射 ztcs，故 4 个 JSF consumer bean 落在 3 个物理豆池）：jingBeanJsfFacade=xstore-history-data（七鲜历史豆池）、jdGreenJingBeanJsfFacade=points-qinglv-lf（青绿）、douJingBeanJsfFacade=ztcs（积分换豆发放）、jingBeanPoolJsfFacade=ztcs（豆池查询，带 token 鉴权）。[bean 定义 spring-config-jsf-consumer.xml:173-186（web-soa）；别名取值散落各 module application.properties——web-man:53 jpos.jsf.group=xstore-history-data、:88 jpos.jsf.group.jdGreen=points-qinglv-lf、:187 jpos.jsf.group.dou=ztcs、:188 jpos.jsf.alias.jingBeanPool=ztcs]

> **调用方式**：京豆/积分中台/CRM/VOP/权益/支付均为 JSF；京豆发豆/回滚异步解耦走**内部任务表 + Worker 扫描**（不走 MQ）；部分跨系统通知走 JMQ（见 events.md）。
