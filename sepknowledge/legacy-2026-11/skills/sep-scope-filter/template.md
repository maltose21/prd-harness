# 越界过滤输出格式

```json
{
  "passed": [
    {"id": "Q-1", "question": "...", "tag": "[产品]"}
  ],
  "filtered": [
    {"id": "Q-14", "question": "...", "rule_hit": "不做支付系统", "reason": "退款资金归京东支付平台"}
  ],
  "unchanged": [
    {"id": "Q-3", "question": "...", "tag": "[业务]", "note": "非[产品]标签，不过滤"}
  ]
}
```
