# P2 能力输入契约

每个仓 P2 完成后，至少提供一条能力候选，写入 `p2-capability-inbox.yaml`。

## 字段

```yaml
- capability_id: ""
  capability_name: ""
  business_description: ""
  primary_repo: ""
  supporting_repos: []
  domain: ""
  source_facts:
    - applications/<仓>/system_facts/<文件>
  upstream: []
  downstream: []
  confidence: source_backed
  p4_routing_notes: ""
```

## 约束

- `source_facts` 必须指向 P2 新提取文件。
- 不能指向 `legacy/`。
- 缺源码仓只能登记为 `BLOCKED`，不能补能力描述。
