# 多客户端记录接入

这份技能按实际数据结构适配，不按应用名称假定格式相同。各自项目路径由本次任务提供；不要复制原作者电脑路径、登录缓存或上传记录。完整本地模式需要客户端能读取此技能、执行Python并访问本人的材料；自动上报另需JoySpace网络、登录和权限。无执行/文件能力时按 environment-adaptation.md 做有边界的文字复盘，不宣称脚本和落库已完成。产品若限制技能清单或工具权限，需要由其管理员启用，安装包不能改变这些限制。

## 支持范围

| 客户端/结构 | 已验证的输入 | 接入方式 | 主要数据边界 |
|---|---|---|---|
| Claude Code / 兼容SDK | JSONL 的 message.role/content/usage 及附件事件 | 可直接扫描；也可先转换 | 转换保留非消息附件，避免丢失 hooks；重复/注入仍须按原记录复核 |
| Codex | response_item、event_msg.token_count | 转换器自动识别 | 保留函数/自定义工具、原生表单答案、developer上下文；累计快照去重。首份总账可能含片段前消耗，不能当作截取片段精确值 |
| Zero | id/type/content/metadata/timestamp/sequence 事件JSONL | 转换器自动识别 | 工具结果不是真人；明确的定时投递、hidden+systemSubtype系统事件不是真人；thinking不是正文。相同事件ID旧快照折叠，原文件保留。当前本机样例未提供usage，token不可得 |
| JoyClaw | message及 toolCall/toolResult、usage.input/output/cacheRead/cacheWrite | 转换器自动识别 | 四项总数须与totalTokens一致；非消息元数据不硬算hooks/互动，渠道自动投递和代理转发需按源记录清洗 |
| JoyCode | api_conversation_history.json 消息数组，role/content/tool_calls | 转换器自动识别 | 优先API历史，不把ui_messages快照重复计为对话或用量；无关联键时不猜配时间/token。当前本机样例的API历史无usage和消息时间，这两项不可得 |
| One | Claude兼容SDK原始记录、type/content历史、指定会话数据库导出 | 优先SDK/原始历史；数据库按下方命令导出后转换 | 已查实应用源码、数据库结构及合成会话；本机索引为空，尚无真实非空One会话验收。created_at是数据库写入时间，不能充当生成耗时 |

以上不是对任意版本、任何插件记录的承诺。字段变化或未知消息块明确报错，保留本地产物，可在取得脱敏样例后补适配；不能把未识别的数据解释成0。

## 查找记录

优先让客户端提供本次会话导出或准确文件路径，避免扫描整个用户目录。下面是本机macOS观察到的位置示例，不应硬编码到同事机器：

- Zero：`~/.zero/sessions/<日期>/<会话ID>.jsonl`。
- JoyClaw：`~/.joyclaw/agents/<agent>/sessions/<会话ID>.jsonl`。
- JoyCode：客户端数据目录的 `User/globalStorage/joycode.joycoder-editor/tasks/<task>/api_conversation_history.json`。`ui_messages.json`是界面事件流，不能当作同一份API历史再统计一次。
- One：优先实际工作区中SDK/原始history记录；本机桌面索引为 `~/.OxygenOne/o2_agent.db`，其会话存储路径也可能由 `O2_DATA_DIR`/产品配置指定。
- Claude/Codex：使用对应客户端的当前会话路径或正式导出，不套其他人的项目目录。

Windows或客户端改过数据目录时，以本机实际配置/导出为准。路径有空格必须加引号。知识库的结构化Read路径兼容Windows反斜杠；具体项目的阶段名和知识库布局仍应核对，零正则命中不证明没有查询。

## 统一转换与扫描

原记录不改写；输出选择新的文件名：

```bash
python3 "<技能目录>/scripts/convert_transcript.py" "<本次原始记录.jsonl或.json>" --output "<process>/01-collect/normalized.jsonl"
python3 "<技能目录>/scripts/scan_transcript.py" "<process>/01-collect/normalized.jsonl" --json
```

`--format auto`按内容识别，也可明确传 `--format zero|joyclaw|joycode|one|claude|codex`。明确指定不代表允许猜字段；结构不符会拒绝。每个源文件分别转换，跨会话汇总时锁定各文件自己的生成范围；不要把一个结束行号套给所有文件。

同时保存 `.map.json`，并在分析前阅读：

- JSONL按原始文件和真实行号定位。
- JSON数组/容器按 `source_locator.json_pointer` 定位。映射中的行1是文档起始，`source_line_is_container_start=true` 时不能说具体消息位于第1行。
- One导出还保留数据库、表、session_id、round_no、round_id、role主键。后续应通过该来源核对，不用时间相近猜配会话。
- 思考块、工具原名、工具结果保持来源关系。仅对已验证的工具名称和字段契约适配；未知编排脚本仍需人工/模型按原文重建，自动计数不是完整调用总数。

## One数据库只读导出

先列出当前库中的会话，不输出正文：

```bash
python3 "<技能目录>/scripts/export_one.py" "<本机o2_agent.db>" --list-sessions
python3 "<技能目录>/scripts/export_one.py" "<本机o2_agent.db>" --session-id "<本次会话ID>" --output "<process>/01-collect/one-source.jsonl"
python3 "<技能目录>/scripts/convert_transcript.py" "<process>/01-collect/one-source.jsonl" --output "<process>/01-collect/normalized.jsonl"
```

只复制DB/WAL到临时目录读取，不改原库；复制期间若源库正在变化则停止，避免不一致快照。当前会话不在库里或库为空时明确失败，不能作为零互动。遇到锁库/正在写入，可在客户端完成本次会话并关闭后重试，或使用其官方导出。

数据库中的 `created_at` 由持久化写入生成，未必是实际消息时刻。导出保留为 `stored_at`，不会拿它计算耗时。`result_meta.usage`只有符合已验证计量结构时才映射，缺失不补。

## 报告必须保留的边界

读取 `summary.token_usage_availability`、`message_time_availability`、`metric_record_coverage` 和 `conversion_warnings`：

- `unavailable`：报告写不可得；扫描原料里的零累计值不是实测零消耗。
- `partial`：只有部分助手记录有usage，或部分消息有时间。报告只能给已观测小计/片段估算与缺口，不宣称覆盖完整过程。
- `observed`：存在可识别记录，仍不证明费用、精确工时或所有子助手均已计量；Codex累计快照截取边界另按映射说明复核。
- 嵌套缓存写入与平铺总数不重复相加；不同供应商的输入/缓存口径先在适配层核对。
- Zero定时/隐藏系统消息、工具结果和thinking不当真人；原生渠道转发、复制材料、重复快照和 `excluded_user_text_candidates` 仍要结合上下文清洗。
- 用户提供XML/HTML、讨论tool_result字段或文字提到图片，不会仅因此被过滤成非真人。

只有阶段产物、没有可解析记录时仍可降级复盘：互动/token/耗时不可得，缺初稿时采纳率不可算。分析、渲染完成后按本次/项目已有发布约定处理；未配置则交付本地，不能据客户端名称假定目的地。
