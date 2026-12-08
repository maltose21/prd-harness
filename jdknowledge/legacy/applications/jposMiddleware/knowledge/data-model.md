# jposMiddleware 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层（域：sep / 对外 SOA 中间件门面）。来源：arch-analysis §5/§8 + DAO Mapper + 枚举源码 file:line。
> ⚠️ 本仓**不持有用户积分账户/余额/流水/营销豆批次**——那些物理表在下游 marketingbeans（见 applications/marketingbeans/knowledge/data-model.md）。本仓本地库仅持有**规则类数据**（豆池活动规则 + 抵扣规则）。

## 本地核心表（仅规则类，DAO 5 个 Mapper）

### activity_rule（豆池/活动规则表，ActivityRuleMapper）

发放/扣减的前置依赖配置，门面层 SoT。

| 字段 | 含义 |
|------|------|
| businessId | 豆池ID / 业务ID |
| site | 场 / buId |
| tenantId | 租户 |
| pointsType | 积分类型 |
| key | 签名密钥 |
| callerId | 调用方标识 |
| activityStatus | 活动状态（仅进行中可操作） |
| startDate / endDate | 活动时间窗 |
| issueThresholdNumber | 单次发放阈值上限（≠0 时校验） |
| riskLevel | 风控等级（空或 6=全部用户放行） |
| accountRuleMd5 | 账户规则 MD5（逆向场景解析 accountNo 用） |
| accountGroup | 账户分组（ALL=平台规则） |
| useRuleDetail | 使用规则明细 |

> 证据：ActivityRule 引用遍布 BeanActivityRuleValidator、JingBeanRuleInterceptor、JingBeanCommonRpcServiceImpl.java:886-894。带两级缓存（Guava 本地 + Redis/Jimdb），ActivityRuleServiceImpl.java:146-174。[BR-JPOS-057]

### rule_expression（抵扣规则表达式表，RuleExpressionMapper）

| 字段 | 含义 |
|------|------|
| siteId / pointsType | 站点 / 积分类型（一期统一按积分类型枚举归一） |
| channelId | 渠道（-1=兜底规则） |
| ruleType | 规则类型：0=类目黑名单 / 1=常规规则 |
| ruleExpression | 抵扣规则表达式 |

> 证据：BeanDeductionRuleQueryApiImpl.java:148-163。[BR-JPOS-034/036/037]

### channels（渠道表，ChannelsMapper）

| 字段 | 含义 |
|------|------|
| siteId / pointsType | 站点 / 积分类型 |
| channelId | 渠道标识 |
| status | 渠道状态：0=关闭（直接返回空规则） |

> 证据：BeanDeductionRuleQueryApiImpl.java:65-77。[BR-JPOS-035]

### 其余两表

- **activity_rule_log（ActivityRuleLogMapper）**：豆池/活动规则变更审计日志。
- **activity（ActivityMapper）**：活动元数据。

> arch-analysis §8 注：仅从 Mapper 接口与调用方推断字段，未读 MyBatis XML（SQL 细节）。

## 状态机 / 枚举

### 豆池（活动）状态 ActivityStatus

| 状态 | 可否操作 |
|------|---------|
| ONGOING（进行中） | 是（唯一可操作态） |
| 非进行中 | 拒绝（ACTIVITY_STATUS_INVALID） |

> 操作前还需校验当前时间在 startDate~endDate 之间。证据：BeanActivityRuleValidator.java:54-58；JingBeanRuleInterceptor.java:79-81。[BR-JPOS-003]

### 使用规则开关 SwitchEn（ENABLE / DISABLE）

```
DISABLE ──启用──> ENABLE   （允许）
ENABLE  ──禁用──> DISABLE   （禁止，状态单向）
```

> 已启用的使用规则不允许改回禁用。证据：UseRuleDetailServiceRpcImpl.java:556-558。[BR-JPOS-050]

### 退款结果码 RefundCodeEnum（终态码）

| 码 | 含义 | 性质 |
|----|------|------|
| 1001 | 未发豆 | 终态（同 SKU 查到 0 条发放流水） |
| 1002 | 发豆异常 | 终态（同 SKU 查到 >1 条发放流水，不处理） |
| 1003 | 应扣数量异常 | 终态（剩余 SKU 数 < 0） |
| 1004 | 已扣减 | **幂等终态**（传 refId 且已存在扣减流水） |
| 1005 | 成功 | 终态 |
| 1006 | 接口异常 | 终态 |
| 1007 | 强扣接口异常 | 终态（强扣失败，整单回滚标记由逆向方重试） |

> 证据：RefundCodeEnum.java:9-19（已实证：值与含义完全一致）。[BR-JPOS-011/013/014/015]

### 站点↔积分类型枚举 PointsTypeToSiteEnum

| pointsType | 名称 |
|-----------|------|
| 0 | 京豆（JD_COM） |
| 1 | 宠粉币 |
| 2 | 喜豆（京喜拼拼 JX_PINPIN） |
| 3 | 区区币（QUQUGOU） |
| 4 | 极速京东金币（EXTREME_JD） |
| 5 | 泰国积分（JD_TH） |
| 6 | 印尼积分（JD_ID） |
| 10000 | 兑欧商业化积分（DUI_OU） |
| 10001 | 宜宾 B2C（YB_B2C） |

> 证据：PointsTypeToSiteEnum.java:13-40（已实证：枚举值与 site 映射一致）。用于未传 pointsType 时按 site 反查、抵扣规则站点归一。[BR-JPOS-019/033/036]

### 平台场枚举 BmallAcrossBuEnum

- buId=456 为平台场；是否启用平台场概念由 DUCC `platformBuSwitch` 控制（默认 false，关闭时平台场判定恒为 false）。证据：BmallAcrossBuEnum.java:9,31-38；DuccJposBizConfig.java:188-189。[BR-JPOS-023]

### 冻结使用类型 TransTypeEnum.FREEZE_SUPPORT_USE_TYPE

- 冻结使用支持的 useType 子集（扣减 / 回退），其余拒绝；useType 必填、originTransCode（原流水）必填。证据：FreezeValidator.java:12-25。[BR-JPOS-039]

## 关键配置开关（DUCC 命名空间 jingbean > points-sep-biz-soa > prod-jpos）

| 开关 | 作用 | 默认 | file:line |
|------|------|------|-----------|
| platformBuSwitch | 平台场概念总开关 | false | DuccJposBizConfig.java:188-189 |
| expireIsStop | 普通豆预估过期查询降级（开启返回 0） | — | DuccJposBizConfig.java:137-138 |
| enforceConsumeAccountsLimit | 强扣账户数上限 | — | DuccJposBizConfig.java:108-109 |
| awardLimitBeanLogs | 单笔发放打印审计日志阈值 | 20000 | DuccJposBizConfig.java:56-58 |
| extendValueLength | 扩展字段长度上限 | 2048 | DuccJposBizConfig.java:140-142 |
| reverseBusinessIds | 逆向已发豆累加白名单业务ID | — | JingBeanCommonRpcServiceImpl.java:794-803 |
| bmall.refund.system | B 商城支持退款的系统标识列表 | — | DuccJposBizConfig.java:155-156 |
| jos.income/consume/balancePermissionConfig | JOS 授权账号→pointsType 豆池授权 | — | DuccJposBizConfig.java:162-183 |
| riskCacheIsStop / riskCoinCacheIsStop / riskThaiCacheIsStop | 标准/拍币/泰国风控开关 | — | DuccJposBizConfig.java:39-52 |
| userExpireBeansQueryflag | 用户年底过期豆查询降级（0关/1开） | — | DuccJposBizConfig.java:96-97 |
| param.pointsType（XML 开关） | =1 时强制校验 tenantId+pointsType，否则默认 1024/枚举推断 | — | JingBeanParamInterceptor.java:51-52,315-340 |
