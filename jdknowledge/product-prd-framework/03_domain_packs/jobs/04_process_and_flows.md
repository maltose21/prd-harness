# 04 流程与链路

## 正向流程

- 普通豆过期扣减：年度/区间调度触发 → 查询普通豆余额 → 构造过期扣减请求 → 批量并发扣减 → 更新年度过期记录 → 发送通知或记录消息；来源：`applications/points-expire/system_facts/business-rules.md`、`applications/points-expire/system_facts/events.md`、`docs/training/raw-prds/00-京豆大盘规则-0401.txt`。
- 活动和豆池预警：定时扫描活动、到期时间、豆池余额和预警开关 → 命中规则后向活动关注人/负责人发送咚咚或邮件 → 写活动告警状态；来源：`applications/jpos.work/system_facts/business-rules.md`、`applications/jpos.work/system_facts/common-risks.md`、`docs/training/raw-prds/08-活动豆池提醒邮件发送人同步.md`。
- 失败任务补偿：查询失败或锁定任务 → 限定任务范围 → 解锁或重置为初始化 → 重发消息/重跑任务 → 成功后更新状态并清理成功数据；来源：`applications/jingbean.dataBack.worker/system_facts/business-rules.md`、`applications/jingbean.dataBack.worker/system_facts/events.md`。
- 收支统计：消费京豆流水消息 → 按消息规则过滤 → 构造用户收支统计实体 → 保存或更新用户统计/月度统计 → 支持按月份回跑；来源：`applications/jingbean-data-work/system_facts/business-rules.md`、`applications/jingbean-data-work/system_facts/events.md`。

## 逆向流程

- 过期扣减回滚：按原过期批次定位扣减记录 → 校验历史余额快照和流水 → 执行回滚 → 保留批次、月份、用户和原因；来源：`applications/jbeanAccount/system_facts/business-rules.md`、`applications/jbeanAccount/system_facts/common-risks.md`。
- 任务执行失败：执行失败或同步失败 → 记录失败原因 → 进入重试或人工解锁 → 重跑后更新成功/失败终态；来源：`applications/jingbean.dataBack.worker/system_facts/business-rules.md`、`applications/points-expire/system_facts/common-risks.md`。
- 统计漏数修复：先定位被过滤、漏消费或月份范围 → 回跑指定月份/范围 → 保存或更新，不新增重复统计；来源：`applications/jingbean-data-work/system_facts/business-rules.md`、`applications/jingbean-data-work/system_facts/common-risks.md`。

## 异常与补偿

- 批量过期扣减首次失败不是终态，必须进入重试和对账；来源：`applications/points-expire/system_facts/business-rules.md`、`applications/points-expire/system_facts/common-risks.md`。
- 解锁、重置和回跑必须限定任务、用户、批次、日期或月份范围；来源：`applications/jingbean.dataBack.worker/system_facts/common-risks.md`、`applications/jingbean-data-work/system_facts/common-risks.md`。
- 活动提醒受活动状态、时间窗口、关注人邮箱和预警开关影响；来源：`applications/jpos.work/system_facts/business-rules.md`、`applications/jpos.work/system_facts/common-risks.md`。
- 过期查询请求字段缺失会影响结果，客服/前台展示必须写查询条件和可查范围；来源：`applications/newsoa.jpos/system_facts/common-risks.md`、`docs/training/raw-prds/03-客服运维查询工具优化.md`。
