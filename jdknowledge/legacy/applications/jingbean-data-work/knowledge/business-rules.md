# jingbean-data-work 业务规则（权威正文）

> 本文件为 BR 权威副本。BR ID 前缀 **BR-DW-**（data-work），全库唯一，与 BR-INC/CSM/BAL/POP/ACT 无重叠。
> ⚠️ 注意与 **BR-DBW-**（jingbean.dataBack.worker，另一应用）视觉相近但为不同前缀，勿混淆。
> 来源：仓库源码逐条复核（2026-06-29，~/jd-repos/jingbean-data-work，全 28 类 Read+codegraph 验证）。
> 全文业务语言为主；锚点列为 ClassName.method（内部代码引用，不写行号；PRD 输出不出现）。
> 置信度：高=代码可读且确定；中=部分推断；待验证=无法确认。

## 收支拆分与落账（split_ledger）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-01 | 落账幂等键 = 用户pin + 交易号 直接字符串拼接（无分隔符）；台账侧据此识别同一笔交易重复到达 | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |
| BR-DW-02 | 收支方向判定：交易金额 > 0 记为收入；金额 ≤ 0（含 0）走 else 记为支出（0 落支出分支） | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |
| BR-DW-03 | 豆种拆分：普通豆额 = 交易总额 − 营销豆额；营销豆额取自流水营销豆金额字段 | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |
| BR-DW-04 | 营销豆额缺失（null）按 0 处理（则普通豆额 = 总额）；交易金额本身不做 null 兜底，缺失会空指针异常→重投 | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |
| BR-DW-05 | 支出分支(交易金额≤0)：总额沿用交易金额原符号(≤0)，营销额按源值透传、普通额=总额−营销额；代码不取绝对值，三值正负由源数据决定（非代码强制全负） | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |
| BR-DW-06 | 多租户字段回退：积分类型缺省=0、站点(buId)缺省=301、租户缺省=1024（值来自部署配置 incomeExpend.handlerMessage.default.*） | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |
| BR-DW-14 | 台账返回成功(0000)或重复(0004)均判为成功；其余返回码抛异常→MQ 重投 | IncomeExpendServiceImpl.handle / MarketingBeansResultEn | 高 |
| BR-DW-24 | 日维度落账不设置统计类型(statType)，由组装空缺向台账透传（仅月重跑从月表读 stat_type 回填）；收支六值字段为正负互斥（收入分支只填收入三值，支出分支只填支出三值，另一组为 null） | IncomeExpendServiceImpl.buildUserStatisticsRequestDTO | 高 |

## 去重与并发控制（dedup_lock）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-07 | 消息去重：以消息业务号(mqBusinessId) SETNX 抢占成功才处理；抢占失败=重复消费，记录错误并跳过（不重复累加统计、不重投） | IncomeExpendMqListener.handleMessageCommon | 高 |
| BR-DW-08 | 去重键 TTL 48 小时；正常流程在 finally 删除该键，48h 仅为进程异常崩溃时的兜底窗口 | JimdbKeyEn.INCOME_EXPEND_REPEAT / IncomeExpendMqListener.handleMessageCommon | 高 |
| BR-DW-09 | 用户级互斥锁：以"账户号+pin" SETNX 抢占，抢占失败视为该用户并发→删去重键后抛异常（保证可重投重试，不静默丢弃） | IncomeExpendMqListener.handleMessageCommon | 高 |
| BR-DW-10 | 互斥锁 TTL 40 秒（远短于去重键 48h，避免锁悬挂阻塞后续处理） | JimdbKeyEn.INCOME_EXPEND_SINGLE_EXE_LOCK | 高 |
| BR-DW-11 | 处理异常时 catch 与 finally 均删去重键与锁键再抛出，避免"未删 key 即重试"被自身去重误拦 | IncomeExpendMqListener.handleMessageCommon | 高 |
| BR-DW-25 | 抢占用 set(key,value,timeout,SECONDS,false) 单命令原子（末参为"是否要求 key 已存在"=false，即不存在才写=NX 语义）；Redis 异常时 catch 返回 false（视为抢占失败），不区分"重复"与"基础设施故障" | JimdbUtil.setNXAndEx | 高 |

## 双源路由（source_routing）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-12 | 双源路由由部署配置 incomeExpend.handlerMessage.type 决定：1=主站京豆(JSON 直接反序列化)，2=B商城与宠粉币数据台账(binlog 逐列解析)；同一实例只处理一种源 | IncomeExpendMqListener.buildJingbeanSysmessEntity / IncomeExpendHandlerMessageTypeEn | 高 |
| BR-DW-13 | 配置的处理类型非 1/2 时抛异常拒绝处理（防误配静默丢数据），无第三态 | IncomeExpendMqListener.buildJingbeanSysmessEntity | 高 |
| BR-DW-23 | 商业化源仅取变更后镜像列(afterColumns)解析；变更类型(insert/update/delete 事件序号)读入 operType 字段但不参与任何过滤/分支 | IncomeExpendMqListener.buildJingbeanSysmessEntity | 中 |
| BR-DW-26 | 列名匹配大小写不敏感(find caseSensitivity=false)；任一列缺失返回 null，数字列经 IntegerUtil/LongUtil null 安全转换(可空)；但 amount 缺失→下游 longValue() 空指针，createdate 缺失→SimpleDateFormat.parse(null) 组装时即空指针（两处非对称硬失败，均重投） | IncomeExpendMqListener.getVal / CollectionsUtil.find | 中 |

## 时间段过滤（time_filter）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-15 | 过滤开关关闭时全部消息放行（默认开关 false、范围 "-1,-1"），过滤仅用于数据迁移/清理场景主动丢弃；命中范围者跳过不落账（continue，非重投） | IncomeExpendMqListener.checkFilterIncomeExpendMq / DuccConfig | 高 |
| BR-DW-16 | 过滤开关开启但时间范围非法（空/无逗号/交易日期为 null）时抛异常拒绝处理（不静默放行） | IncomeExpendMqListener.checkFilterIncomeExpendMq | 高 |
| BR-DW-17 | 过滤范围 4 态（按交易创建日期判定，-1=无穷）：[-∞,+∞]全丢；[-∞,end]早于 end 丢；[begin,+∞]晚于 begin 丢；[begin,end]区间内丢 | IncomeExpendMqListener.checkFilterIncomeExpendMq | 高 |
| BR-DW-18 | 过滤边界用严格小于(compareTo<0)，恰好等于边界时间的消息不被过滤（保留落账） | IncomeExpendMqListener.checkFilterIncomeExpendMq | 中 |
| BR-DW-27 | 过滤时间格式 yyyy-MM-dd HH:mm:ss 解析失败时静默返回 null（DateUtils 吞异常），后续 -1,+∞ 分支用 null 做 compareTo 会空指针；诊断接口可预检格式 | IncomeExpendMqListener.checkFilterIncomeExpendMq / DateUtils.parseDate | 中 |

## 月维度重跑补录（month_rerun）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-19 | 月维度重跑只调台账"仅新增"接口(save)，不调"保存或更新"，已存在记录不会被覆盖（只增不改） | ReRunIncomeExpendMonthServiceImpl.handle / UserStatisticsRpcImpl.saveUserStatistics | 高 |
| BR-DW-20 | 月维度无消息去重、无互斥锁，逐行直接落账，依赖台账侧幂等键(unique_key)去重；返回非 0000/0004 抛异常→重投 | UserMontStatDrcMqMessageListener.handleMessage / ReRunIncomeExpendMonthServiceImpl.handle | 高 |
| BR-DW-21 | 月维度账户号为空或字面量字符串 "null"（不分大小写）时不回填该字段 | UserMontStatDrcMqMessageListener.handleMessage | 高 |
| BR-DW-28 | 月维度收支六值/统计类型/站点/租户/积分类型直接 Long/Integer.parseInt 解析（无 null 兜底），来源列缺失或非数字会数字格式异常→MQ 重投；与日维度可空兜底不对称 | UserMontStatDrcMqMessageListener.handleMessage | 高 |

## 日期解析（date_parsing）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-22 | 月维度日期按 yyyyMM 解析；商业化源 binlog 交易日期按 yyyy-MM-dd HH:mm:ss；过滤范围时间同后者格式 | DateUtils.parseDateMonth / DateUtils.parseDate | 高 |

## 运维诊断（ops_tool）

| ID | 规则（业务语言陈述，已对代码验证） | 锚点（ClassName.method） | 置信度 |
|----|------------------------------------|------------------------|--------|
| BR-DW-29 | 运维查询接口返回过滤开关状态/时间段配置及格式预检结果：仅检查格式（"-1"放行，其余按 yyyy-MM-dd HH:mm:ss 校验），只读不改配置，与实际过滤逻辑分离（诊断口径独立于落账） | DuccToolController.getFilterIncomeExpendMqConfig | 高 |

---

## 备注

- **覆盖**：29 条 BR（原 23 条复核：BR-DW-05 修正"全负"为"符号随源数据"、BR-DW-25 修正 set 末参为布尔 false(非字面 NX)、BR-DW-26 补 createdate 缺失第二空指针源；新增 BR-DW-24~28，对抗复核再补 BR-DW-29 运维诊断接口）。
- **新增**：BR-DW-24（日维度不设 statType + 收支字段正负互斥）、BR-DW-25（SETNX 故障即抢占失败）、BR-DW-26（列名大小写不敏感+null 链+双空指针源）、BR-DW-27（过滤格式吞异常空指针）、BR-DW-28（月维度无 null 兜底、与日维度不对称）、BR-DW-29（运维过滤配置诊断接口，只读）。
- **dead/unused**：UserStatisticsRpc.updateUserStatistics 全仓无消费方调用（仅接口定义+impl 自身，对应 UMP 键 USER_STATISTICS_RPC_UPDATE 仅此死方法触发）；UmpKeyEn.USER_STATISTICS_RPC_QUERY 键全仓零引用；DbRuleUtils（分库分表）仅 UserMontStatDrcMqMessageListener import 但方法体未用；本仓不持库不发 MQ。
- **本仓 BR 性质**：均为"数据任务处理口径"规则（拆分/去重/路由/过滤/补录），不含对外业务决策；与发放(BR-INC)/消费(BR-CSM)/余额(BR-BAL)/POP(BR-POP)/活动(BR-ACT)无 ID 重叠。

## 关联知识

- 职责边界 → responsibilities.md
- 接口契约 → api.md
- 事件契约 → events.md
- 数据模型与枚举 → data-model.md
- 历史风险 → common-risks.md
- 产品认知 → product-cognition.md
