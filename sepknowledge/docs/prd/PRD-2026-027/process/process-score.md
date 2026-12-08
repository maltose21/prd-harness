# 过程扣分 · PRD-2026-027

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 14

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| ai_expression_corrected | 1 | 3 | 3 | |
| structure_wrong | 1 | 5 | 5 | |
| env_failure | 7 | 56 | 6(触及封顶) | |

- **PE-EXPR-1**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第1次,本次-3,该类实扣3):原会话1292行：这部分看不懂，说白了不就是调通下的时候明确传入那个字段吗；03-analyze/root-cause-table.md RC1。只计表达不再同句重复计啰嗦。

- **PE-STRUCT-1**(交付结构不符模板(缺章/错位),第1次,本次-5,该类实扣5):原会话1292行：为什么标题是1246，35呢；完整初稿章节1/2/4/6，03-analyze/root-cause-table.md RC3。

- **PE-ENV-1348**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):原会话1348行：API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minute","code":429,"message":"访问限制","status":"RATE_LIMIT"},"requestId":"17932435527683b67952124f9433b9f25e7a913975139","result":null}（https://zero-router.jd.com/llm/proxy/v1/responses?runId=467ce2e1-93ff-443a-93bd-0b7d88bf99b0&engine=claude）；仅027修订窗口的主线程故障，非AI可控。

- **PE-ENV-1405**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):原会话1405行：API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minute","code":429,"message":"访问限制","status":"RATE_LIMIT"},"requestId":"1793243952686118bb30687d24e2aa7d4e2e5b29b980e","result":null}（https://zero-router.jd.com/llm/proxy/v1/responses?runId=ac68344c-afb8-4967-8f81-a761b70721d7&engine=claude）；仅027修订窗口的主线程故障，非AI可控。

- **PE-ENV-1412**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):原会话1412行：API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minute","code":429,"message":"访问限制","status":"RATE_LIMIT"},"requestId":"1793243995191a1e35c74887246d288d8a90208a41b55","result":null}（https://zero-router.jd.com/llm/proxy/v1/responses?runId=ac68344c-afb8-4967-8f81-a761b70721d7&engine=claude）；仅027修订窗口的主线程故障，非AI可控。

- **PE-ENV-1445**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第4次,本次-8,该类实扣6 ⚠该类已封顶):原会话1445行：API Error: 502 net::ERR_NETWORK_CHANGED（https://zero-router.jd.com/llm/proxy/v1/responses?runId=ac68344c-afb8-4967-8f81-a761b70721d7&engine=claude）. This is a server-side issue, usually temporary — try again in a moment. If it persists, check your inference gateway (127.0.0.1:61047).；仅027修订窗口的主线程故障，非AI可控。

- **PE-ENV-1452**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第5次,本次-10,该类实扣6 ⚠该类已封顶):原会话1452行：API Error: Connection to the API was lost (StreamTruncated). This is usually temporary — try again.；仅027修订窗口的主线程故障，非AI可控。

- **PE-ENV-1472**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第6次,本次-12,该类实扣6 ⚠该类已封顶):原会话1472行：API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minute","code":429,"message":"访问限制","status":"RATE_LIMIT"},"requestId":"1793244238339209ec20142a34a0a8d1dfa2258dbc237","result":null}（https://zero-router.jd.com/llm/proxy/v1/responses?runId=ac68344c-afb8-4967-8f81-a761b70721d7&engine=claude）；仅027修订窗口的主线程故障，非AI可控。

- **PE-ENV-1480**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第7次,本次-14,该类实扣6 ⚠该类已封顶):原会话1480行：API Error: Request rejected (429) · {"error":{"cause":"tokens limit for minute","code":429,"message":"访问限制","status":"RATE_LIMIT"},"requestId":"179324428192199a0fa15cf27484e99759543d1f992b3","result":null}（https://zero-router.jd.com/llm/proxy/v1/responses?runId=ac68344c-afb8-4967-8f81-a761b70721d7&engine=claude）；仅027修订窗口的主线程故障，非AI可控。
