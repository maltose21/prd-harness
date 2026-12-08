# 证据映射

| 结论 | 权威来源 | 原始坐标/产物 |
|---|---|---|
| 范围/真人消息 | source-inventory、scan.json | 原会话3/89/339/745/756/794/1261/1292/1391行；截止1491 |
| 8=2+0+6 | dialogue-summary.json | dialogue_check.py与rounds/excluded完整覆盖 |
| 首份完整初稿 | initial-v1.0.md | 原会话239行Write与临时快照全文相等；非extract |
| 7.1%/52.4% | adoption-summary.json v2 | 3/42、22/42；39个非逐字逐项判定；changed4再次核全文 |
| 耗时 | scan.json time_cost | 活跃2.97、5块、跨度41.13；共享、估算 |
| 去重usage | native-audit.json | 198响应、396块；audit_transcript.py可复算；同身份字段一致 |
| 两轮返工 | 两份同层备份、当前final、修订记录 | v1.0→v1.1→v1.2；用户1292/1391行 |
| 30知识Read与索引 | native-audit实际动作 | 146–563行；query-cards命令548行；独立明细kb-inventory.md |
| 源码粒度 | delivery-revision-20261029.md | 29–31行两仓构造，一单一品；不是全积分商城永远单SKU |
| 审核0/10 | independent-review-retries-20261028.json | 启动9+恢复1；valid_complete_reviews=0 |
| 工具成功率≠审核成功 | scan skill_sequence/agent_stats与异步通知 | general-purpose 10/13工具返回成功，但完整审核0/10 |
| 外部契约仍未核 | knowledge-context与当前§4 | 字段传递/消费生效环节联调；不能说实现验证完毕 |
| 结构化hook不可得 | scan hooks_fired空 | hook_blocks=0仅当前记录格式下，不能抵消工具拒绝事实 |
| memory噪声 | 原扫描slugs、更新工具记录 | 技能/临时路径不是记忆；反馈更新不等于生成前命中 |
| 内容判定/参考分 | 后续组件JSON和脚本 | 过程账不重复判多SKU/异常/字段规则内容；合并只搬结果 |

知识明细另列kb-inventory.md（含所有30个实际文件、检索词/定位/用途/缺口），不以原kb_files正则提及当真实读取。
所有复算命令见01-collect/raw-scan-notes.md；数据缺失不填0，参考分不证明实际省时。
