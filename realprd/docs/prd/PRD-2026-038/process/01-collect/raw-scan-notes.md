# 扫描与归一化记录 — PRD-2026-038

## 执行方式

使用当前prd-process-analyzer脚本。Python以`-I`运行；通过runpy只增加已验证技能脚本及其父目录，解决隔离模式下本地包不可见的问题。

关键调用参数：

```text
scan_transcript.py normalized-generation.jsonl --until-line 976 --json
rework_trace.py <本PRD目录> --scan-json 01-collect/scan.json
```

实际完整扫描JSON：`scan.json`。首次未归一化、过晚截止的错误扫描保存在`scan-raw-before-normalization.json`，仅备查。

## usage处理

原SDK对同一assistant response多个记录复制usage，直接求和会重复。
以message.id为键只保留最后一份usage，前面的重复记录保留内容但用量置0。
压制115份重复快照，82个独立response ID，62个非零usage响应，同ID冲突0。
详见`normalized-generation.map.json`。

## 当前可信小计

- 未缓存输入34363；缓存读取6846261；缓存写入471082。
- 输入处理量合计7351706；输出48538；思考12094属于输出子集，不再相加。
- 活跃估算1.04小时，3个工作块；日历跨度23.98小时。
- 自动扫描的6个真人候选、19个文字问号候选、工具层成功率均仍需语义清洗。

不可把扫描的observed标签理解为全部费用：子助手、部分错误响应及事件分步用量仍不完整。
