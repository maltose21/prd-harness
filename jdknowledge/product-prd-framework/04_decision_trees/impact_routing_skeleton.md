# 影响面路由骨架

## 必问判断

1. 是否涉及京豆/积分/权益资产变化。
2. 是否涉及正向、逆向或历史数据修正。
3. 是否影响多个业务域或多个仓。
4. 是否需要运营配置、灰度、回滚或对账。
5. 是否依赖缺失源码仓；当前 `asset`、`asset-shop` 缺源码则标 `BLOCKED`。

## 输出

```yaml
primary_capability: <能力>
primary_domain: <域>
supporting_domains: []
required_system_facts: []
blocked: []
```
