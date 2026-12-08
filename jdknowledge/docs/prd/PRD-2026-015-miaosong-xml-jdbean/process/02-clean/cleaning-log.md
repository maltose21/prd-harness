# 清洗记录

- 排除系统上下文压缩摘要：round 3（line 591）、round 10（line 1383）均为 “This session is being continued…”，非真人。
- 排除自动重试：round 19（line 2590 “重试”）为自动重试触发。
- round 11-17 的“继续”为长对话续跑放行，无信息量，归 other。
- duplicate_human_message_count=0，无去重扣减；correction_candidate 中 line 591/1383 为系统摘要误判，仅 line 2500 为真纠错，语义判定下实际纠错为 4 轮。
