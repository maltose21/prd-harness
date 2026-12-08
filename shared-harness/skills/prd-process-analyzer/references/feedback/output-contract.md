# 集成回流输出契约

本副本用于 prd-process-analyzer：人读内容并入统一 process-report.md，不另出 retrospective.md；feedback.json 位于同一 process 根目录。下述独立报告结构用于理解字段，集成执行以 ../feedback-integration.md 为准。

## retrospective.md

按实际材料多少缩放，避免空表堆砌。正文建议包含：

- **结论与范围**：主要问题/有效做法；覆盖哪些会话与版本，缺什么。建议生成、已应用分别说明。
- **关键事件**：ID、原判断/行为、反馈/新证据、最终结果及定位；同一链多轮合并展示。
- **回流与优化**：候选 ID、关联事件、分类、可用规则文本/改法、适用范围/例外、目标、已有或冲突检查、状态、验证条件；优先级附理由。
- **未决与处置**：未回流原因、缺哪项证据、补到后做什么。每个实质事件都有建议或不回流原因。
- **证据索引**：定位到原始文件/消息；当前摘录、二手记录、推断明确标识。MD 使用与 JSON 相同的 ID，内容以一个判断为准。

## feedback.json v1.1

相对文件路径均相对于 `feedback.json` 所在目录解析，不相对于调用脚本的 cwd。现有目标必须能定位到实际文件；建议新建的目标显式注明。线上证据先保留受允许的本地短摘录/工具返回及原 URL，再引用摘录，不让校验器自行联网。JSON 不支持 NaN。

以下字段必填；没有结论可以用空列表，不能编造一条来凑数。

只有终稿且没有可重建事件时，`events` 和 `actions` 均可为空。最小补证步骤写入报告及可选扩展字段 `follow_up`，列缺口、所需材料和补齐后的验证动作；不要为了满足 action 的事件引用而伪造纠偏。`follow_up` 由执行者人工核对，脚本不验证其语义。

| 对象 | 必填字段与含义 |
|---|---|
| 顶层 | `schema_version:"1.1"`, `scope`, `sources:[]`, `evidence:[]`, `events:[]`, `actions:[]` |
| scope | `topic`, `coverage` 为 full/partial/artifacts_only, `gaps:[]`；full 只能指已明确圈定的范围完整 |
| source | `id`, `path`, `sha256`, `kind` 为 transcript/artifact/knowledge/project_rule/summary/context_excerpt；`scope` 写实际采用范围及是否历史快照 |
| evidence | `id`, `source_id`, `locator` 为 `{"lines":[起行,止行]}` 或 `{"json_pointer":"/messages/0/content"}`, `quote` 为该处非空原文短句；不要用模型改写当引文 |
| event | `id`, `kind` 为 correction/clarification/decision/scope_change/preference/positive_pattern, `before`, `signal`, `resolution`, `status` 为 verified/unverified/unresolved, `evidence_ids:[]`, `result_evidence_ids:[]`, `root_cause`, `disposition` |
| root_cause | `label`, `certainty` 为 supported/hypothesis/unknown, `evidence_ids:[]`；非 unknown 须有依据，hypothesis 写推断限制 |
| action | `id`, `event_ids:[]`, `category`, `status`, `content`, `applies_when`, `exceptions`, `target`, `comparison`, `evidence_ids:[]`, `checks:[]`, `disposition_reason` |
| category | business_knowledge/project_decision/writing_rule/workflow/retrieval/validation/evidence_capture |
| target | `path` 为实际/拟新增文件路径或 null, `section`（原生位置：标题/JSON Pointer/YAML键路径）, `mode` 为 existing/new/unresolved, `rationale`；远端落点未形成受支持写入方式时用 unresolved 并说明 URL |
| comparison | `state` 为 new/duplicate/conflict/resolved/not_checked, `evidence_ids:[]`, `note`；说明检索范围。无现有库用 not_checked，不能写 new；已裁决的旧规则冲突用 resolved，并补 `resolution_evidence_ids:[]` |
| check | `given` + `expect`，均为非空文本；至少一个。建议包含复现和反例 |

事件 `status=verified` 表示所描述的修正/决策结果已在产物或明确确认中核验，须提供 `result_evidence_ids`，不代表 PRD 全文通过。`disposition` 写对应 action ID 或仅本期/证据不足/无需回流等理由。

候选 `status` 值见 [应用与续接](apply.md)。`candidate` 不代表已确认或已入库。额外约束：

- duplicate/conflict 的 comparison 状态必须匹配并引用现有内容；不可宣称 duplicate 却无已有位置证据。
- resolved 表示原有冲突已由有权限的明确决定解决，保留旧内容证据及裁决证据；它不是“新规则”，也不等于已经写入。未解决冲突仍用 conflict。目标态的新决策不能充当现状事实冲突的解决证据。
- ready/applied 须有明确 target、完成 comparison、`authorization_evidence_ids` 和 `prerequisite_evidence_ids`。授权/前置证据可以来自当前请求、项目明文约定或特定确认，但执行者要核验其实际含义。
- applied 还须 `application:{before_evidence_ids:[],after_evidence_ids:[],validation_evidence_ids:[],note}`。新建文件可无 before 证据，但 note 说明未存在；更新已有文件必须留修改前证据。脚本只校验存在及引用，不能代替实际操作。
- superseded 须 `superseded_by` 指向本文件另一 action ID；上一轮记录可在扩展字段 `previous_run` 写路径/ID。
- 可加优先级、时间、复发关系、责任角色、源 URL 等字段；不要虚构负责人。

v1.1 中 category=business_knowledge 的 action 必须额外提供 `knowledge_routing`。其他类型无需该对象。检查器仍可读取旧v1.0，但旧记录没有完成新卡片定位检查，不能据其结构通过宣称已验证卡片归属。

### 具体落点的准入扩展

新收尾器使用 `check_feedback.py --require-destination` 等价检查。candidate/ready/applied 已定位且comparison为new/resolved时，action必须有 `destination_proof`；尚未定位可以保留unresolved。旧版普通校验仅兼容读取，不代表通过落点准入。

| destination_proof字段 | 内容 |
|---|---|
| audience / consumer_entry / reason | 谁读、实际已有读取入口、为何该知识属于此处；均非空 |
| knowledge_kind | business_rule / methodology / project_decision |
| repository_kind | business_domain / methodology / mixed / project_decisions |
| storage_kind | local_file / remote_record；当前远端执行未接入时target仍须unresolved，不凭此字段声称支持远端写入 |
| entry_evidence_ids | 实际规则/loader/查询返回的证据ID，不能只凭期望路径 |
| metadata_selection | mode=explicit时填原生values对象及evidence_ids；mode=unassociated时填supported=true及evidence_ids证明原生允许无关联；本地无需分类字段可用mode=not_applicable |

writing_rule/workflow/validation/evidence_capture须为methodology，不能落入business_domain专用库。retrieval可能是业务索引别名补全，按实际用途决定，不一律归方法库。字段约束只拦明显角色冲突，读者是否真会读到仍须语义复核与写后原入口查询。

远端metadata不能用not_applicable掩盖未检查的默认选择；显式选择可用任何项目原生键，不强制SPM、固定目录或Markdown模板。准备具体提议须先检查工具默认行为，缺工具/未确认结构则保持unresolved。已有授权仍可继续执行，不另设一律人工批准流程。

| knowledge_routing字段 | 内容 |
|---|---|
| subject | 非空文本：业务对象、操作、系统/状态/范围和现状或目标态；未知明确写未知 |
| searches | 已执行检索数组，每项 `entry`（真实入口/目录/工具）、`terms:[]`（非空关键词）、`evidence_ids:[]`（读取/返回记录）；尚未检索可为空 |
| candidates | 已读候选数组，每项 `path`, `section`, `decision` 为 selected/related/excluded, `reason`, `evidence_ids:[]`；原卡有稳定ID时附 `card_id`，无ID不编造；按正文说明选择或排除，不靠标题 |
| decision | merge/reuse/new_card/ambiguous/no_match/not_searched |
| reason | 为什么选该卡、需要新建或暂不能确定 |
| proposal | merge/new_card时必填 `before`、`after`；merge均非空，new_card的before可为空。须是具体局部修改；其他decision无需此对象 |
| creation_basis_evidence_ids | new_card时必填，指向本项目允许新增、卡片schema和读取入口依据 |
| consumer | `entry`（已有读取/查询入口或null）、`status`为 passed/failed/not_run/unavailable、`evidence_ids:[]`、`note`（实际查回结果及范围/失败或不可得原因） |

merge/reuse必须有真实检索记录，并且恰好一张候选标selected；其文件及章节与action.target一致，必须引用该卡正文来源。修改前快照的source可增加 `origin_path` 指向原卡文件，以保留写前证据，不能把快照本身当写入目标。reuse要求comparison=duplicate且action.status=duplicate；规则已全覆盖时不重复写入。

ambiguous/no_match/not_searched时target.mode=unresolved，不进入ready/applied；not_searched可以没有searches，其他结果必须有实际检索记录。new_card须有查找范围、新建依据和按原格式的正文提议，不能因一次零命中自行创建。

applied业务项的consumer.status不得留not_run：应记录passed/failed/unavailable。failed或unavailable并不抹去已完成写入，但报告必须明确“已写入，检索未贯通/未验证”；只有passed可报告本次读取入口已查回。consumer.entry和返回记录的实际含义仍由AI核对，脚本只验证结构和引用。

## 最小可运行合成样例

`scripts/test_feedback_bundle.py` 用临时目录生成一个无知识库、不同目录结构的完整 JSON 样例，并检查坏引用、源漂移、假闭环和无授权状态等反例：

```bash
python3 -m unittest discover -s "<本技能目录>/scripts" -p 'test_*.py' -v
```

典型建议的正文应像这样：

> F01｜写作/判断步骤｜candidate。当输入只明确某个状态操作的权限时，逐个核对其他操作的授权来源；没有来源保留待决，不沿用相邻操作权限。适用：含多个状态操作的需求；例外：已有明确统一权限规则。目标：当前项目的权限检查步骤（未发现该文件，路径待定位）。复现：只给“管理员可暂停”，未定恢复权限 → 输出暂停权限，并将恢复标未决，不生成“管理员可恢复”。

它是流程候选；不会把合成例子的“管理员可暂停”写入任何人的业务知识库。

输入知识文件不限定Markdown。source可用encoding声明已识别文本编码，默认utf-8-sig；目标原生结构、类型、元数据及编码由宿主依原项目约定保留，不能因为交接使用JSON就改写对方知识格式。JSON标量引文用其原生文字表示（例如30、true、null），不得伪装成字符串字段。
