# 证据映射表 — PRD-2026-027

| 报告结论 | 阶段记录来源 | transcript 证据 | 产物证据 | 复算命令/脚本输出 |
|---|---|---|---|---|
| 3 次弹窗、4 批实质追问 | `02-clean/cleaned-signals.md` | `L241/L303/L306` 弹窗；`L355/L674` 正文追问 | 无 | `scan_transcript.py --until-line 1047 --json` |
| 必问加分 3 批、风险确认 1 批、本可避免 0、漏问 2 | `03-analyze/interaction-analysis.md` | `L5/L282/L361/L680` | `extract/answers.md`、`deliver/final.md` | 同上 |
| 提问后形成“先余额、后活动、只推一张”的选卡方案 | `03-analyze/interaction-analysis.md` | `L282/L361/L680` | `extract/answers.md` Step1-3；`deliver/final.md` §3.1 | 同上 |
| 生成中纠错 0、PM 修订版结果差异 9 | `03-analyze/root-cause-table.md` | session 内无 PM 纠错候选 | PM 修订版差异比对 | 同上 + PM 修订版人工比对 |
| skill 真调用 3 个、子助手 7 个 | `03-analyze/flow-analysis.md` | skill `L18/L378/L952`；agent `L152/L157/L249/L402/L476/L614/L980` | `process/metrics.md` | `skill_sequence` / `skill_stats` / `agent_stats` |
| writer 子助手失败但工具层成功率 100% | `03-analyze/flow-analysis.md` | agent tool_result 均 ok | `process/metrics.md` “Writer agent 两次 API 失败” | `agent_stats=7/7 ok` + metrics 人工核对 |
| 知识库缺口：真实调用链、品类卡查询做法、术语表矛盾 | `03-analyze/root-cause-table.md` | 知识库访问和修订差异 | PM 修订版差异 #5/#6/#7；`draft/review-log.md` C1/C2/术语表建议 | scan 输出 + 结果差异表 |
| hooks 真拦截 0、非阻断错误 16、memory 显式命中 0 | `03-analyze/flow-analysis.md` | transcript 结构化 hook/memory 扫描 | 无 | `hooks_fired`、`hook_blocks`、`hook_nonblocking_errors`、`memory_slugs` |

## 知识库怎么找到

| 要回答什么问题 | 先查哪个入口/规则 | 怎么找到(机制+证据) | 文件/证据全名 | 查到什么 | 对方案影响 | 缺口 |
|---|---|---|---|---|---|---|
| 是否越界、涉及哪些卡域 | extract skill 知识接地 | 直接 Read：`L62/L97` | `knowledge/core/global.md`、`knowledge/modules/global.md` | 卡中台边界、模块分层 | 限定需求边界 | 无 |
| 推荐、充值、店铺展示能力 | extract skill 知识接地 | 直接 Read：`L69/L76/L90/L102` | `knowledge/core/recommendation.md`、`knowledge/core/recharge.md`、`knowledge/core/shop-display.md`、`knowledge/modules/recommendation.md` | 推荐/充值/按商家/按 SKU 能力线索 | 支撑复用+少量新增判断 | 订单列表页品类卡端到端做法不足 |
| 档位和选取规则 | extract skill 判断卡/流程要求 | 直接 Read：`L108/L113/L132` | `knowledge/judgment-cards/recommendation-recharge-tiers.md`、`knowledge/process/requirement-type-spines.md`、`knowledge/domain/thinking-factors.md` | 档位、需求类型、思考因子 | 支撑“最大力度档”等代拍 | 无赠金过滤边界没硬化 |
| 卡类型术语是否准确 | 主流程发现卡类型口径需核对 | 直接 Read：`L174`；review-log 复核 | `knowledge/domain/glossary.md`、`draft/review-log.md` | 术语表有帮助但存在“品牌卡子集”矛盾 | 帮助识别卡类型，也引入风险 | 需修正为并列子类型 |
| 旧 BRD 事业部/品类卡线索 | 旧材料与新口述冲突 | 关键词检索：`L163/L168` | 知识库中“事业部”“品类卡”“cardType=1”“buId/事业部/品类”命中 | 旧材料里的事业部拆分不适合直接沿用 | 支撑改成“先余额、后活动”的选卡顺序 | 未命中真实调用方 |
| draft 结构和写法 | draft skill 前置规则 | 直接 Read：`L386/L391` | `knowledge/domain/card-platform-constitution.md`、`knowledge/templates/draft-template.md` | PRD 结构、业务语言、裁剪规则 | 支撑 draft/deliver 写法 | 无 |
| 子助手内部深查 | 子助手任务结果和产物 | 无 `[读取清单]`，只能还原 | `process/metrics.md`、`draft/review-log.md` | 暴露能力白名单、品类卡活动链路、术语表矛盾 | 解释链路拆分偏差 | 逐文件明细不可完整审计 |

## 流程证据

| 流程结论 | `skill_sequence`/产物证据 | 成功率证据 | loop/失败恢复证据 | 理想偏差证据 |
|---|---|---|---|---|
| extract/draft/deliver 三段真调用 | `L18/L378/L952` + 对应产物目录 | 三个 skill 均 1/1 ok | 无 skill 调用失败 | 符合理想主链 |
| Read/Bash 查证参与主流程 | Read `L62-L132/L174/L386/L391`；Bash `L163/L168/L975` 等 | N/A | 查不到真实调用方形成知识缺口 | 理想上应有调用链知识或追问闸门 |
| general-purpose 子助手 7 次 | `L152/L157/L249/L402/L476/L614/L980` | agent 7/7 ok | metrics 记录 writer 内部失败 | 工具层成功率不能替代内部失败审计 |
| draft 有 writer 失败恢复 | draft 产物存在 v1/review-log | 工具层 ok | metrics 写“两次 API 失败，主流程兜底” | 理想 writer 独立产出被主流程兜底替代 |
| deliver 两维验证通过 | `process/metrics.md` Phase 3 | deliver skill 1/1 ok | 小语言违规已修 | 符合理想收尾校验 |

## hooks / memory 证据

| 项 | 扫描值 | 证据 | 解读 |
|---|---:|---|---|
| hooks 生效记录 | 248 | `hooks_fired` | 环境有工具生命周期记录 |
| 结构化真拦截 | 0 | `hook_blocks=0`；permission decision 只有 allow | 没有证据显示 hook 真拦下错误 |
| 非阻断 hook 错误 | 16 | `hook_nonblocking_errors=16` | 环境/辅助脚本噪音,不等于流程失败 |
| UserPromptSubmit / Stop | 13 / 22 | `hooks_fired` | 有注入/收尾检查记录,但不能证明业务判断由 hook 决定 |
| memory 显式命中 | 0 | `memory_slugs={}`；白名单 77 | 不能声称 memory 影响了方案 |

## 待确认/风险
- 子助手内部读文件明细不可得，因此知识库查询为下限。
