# 新扫描工具统计（仅入口/工具返回口径）

| 名称 | 类型 | 调用 | ok | 失败 | 脚本成功率 |
|---|---|---:|---:|---:|---:|
| card-extract-pipeline | Skill | 7 | 6 | 1 | 86% |
| card-knowledge-loader | Skill | 5 | 5 | 0 | 100% |
| card-prd-writer | Skill | 3 | 3 | 0 | 100% |
| neat-freak | Skill | 3 | 3 | 0 | 100% |
| card-draft-pipeline | Skill | 1 | 1 | 0 | 100% |
| card-prd-reviewer | Skill | 1 | 1 | 0 | 100% |
| card-solution-reviewer | Skill | 1 | 1 | 0 | 100% |
| general-purpose | Agent | 11 | 5 | 6 | 45% |
| Explore | Agent | 1 | 0 | 1 | 0% |

ok与成功率只表示工具最终返回；部分ok的子助手结果仍含429。不能从这些比例判断阶段、Writer或独立审核已完成。
完整33次调用按真实时间顺序保留于flow-sequence.json。
