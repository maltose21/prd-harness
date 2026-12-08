# jingbean_erp 核心数据模型与状态机（data-model）

> 单应用数据模型/状态机事实层。来源：docs/training/arch-analysis/07-jingbean_erp.md（§5/§8）+ 源码核实。
> 保留全部字段说明、枚举值与代码常量，供内部验证。

## 核心表结构

### BusinessAccounts（豆池主表）
| 字段 | 业务含义 |
|------|---------|
| Balance | 豆池当前可用余额（额度池，非用户余额） |
| TotalBalance | 累计额度（历史累计追加总额） |
| Type / SubType | 业务分类（一级/二级业务类型） |
| BeginDate / EndDate | 豆池有效期 |
| AlarmBalance / BeanAlarm / AlarmStatus / AlarmType / AlarmEmail / AlarmPhone | 报警阈值/开关/状态/类型/收件邮箱/收件电话 |
| forceBalance | 强制余额 |
| poolManage | 启用池状态 |
| is_marketing / marketing_effective_days / relation_bean_pool_id | 营销标识 / 营销有效天数 / 关联普通池 |
| points_type / tenant_id / site | 积分类型 / 租户 / 站点（多租户） |
| expire_unit / expire_rule / expire_setting_code | 过期单位 / 过期 corn 规则 / 过期设置类型 |
| FirstDeptId / SecondDeptId | 一级/二级部门归属 |
| 证据 | `mysql/BusinessAccount.xml:7-39,171-183` |

### CallerBusiness（调用方授权表）
| 字段 | 业务含义 |
|------|---------|
| CallerId + BusinessId | 调用方+业务联合标识（组合唯一） |
| AuthorizeKey | 授权密钥（DES3 加密存储） |
| PessimisticUserBalance | 悲观余额标志 |
| AuthorityInterface | 已授权接口权限位（"\|"分隔，存权限码集合） |
| site / points_type / tenant_id | 站点/积分类型/租户 |
| 证据 | `CallerBusiness.xml:6-15,52-55` |

### CallerManage（调用方注册表）
| 字段 | 业务含义 |
|------|---------|
| id | 调用方标识 callerId |
| CallerErp | 调用方 ERP（唯一） |
| 证据 | `JingbeanManagerServiceImpl.java:291-300` |

### transactionuuid（调拨防重表）
| 字段 | 业务含义 |
|------|---------|
| uuid | 主键（去重，重复触发主键冲突） |
| createDate | 创建时间 |
| 证据 | `TransactionUuid.xml:6-8` |

### allocatbalancedetail（调拨明细）
| 字段 | 业务含义 |
|------|---------|
| transactionCode | =uuid（关联本次调拨） |
| businessAccId | 豆池标识 |
| amount | 操作金额（源池负、目标池正） |
| userErp / memo | 操作人 / 备注 |
| 证据 | `AllocatBalanceDetail.xml:47-49`；`JingbeanManagerServiceImpl.java:401-417` |

### beanPoolShare（费用分摊）
| 字段 | 业务含义 |
|------|---------|
| uuid | 分摊批次 |
| firstDeptId / secondDeptId / percent / state | 一二级部门 / 分摊比例 / 状态 |
| org_type / org_id / org_name | 组织维度分摊 |
| points_type / tenant_id / site | 多租户维度 |
| 证据 | `mysql/BusinessAccount.xml:142-145` |

### PointInfo（积分类型，商业化）
| 字段 | 业务含义 |
|------|---------|
| pointName | 积分类型名称（唯一） |
| pointStatus | 状态（1 启用 / 0 停用） |
| pointFlag | 标志位 Map（JSON，含是否支持换 Pin） |
| remarks | 备注 |
| 证据 | `PointInfoRpcFacadeImpl.java:162-191` |

### UseRuleDetail + UseRuleDetailLog（使用规则 + 变更日志，商业化）
| 字段 | 业务含义 |
|------|---------|
| name / desc / status | 规则名称（唯一）/ 描述 / 状态（0 未启用 / 1 启用） |
| buId / md5 | 业务单元 / 内容指纹 |
| shop / brand / category / company List | 店铺/品牌/品类/公司维度配置 |
| 证据 | `UseRuleDetailServiceImpl.java:235-258` |

### Approval（审批记录）
| 字段 | 业务含义 |
|------|---------|
| id / status / uuid(=bizNo) / type / subType | 审批标识 / 状态 / 交易号 / 类型 / 子类型 |
| 证据 | `ApprovalServiceImpl.java:144-246` |

### Activity / ActivityConcernPerson（活动 + 关注人，报警用）
| 字段 | 业务含义 |
|------|---------|
| activityId / applicant.email+erpId / concernPerson.email | 活动 / 申请人 / 关注人（主动报警收件人） |
| 证据 | `ActivityAlarmServiceImpl.java:81-154` |

---

## 状态机 / 枚举

### 审批状态机（ApprovalInfo.status）
| 值 | 状态 | 进入/动作 |
|----|------|----------|
| 1 | 申请/待审 | 隐式初始态（add 创建时不显式置） |
| 2 | 审批通过 | 触发豆池同步（追加或新建）；status=2 由审批动作层传入，approve() 内部 setStatus(2) 已注释 |
| 3 | 驳回 | **终态**，仅更新审批记录不动豆池 |
| 4 | 修改通过 | 同 2，触发豆池同步 |

终态：2/4（已同步豆池）、3（驳回）。证据 `ApprovalServiceImpl.java:185-215,221`；通过态的 status=2 来源见动作层 `ApprovalAction.java:387-390`（approve() 内 `//approvalInfo.setStatus(2)` 已注释，2 由请求绑定传入），驳回 198、修改通过 212。

### 报警状态（BusinessAccounts.AlarmStatus）
- `0` 可报警（未报警） ↔ `1` 已报警；**追加额度时重置为 0**（恢复可报警）。证据 `mysql/BusinessAccount.xml:164,194`。

### 使用规则状态（UseRuleDetail.status）
- `0` 未启用（草稿） → `1` 启用；**启用后编辑受限**（仅允许改名称/描述并生成字段对照日志）。证据 `UseRuleDetailServiceImpl.java:124-138`。

### 营销标志（BusinessAccounts.is_marketing）
- `0` 普通豆池 ｜ `1` 营销豆池（营销豆池含 marketing_effective_days、relation_bean_pool_id 关联普通池）。证据 `BusinessAccount.java:71-82`。

### 接口权限位（InterfaceAuthorityEn，方法名→权限码）
发豆=1、扣豆=2、余额=3、明细=4、强扣=5、回滚=6、统计=7、查交易=8、明细无计数=9、汇总明细=10、退单=11、查过期明细=12、查未退过期豆=13、逆向=14、营销豆已过期=15、营销豆即将过期=16、冻结=17、取消冻结=18、冻结使用=19、取消冻结使用=20、查账户列表=21、查可用账户列表=22。证据 `InterfaceAuthorityEn.java:14-122`。

> ⚠️ 历史遗留映射偏差：`ConstantUtil` 内同名常量与 `InterfaceAuthorityEn` 口径不一致——FREEZE/CANCEL_FREEZE 同为 "25"、FREEZE_USE="19"、CANCEL_FREEZE_USE="20"，而 InterfaceAuthorityEn 中 freeze=17/cancelFreeze=18。存在权限码映射风险。证据 `ConstantUtil.java:80-88`。详见 common-risks.md。

### 响应码（JingbeanEnum）
`0000` 成功 / `0001` 失败 / `0002` 未知异常 / `0003` 参数非法 / `0004` 缓存扣减失败 / `0005` 缓存增加失败 / `0006` 超出豆池余额 / `0007` 豆池不存在 / `0008` 参数为空 / `00010` 参数错误。证据 `JingbeanEnum.java:7-43`。

### 报警类型（BusinessAccounts.AlarmType）
`1` 邮件 / `2` 短信 / `3` 邮件+短信全报警。证据 `BusinessAccountAlarmServiceImpl.java:32-37`。

### 过期配置（ExpireUnitEn / ExpireSettingTypeEn）
- 过期单位：`1` 天 / `2` 周 / `3` 月 / `4` 季度 / `5` 年。
- 过期设置类型：`1` 使用入参自定义（配合 expire_rule corn 规则）。
- 证据 `ExpireUnitEn.java:13-18`；`ExpireSettingTypeEn.java:12`；`mysql/BusinessAccount.xml:36-38`。

### 积分类型状态/标志（PointStatusEnum / PointFlagEnum）
- 状态：`1` 启用(start) / `0` 停用(stop)。证据 `PointStatusEnum.java:7-9`。
- 是否支持换 Pin：`reSetPin=1` 支持，空/其他不支持；**初始化后不可修改**。证据 `PointFlagEnum.java:15,60-68`。

---

## DB 层并发/一致性保护（SQL 行级条件）

| 机制 | 行为 | 证据 |
|------|------|------|
| 源池扣减保护 | 仅当 `Balance - 扣减额 >= 0` 才更新（DB 层防扣成负，行级条件保证并发安全） | `mysql/BusinessAccount.xml:185-187` |
| 追加保护 | Balance/TotalBalance 同步累加，要求 `TotalBalance + 追加额 >= 0`，并重置 `AlarmStatus=0` | `mysql/BusinessAccount.xml:156-169` |

> 边界澄清：本仓数据模型是**豆池（预算额度池）**台账，与 marketingbeans 的用户账户/营销豆批次（marketing_bean）是不同层级——后者是用户个人京豆资产，前者是活动预算闸门。
