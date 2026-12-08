# 知识库精修设计（基于全量代码摸排）

> 日期：2026-07-09
> 触发：PM 要求「以代码为准更新知识库，蒸馏调用链路/术语/配置计算规则，服务 skill 引用」
> 结论前置：全量摸排 24 仓 956 条 BR 后，**库本身准确率 98.4%，代码时间差对 BR 零影响**。本次不是「重建/大更新」，是三块**精修**。

---

## 1. 摸排事实（为什么方案是精修而非重建）

24 个应用逐条回 `~/jd-repos` 当前源码核对（读方法体，非 grep 存在性），24 agent 并行 + 低分仓对抗复核：

| 指标 | 值 |
|------|-----|
| BR 总数 | 956 条 |
| 整体吻合率 | **98.4%** |
| deviation（细节偏差） | 13 处（11 处有明确 BR 号 + fin-point-mall 2 处待定位） |
| stale（失效锚点） | **0** |
| unverifiable（找不到代码） | 0 |
| 100% 吻合的仓 | 14 / 24 |

关键结论：
- **0 个失效锚点** → 956 条锚点方法全部存在于当前代码，代码新鲜度对 BR **零影响**（推翻了「代码落后需大量重验」的初始担心）。
- 13 处 deviation **无一是硬逻辑错**，全是措辞/锚点指向/行为方向的细节偏差。
- **术语缺口是真且大**：6 个非 finance 域（budget/jobs/board/sep/mall/shoppingbeans）零术语文件；各仓报告了大量代码级黑话未收录。
- responsibilities.md 普遍准，但多个仓残留旧 file:line 锚点与重构前路径（core/architecture），与已去行号的 business-rules.md 风格不一致。

---

## 2. 做什么 / 不做什么

### 做（三块精修）

| 块 | 动作 | 依据 |
|----|------|------|
| **A. 修 15 处 BR deviation** | 按源码证据直接改各仓 business-rules.md（人工版 /sync-core，唯一允许写代码真相层的路径） | §3 清单 |
| **B. 分域建 glossary** | 6 个非 finance 域各建 glossary.md 收本域黑话；finance glossary 扩充各仓新黑话 | §4 |
| **C. 强化 skill 引用索引** | 校准 knowledge-loader 映射表（补关键词/消费方触发条件/24 应用全覆盖），同步 CLAUDE.md 加载清单 | §5 |

### 不做

- ❌ 不补 missingRules（源码有但 BR 没采的边缘分支/运维端点/死代码）——只登记进《覆盖缺口台账》(§6)，本次不写入 BR。
- ❌ 不新建重复索引文件（knowledge-loader 表已是单一真相源，方式 A）。
- ❌ 不重跑全量蒸馏、不动 14 个 100% 吻合仓的 BR。
- ❌ 不改 responsibilities 的 SoT 判断（判断都对），仅在 B/C 顺带时可选清理旧锚点（非本次强制项）。

---

## 3. 块 A：13 处 BR deviation 修正清单（施工图）

> 11 处有明确 BR 号 + 源码证据 + 建议改法（即摸排 agent 的 suggestedFix，已逐条核对可信）。fin-point-mall 2 处 agent 只报了计数未展开，执行前回源码定位。

| # | 应用 | BR | 偏差性质 | 改法 |
|---|------|-----|---------|------|
| 1 | marketingbeans | BR-BAL-011 | 锚点方法名指错类（正文对） | 锚点改 `SingleExpireTaskServiceImpl.expireMarketingBean` → `SingleExpireTaskServiceImpl.singleExpireHandle`；idSet 分支保留 `SingleExpireServiceImpl.singleExpireHandle`；注明 `expireMarketingBean` 属 ExpireTaskServiceImpl（分库扫描调度），勿混淆 |
| 2 | pop-bean-man | BR-POPM-034 | status 枚举义 + ext 语义错 | status=已完成(STATUS_CONSUME=4)非「消费」；ext 存本次扣减主/副账户金额拆分(mainSum/subSum)，非扣后余额快照 |
| 3 | jingbean_erp | BR-BGT-017 | 状态字段来源错 | 分摊比例由调用方传入；状态在建池 SQL 写死 0（初始态），入参 state 在 createActivity 路径不生效 |
| 4 | points-expire | BR-EXP-033 | 过滤窗口实际未生效 | 删除「按更新/创建时间窗口筛选活跃账户」；实为逐分表全量扫描（queryForUserList 中 gtDate/ltCreateDate 已注释，task 传入为死参），再对每 pin 聚合三库流水 |
| 5 | jbeanAccount | BR-JBA-10 | 「读侧兼容旧key」已废 | 改为「旧 key 读取已在 queryExprieJposHbase/Step4Action 注释废弃，读侧现只认 lyb_{去年}_{pin} 前缀」 |
| 6 | jd-sep | BR-SEP-007 | 错误文案非三路径通用 | 青绿/web-client 无匹配抛 'no pool config...'；七鲜路径无匹配走空配置 NPE 抛 '操作七鲜积分时构造请求对象失败'；勿统一为 'no pool config' |
| 7 | jposMiddleware | BR-JPOS-010 | 「阈值取自XML非DUCC」错 | 阈值经 XmlConfig 门面读取，底层实为 DUCC 配置（enforceConsumeAccountsLimit） |
| 8 | jposMiddleware | BR-JPOS-054 | 同上 | 删「非DUCC」，改为经 XmlConfig 门面读取的 DUCC 配置（awardLimitBeanLogs，默认20000） |
| 9 | jposMiddleware | BR-JPOS-068 | 「默认放行」实为异常阻断 | getDefaultExtension 返回 null，无匹配扩展 checkRisk(null) 触发 NPE 被 catch 成 SYSTEM_EXCEPTION（阻断非放行）；补 TH 扩展在风控配置缺失时拒绝(FALSE) |
| 10 | dispatchsvc | BR-DSP-039 | 举例的 co-fire 不成立 | 保留「多 mapper 串行」机制；改例：DB 同步键源表 b2b_rebate_bean_ext（映射到 user_info），ES 同步键 user_info，二者不同源表触发、不在同一条变更共同命中 |
| 11 | shoppingbeans | BR-SHOP-017 | 「抛异常中断」实为吞掉 | 改为「触发 UMP 报警并发风控监控 MQ；异常被方法内 catch 吞掉，不中断本单后续计算与发放」 |
| 12-13 | fin-point-mall | 待定位（2处） | agent 报 deviation=2 但未展开 | 执行前回 `~/jd-repos/fin-point-mall` 源码定位这 2 处，按证据修正 |

---

## 4. 块 B：分域 glossary（术语补全）

### 结构
```
domains/finance/knowledge/glossary.md   （现有 54 条，扩充）
domains/budget/knowledge/glossary.md    （新建）
domains/jobs/knowledge/glossary.md      （新建）
domains/board/knowledge/glossary.md     （新建）
domains/sep/knowledge/glossary.md       （新建）
domains/mall/knowledge/glossary.md      （新建）
domains/shoppingbeans/knowledge/glossary.md （新建）
```

### 各域黑话来源（摸排 terminologyGaps 已产出，直接落表）
- **finance 扩充**：marketingbeans（MarketingOperateTypeEn 1-6、有界豆池三开关、退豆降级开关组）、pop-bean（beanConsumerRisk/beanSendWay/ignoreAuth/sourceType m·s）、pop-bean-man（filerType 双义陷阱/srcCode=111）、jingbean-core（yearEndExpireStop/calcYearIndex%5/各分布式锁key）、jifen-soa（10大降级开关/魔法businessId 16863/secondBusinessId 10118·10128）、bean-deduction-rule（usableDeductionFlag/PROTOTYPE_TAG=3/enjoyValues/substring(54,55)）、jingbean-binlake（daPanFan聚宝盆/shadowSku影分身/resetPin）
- **budget**：pessimisticUserBalance、relationBeanPoolId、poolManage、forceBalance、AlarmStatus/Type、expire_setting_code
- **jobs**：京享值201分风控线、自营/POP阈值10亿、三库标识常量、DUCC开关全家桶（points-expire/jbeanAccount/newsoa/jpos.work/data-work 各批）、statType 哨兵（部分在 board）
- **board**：statType 下划线哨兵模板（`____`/`______` 等，下划线数是载重值）、Redis key前缀族、IsStatus1/2/3、plusType 100/200/300、阶梯档位列名族（ratio_num_1~15 等）
- **sep**：sep.new.white.bisiGroupList、三豆池facade别名(ztcs/points-qinglv-lf/xstore-history-data)、chinaMobileSupplier/CRM_SHOP、platformBu/priorNormal、华冠cardNo路由、tenantId=1024/orgId=6魔法默认
- **mall**：兑鸥(DUIOU)pointsType=10000+site=339、藏经阁cjg=2012、se_ware*表名族、SELF_MARKET、txIdPre前缀、ScoreSourceGroupEnum(DUI_OU=102/MARKET=100/CJG=101)、术语订正「兑鸥」vs「兑欧」
- **shoppingbeans**：sendPay位图(1023/1024)、聚宝盆CORNUCOPIA_REPETITION=99、userMark substring(16,19)身份码、EJbeansType非连续编码、autoCollectToken日期hash闸

### 格式
沿用 finance glossary 三列表（业务术语｜业务定义｜易混淆点），每条标来源 `[代码验证]`。跨应用黑话（如聚宝盆同时在 binlake/shoppingbeans）在 finance 表收主条，域表可指针引用。

---

## 5. 块 C：强化 skill 引用索引

### 现状
`common/skills/knowledge-loader/SKILL.md` 已有「能力→主应用→上下游→product-cognition→关键词」映射表（覆盖 7 域）。这是引用索引的现有单一真相源，不新建文件。

### 强化动作
1. **补全关键词**：把摸排暴露的高频业务词补进 Keywords 列（如「京采豆/B2B返利」→dispatchsvc、「兑鸥/藏经阁/通兑」→point-shop-sep、「兑换订单/权益」→fin-point-mall）。
2. **消费方触发条件显式化**：sep/mall 域现在触发条件模糊（「涉及用京豆兑换/返豆消费场景才加载」），改为可判定的关键词命中规则。
3. **24 应用全可命中自检**：确保每个应用都有至少一条关键词能路由到，无孤儿应用。
4. **同步 CLAUDE.md**：「知识库加载」段的按需加载清单与 knowledge-loader 表对齐（避免两处漂移）。
5. **glossary 加载规则更新**：draft/extract 无条件加载 finance glossary，涉及非 finance 域时加载对应域 glossary。

---

## 6. 块 D：覆盖缺口台账（登记，不修）

各 survey 的 missingRules 汇总成一份 `_meta/coverage-gaps.md`，记录「源码有但 BR 未采」的规则，供 PM 后续按需消费。**本次不写入 BR**。典型条目：
- pop-bean：transferBean 中转发放执行链、createPlanMarketingPool 的 COMMON/DIRECT 类型门限
- jingbean-core：无感换货虚拟余额算法(dynamicCalcBeanBalance)、退款超发普通豆/营销豆未拆分校验(TODO)
- newadmin.jpos：createTargetActivity 定向活动创建（第三条写路径）、updateIssueThresholdNumber 不走OA的直写路径
- marketingbeans：回滚优先级抢占(canPriorityProcess)、余额重算第三变体
- jposMiddleware：queryExpirePointsList 7天过期列表降级链、豆池 transfer/authUpdate 管理操作
- （其余仓 missingRules 全量收录）

---

## 7. 执行顺序与验证

1. **A（改15处BR）** → 改完 grep 各 BR 号确认改到位，产出 diff 清单给 PM。
2. **B（建6域glossary+扩finance）** → 每条黑话回源码二次确认字段名/枚举值无误再写。
3. **C（强化索引）** → 改完做「24应用关键词命中」自检，无孤儿。
4. **D（缺口台账）** → 纯登记，最后落 `_meta/coverage-gaps.md`。

验证标准：
- A：15 处全部有源码行号对应，PM 审 diff 通过。
- B：6 域 glossary 存在，术语条数覆盖各仓 terminologyGaps 主要项。
- C：knowledge-loader 表每个应用可被至少一个关键词路由命中。
- 硬规则守卫：A 是唯一写 business-rules 的动作（人工 /sync-core，从代码写）；B/C/D 不碰代码真相层。

---

## 8. 不确定 / 待 PM 定

- missingRules 是否真的全部只登记不补？（当前设计：只登记。若 PM 认为某几条核心分支必须进 BR，可加进 A 的范围）
- responsibilities 旧锚点清理是否本次做？（当前设计：非强制，B/C 顺带时可选）
