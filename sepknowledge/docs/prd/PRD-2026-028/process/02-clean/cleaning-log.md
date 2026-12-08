# 清洗动作与理由

1. **分段扫描**：028 跨两个会话，且主会话内夹着 027 评估任务。按 L1–1497 / L2116–4068 两段扫 b786c64f，剔除 L1498–2115（027 评估）与 L4069+（本次评估任务），避免跨任务计数。
2. **轮次重编号**：三段 round_topics 按时间顺序合并为 1..35，原段内轮号保留 original_round，供 dialogue_check 对账。
3. **token 去重**：按 message.id 去重（同一响应多条 assistant 记录重复带 usage）。原生 raw 与去重值同时留在 token-dedup.json，报告正文用去重值。
4. **AI 提问归零**：脚本 ai_question_events 共 249 条，逐条确认全部是 `API Error: Request rejected (429)` / `502` / `400` 报文被正则当成问号命中，不是 AI 向用户提问；AskUserQuestion 真实调用 0 次。因此澄清桶计 0，不是漏判。
5. **非真人回合剔除**：子助手回传（a7a6f013 L696/769/844/1097）、skill 重调用注入（L919）、另一会话 agent-message（b786c64f L427）、4 次上下文耗尽续聊摘要（L501/1056/2174/2771）、9 条自动重试触发的「继续」（L2911~L3980）均不计为真人互动，理由逐条写在 dialogue-buckets.json 的 excluded。
6. **跨任务回合剔除**：b786c64f L1292 为 027 专属纠正（字段传参表述、章节编号、是否多 SKU），不涉及 028 内容，计入 027 不计 028；L1391 虽为 027 范围纠正，但原话直接界定 028 边界（「如果通下卡单那就另一个 prd 描述」），计入 028 纠偏。
7. **async agent 成功率修正**：seg2 三次 Agent 调用的 tool_result 仅为「Async agent launched successfully」，脚本据此判 ok=true。实际三个后台 agent 分别以 499/429/429 终止、无完整产物（revision-20261030/execution-status.json）。报告按「启动 3 次、完整产出 0 次」写，不采用脚本 success_rate=1.0。
