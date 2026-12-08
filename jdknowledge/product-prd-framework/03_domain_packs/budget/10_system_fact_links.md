# 10 系统事实链接

| 能力 | 主仓 | 辅仓 | system_facts 路径 | 状态 |
|---|---|---|---|---|
| 京豆活动预算/业务账户与财务同步 | `jingbean_erp` | `jifen-soa`、`newadmin.jpos` | `applications/jingbean_erp/system_facts/responsibilities.md`；`applications/jingbean_erp/system_facts/business-rules.md`；`applications/jingbean_erp/system_facts/capabilities.md` | P2 已重提，能力映射见 `capability-map/p2-capability-inbox.yaml` |
| 活动规则运营后台衔接 | `newadmin.jpos` | `jingbean_erp` | `applications/newadmin.jpos/system_facts/responsibilities.md`；`applications/newadmin.jpos/system_facts/business-rules.md`；`applications/newadmin.jpos/system_facts/capabilities.md` | 跨域引用，用于活动资料归属判断 |
| 用户发扣豆衔接 | `jifen-soa` | `jingbean_erp` | `applications/jifen-soa/system_facts/responsibilities.md`；`applications/jifen-soa/system_facts/capabilities.md` | 跨域引用，用于阻断 budget 越界写账本规则 |
| 豆池预警调度衔接 | `jpos.work` | `jingbean_erp`、`newadmin.jpos` | `applications/jpos.work/system_facts/responsibilities.md`；`applications/jpos.work/system_facts/business-rules.md`；`applications/jpos.work/system_facts/capabilities.md` | 跨域引用，用于预警发送边界判断 |
