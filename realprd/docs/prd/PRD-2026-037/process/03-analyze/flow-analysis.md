# 真实生成流程

## 按全局时间排序的调用
| 时间 | 形态 | 名称 | 结果 | 证据 |
|---|---|---|---|---|
| 2026-10-29T09:03:44.027Z | Agent | Explore | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:65 |
| 2026-10-29T09:43:12.955Z | Skill | card-extract-pipeline | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:155 |
| 2026-10-29T09:43:29.939Z | Skill | card-knowledge-loader | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:168 |
| 2026-10-29T09:46:48.753Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:278 |
| 2026-10-29T09:46:48.841Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:279 |
| 2026-10-29T09:47:35.476Z | Skill | card-question-router | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:301 |
| 2026-10-29T09:47:35.496Z | Skill | card-scope-filter | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:302 |
| 2026-10-29T09:52:06.722Z | Skill | card-draft-pipeline | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:334 |
| 2026-10-29T09:54:22.615Z | Skill | card-solution-design | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:391 |
| 2026-10-29T10:00:44.375Z | Skill | card-prd-writer | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:434 |
| 2026-10-29T10:00:44.465Z | Skill | card-solution-reviewer | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:435 |
| 2026-10-29T10:04:20.119Z | Skill | neat-freak | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:457 |
| 2026-10-30T02:58:27.307Z | Skill | card-extract-pipeline | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:549 |
| 2026-10-30T03:09:19.110Z | Skill | card-knowledge-loader | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:757 |
| 2026-10-30T03:10:20.630Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:768 |
| 2026-10-30T03:11:33.523Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:786 |
| 2026-10-30T03:12:11.655Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:795 |
| 2026-10-30T03:14:20.144Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:824 |
| 2026-10-30T03:17:04.645Z | Skill | verification-before-completion | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:840 |
| 2026-10-30T03:20:18.865Z | Skill | neat-freak | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:874 |
| 2026-10-30T03:36:59.287Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1011 |
| 2026-10-30T03:50:34.884Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1065 |
| 2026-10-30T08:02:39.353Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1536 |
| 2026-10-30T08:18:08.309Z | Skill | card-question-router | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1685 |
| 2026-10-30T08:21:11.213Z | Skill | card-reality-gap-checker | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1737 |
| 2026-10-30T08:30:42.609Z | Skill | card-scope-filter | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1744 |
| 2026-10-30T08:32:21.790Z | Skill | neat-freak | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1756 |
| 2026-10-30T08:32:43.963Z | Skill | card-scope-filter | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1773 |
| 2026-10-30T08:38:52.565Z | Skill | card-solution-design | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1798 |
| 2026-10-30T08:39:39.124Z | Skill | card-knowledge-loader | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1843 |
| 2026-10-30T08:40:53.468Z | Skill | card-solution-reviewer | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1862 |
| 2026-10-30T09:10:51.011Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:1908 |
| 2026-10-30T09:29:21.354Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2114 |
| 2026-10-30T09:58:27.100Z | Agent | general-purpose | 失败 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2277 |
| 2026-11-02T09:31:06.417Z | Skill | card-prd-writer | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2462 |
| 2026-11-02T09:33:28.983Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2495 |
| 2026-11-02T09:35:20.785Z | Skill | card-draft-pipeline | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2562 |
| 2026-11-02T09:39:48.348Z | Agent | general-purpose | 失败 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2615 |
| 2026-11-02T09:42:24.708Z | Skill | neat-freak | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2618 |
| 2026-11-02T09:48:53.050Z | Agent | general-purpose | 失败 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2718 |
| 2026-11-02T09:51:44.856Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2721 |
| 2026-11-02T10:19:24.483Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2886 |
| 2026-11-02T10:57:51.509Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:2980 |
| 2026-11-02T11:41:23.440Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:3076 |
| 2026-11-02T12:12:12.332Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:3158 |
| 2026-11-02T12:12:12.764Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:3159 |
| 2026-11-04T14:31:47.153Z | Agent | general-purpose | 成功返回 | 3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl:3720 |
| 2026-11-05T07:18:27.401Z | Agent | Explore | 成功返回 | d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:36 |
| 2026-11-13T07:19:54.001Z | Skill | card-draft-pipeline | 失败 | d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:2803 |
| 2026-11-13T07:20:08.230Z | Agent | general-purpose | 成功返回 | d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:2805 |
| 2026-11-13T07:21:16.688Z | Agent | general-purpose | 成功返回 | d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:2834 |
| 2026-11-13T07:26:31.666Z | Agent | fork | 成功返回 | d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:2921 |
| 2026-11-13T09:25:21.263Z | Agent | fork | 成功返回 | d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl:3564 |

## 阶段摘要
| 时间/阶段 | skill 调用+次序 | PM 关键输入 | 产出/偏差 |
|---|---|---|---|
| 原始提取 | 真调extract→knowledge→scope | 指定RealPRD | 取BRD及现状 |
| 方案与撰写 | 真调solution→review→draft | 要求继续至交付 | 独立Writer首稿 |
| 失败恢复 | API失败＋draft入口失败 | 多次进度/继续 | 恢复后本地交付 |
| 图文与聚焦 | 主流程修订＋图文验证 | 原图、规则、少重复 | V3/V4；云端V4 |
| 范围收口 | 主流程修订V5 | 暂停两项；超市一档 | 只留活跃供给 |
| 连续表达 | 主流程修订V6 | 余额只是条件 | 64状态表达等价 |
| 列表与兜底 | 主流程修订V7 | 调用时刻全符合合计 | 10模拟例；非生产 |

## 实际链路
```text
需求与BRD
  → 真调提取、知识、范围
  → 真调方案、审核、撰写
  → API/技能入口失败与恢复
  → 首稿与图文补齐（用户纠偏）
  → 主流程聚焦规则及云端V4
  → 业务后补范围V5
  → 连续规则V6
  → 列表汇总、短兜底V7
  → 本地验证（未获业务验收）
```

## 循环与边界
用户纠偏12轮，重复集中于精简、图文、规则表达。真调管线发生多次，不证明V5至V7又跑过具名完整流程。
API 429两条同因恢复，stream失败与Unknown skill各一事件。通用助手24次工具返回21成功3失败，Explore2/2、fork2/2；内部失败不能由工具成功率排除。
V7只有本地静态/图文与模拟验证，未借用V5独立审核，也不是生产样例。
完整统计和loop候选保留scan.json；重复助手可属拆任务或质量闭环，不能一概判返工。
