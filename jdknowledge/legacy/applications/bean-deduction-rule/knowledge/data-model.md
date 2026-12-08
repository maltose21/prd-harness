# bean-deduction-rule 核心数据模型与状态机

> 单应用数据模型/状态机事实层。来源：arch-analysis §5/§8 + 源码（RuleDetail.java、各 Enums）逐行确认。
> 保留全部枚举值与代码常量，技术名仅供内部验证。

## 核心表结构

> 持久化以本仓 `bean_deduction_rule_detail` 等配置表为 SoT；运行态规则表达式分发真源在下游 jingbean 核心（见 responsibilities.md SoT 注）。

### bean_deduction_rule_detail（站点抵扣规则配置表，RuleDetail）
| 字段 | 含义 |
|------|------|
| id | 主键 |
| siteId | 站点标识 |
| ruleName | 规则名称 |
| actualDeductionRatio | 实物抵扣比例（1,100] |
| actualDeductionAmount | 实物最低实付金额（1~9个9） |
| actualEnableAmount | 实物最低启用金额（1~9个9） |
| actualEnableBeans | 实物最低启用豆量（1~9个9） |
| virtual*（virtualDeductionRatio 等） | 虚拟物品对应字段（同实物各项的虚拟版） |
| ruleType | 规则类型：-1兜底规则(永远生效) / 0普通规则(需绑渠道) |
| deductionType | 抵扣类型（见下枚举） |
| exchangeRate | 兑换比率（1 元当地币 = 多少京豆） |
| status | 启用/禁用 |

> 证据：RuleDetail.java:28-36（@TableName("bean_deduction_rule_detail")）；字段约束 BeanDeductRuleEditJsfFacadeImpl.java:165-208。

### RuleExpression（规则表达式，domain.RuleExpression）
| 字段 | 含义 |
|------|------|
| siteId / channelId | 站点 / 渠道 |
| ruleExpression | QlExpress 表达式串（如 userMark==0） |
| priority | 优先级（见状态机） |
| result | JSON：含 exchangeRate / lowerLimit / lowerEnableAmount / deductionRatio / deductionType / deductionAmount |
| ruleDetailId | 关联 bean_deduction_rule_detail.id |

### UserRuleDetail / BindingUser（用户专属规则 + pin 绑定）
| 表 | 字段 |
|----|------|
| UserRuleDetail | siteId / channelId / ruleName / deductionRatio / deductionType / status |
| BindingUser | userRuleDetailId / userPin / yn；缓存 key=siteId_channelId_pin |

### Wares（商品标黑名单）
| 字段 | 含义 |
|------|------|
| siteId / channelId | 站点 / 渠道 |
| waresFlag / waresFlagValue | 商品标键 / 值（写入即生成屏蔽表达式 waresFlag==flag_value，优先级 0，挂兜底渠道 -1） |

> 其余运营配置/日志表：Sites / Channels / Categorys / VenderIds / EnjoyValues / Manager / OperationLog / BindingUserLog。

## 状态机 / 枚举

### 抵扣方式 deductionMode（client/constant/Constants.java:21-26）
| 值 | 名称 | 语义 |
|----|------|------|
| 1 | 整单 DEDUCTION_MODE_ONE | 任一 SKU 命中黑名单 → 整单不可用 |
| 2 | 部分 DEDUCTION_MODE_TWO | 仅排除命中 SKU 并扣减订单金额（主站需站点配置与入参同时=2） |

### 规则优先级 priority（client/constant/Constants.java:28-43）
| 值 | 语义 |
|----|------|
| -1 | 站点抵扣方式（最高优先级） |
| 0 | 屏蔽规则 |
| 1 | 兜底 + 普通用豆规则 |
| 2 | 组套子品规则 |

### 抵扣类型（两套，编码一致语义文案不同 —— 写 PRD 必须分清来源）
| 编码 | client SDK（DeductionTypeEnums） | 配置层 common（DeductionTypeEnums） |
|------|--------------------------------|-----------------------------------|
| 0 | 最高比例抵扣 MAXIMUM_PERCENTAGE_DEDUCTION | 最高比例 DEDUCTION_RATIO |
| 1 | 最低实付抵扣 MINIMUM_PAID_DEDUCTION | 最高实付 DEDUCTION_PAID |

> 证据：client/emuns/DeductionTypeEnums.java:4-6；common/enums/DeductionTypeEnums.java:11-12。BR-DED-06/07。

### 规则类型 ruleType
| 值 | 名称 | 语义 |
|----|------|------|
| -1 | 兜底规则 | 永远生效；抵扣类型固定 0 最高比例不可调；仅兜底规则可改兑换比率 |
| 0 | 普通规则 | 需绑渠道 |

> 证据：RuleDetail.java:90-92；RuleDetailManagerImpl.java:190-203。BR-DED-21。

### 账户分组 AccountGroup（B商城豆种，AccountGroupEnums.java:11-15）
| 值 | 名称 |
|----|------|
| 0 | 品牌（品牌豆） |
| 1 | 品类（品类豆） |
| 2 | 全品（平台/通用豆） |
| 3 | 品牌+品类（取交集：同时命中品牌且命中任一级品类才可抵） |
| 4 | 公司专属（公司豆） |

### 用户身份 userMark（UserMarkEnums.java:4-6）
| 值 | 语义 |
|----|------|
| -1 | 全部 |
| 0 | 首单用户 |
| 1 | 非首单用户 |

> 新人标识解析：从 userInfoFlag 第 54-55 位截取（substring(54,55)）。BR-DED-10。

### 屏蔽类型 DeductionFilterEnums（屏蔽链优先级，DeductionFilterEnums.java:43-111）
| 优先级 | 名称 | 语义 |
|--------|------|------|
| -1 | BWSJ_WARE_FLAG | 百万商家 C 店标（三字段 venderBizid##companyType##venderColType 拼接，缺值 @@ 占位，一标多值逗号拆分） |
| 0 | WARE_FLAG | 商品标 |
| 1 | CATEGORY | 类目 |
| 2 | VENDER_ID | 商家 |

> 屏蔽链按优先级依次执行，命中一个即 break 阻断该 SKU。BR-DED-04/44。

### SKU 可抵扣标识 usableDeductionFlag（屏蔽链终态打标，RuleRunnerCommonServiceV1.java:360-372）
| 值 | 语义 |
|----|------|
| 0 | 不可抵 |
| 1 | 可抵 |

### 规则/绑定生效状态
- yn：0 删除 / 1 有效（YnEnums）
- status：启用 / 禁用（EnableAndDisableEnums）
- 缓存补偿 Job 按 规则 yn / 绑定 yn / 规则 status 决定加删缓存（UserRulePinCacheWorkServiceImpl.java:235-253）

### 表达式规则类型 ExpressionRuleType（ExpressionRuleTypeEnums）
| 值 | 语义 |
|----|------|
| 21 | 商品标识 |
| 22 | 商品标识多标表达式 |

### 抵扣结果码 ResultEnums（终态码，client/emuns/ResultEnums.java:11-37）
完整码表见 business-rules.md BR-DED-48。异常终态：9000 接口被降级 / 9999 系统异常。

### 积分类型→站点映射 PointsTypeToSiteEnums（common，:7-23）
| 积分类型 | 站点 |
|---------|------|
| 0 京豆 | 301 |
| 2 喜豆 | 325 |
| 2 区区币 | 330 |
| 4 极速金币 | 320 |
| 5 泰国积分 | 1 |
| 6 印尼积分 | 4 |

> 注：pointsType 为空返回原站点；不在枚举内返回 null。落地仍以京豆 301 为主，其余积分种归各自业务域。BR-DED-50。

## 缓存键与 TTL（JimDB，JimdbKeyEnums.java:6-15）
| 键 | TTL | 用途 |
|----|-----|------|
| DEDUCT_USER_RULE_PIN_MAP（siteId_channelId_pin） | 24 小时 | 用户 pin 规则 Hash 缓存 |
| 加规则锁 | 150s | 新增用户规则分布式锁（前缀 DEDUCT_ADD_USER_RULE_） |
| 绑 pin 锁 | 150s | 绑定 pin 分布式锁 |

> 规则缓存键：cache_bean_deduction_rule_expression_key_（common/constant/Constants.java:150）。
