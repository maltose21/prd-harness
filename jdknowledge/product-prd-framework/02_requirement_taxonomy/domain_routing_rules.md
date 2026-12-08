# 业务域路由规则

## 路由目标

识别需求涉及哪些业务域、哪个是主域、哪些是辅助域，并生成最小知识包。

## 7 个现有域

- `finance`：京豆核心资产与账务相关能力。
- `budget`：预算与额度管控。
- `jobs`：定时任务、迁移、过期、数据作业。
- `board`：数据看板与前端展示。
- `sep`：商业化积分/SEP 相关下游消费方能力。
- `shoppingbeans`：购物返京豆相关能力。
- `mall`：积分商城与兑换消费侧能力。

## 路由输出

```yaml
primary_domain: <主域>
supporting_domains: []
candidate_repos: []
blocked_repos: []
why: <业务语言说明>
evidence_needed:
  - applications/<仓>/system_facts/
```
