# 积分商城生成与续跑
在项目根用当前仓的 Python 3.9+ 脚本。PM 提供已有需求即可，命令由主流程执行。
遇到位置未知的规则，先运行 `python3 common/hooks/prd_flow.py search PRD-ID R1 需求中的业务词`，可追加同义词。命中后精读适用正文，零命中也留痕。若已给出新规则、清单使用了转述，可在 search 加 --input-quote 引用该需求的原始决定或明确共用的说明。下面是已知知识位置时的最短路径。

```sh
python3 common/hooks/prd_flow.py start PRD-ID /path/to/original.md
# 写 extract/v1.md，每个需求一行，例如 - R1：同一请求重复提交时只产生一笔业务单
python3 common/hooks/prd_flow.py read PRD-ID R1 项目知识文件 --start 10 --end 16
python3 common/hooks/prd_flow.py ground PRD-ID
# 按 common/templates/prd-by-type.md 写 docs/prd/PRD-ID/draft/v1.md
python3 common/hooks/prd_flow.py review PRD-ID --host codex
python3 common/hooks/prd_flow.py deliver PRD-ID
python3 common/hooks/prd_flow.py verify PRD-ID
```
Claude 环境可选 `--host claude`。主流程显式读当前项目 skill 文件后执行，评审程序加载本地 reviewer 指令并在新进程送审。审核只发送本需求原文、清单、当前稿与已选证据给所选宿主。review-log 保存真实子会话 ID、实际读取清单、逐项落点与失败原因。
原文是独立列表、需求表格或明确的需求章节时，start 会标出可核对的原始行号。漏抽会在 ground 提示具体行。转述或合并多条时，在清单需求末尾标注 `〔来源 L3,L5〕`。散文、图片和附件中的业务约束仍需独立评审对照原件核实。
需要提问时先实际对人发问，从主会话 JSONL 定位该条 assistant 消息和随后 user 消息。以 `python3 common/hooks/prd_flow.py ask PRD-ID R1 <宿主JSONL> <消息ID> '实际问句'` 记录；明确不阻塞交付的项追加 `--nonblocking`。收到回答后用 `python3 common/hooks/prd_flow.py answer PRD-ID R1 <宿主JSONL> <消息ID> '回答原话'`。Claude 取 uuid，Codex 普通消息取 response_item 的 message.id，桌面弹窗提问取 call_id:序号（从 0 开始），答复取用户回复的 message.id。阻塞问题的 answer 默认只登记“已回复”。原话给出明确决定时加 --decided；明确待定时加 --pending。后续回复可指定 --question 原提问消息ID。旧版已登记的答复可用同一条原话追加 --decided，由 reviewer 独立核对。没有可核实消息的宿主可继续整理已有证据和草稿，正式交付显式报缺。
同 ID 相同输入可安全续跑。送审即冻结该草稿，改稿写 draft/v2.md。有新的业务决定可开始新一轮。每轮最多两次有效业务审核。一次 review 命令只调用宿主一次；技术故障和无效回执保留原件或错误原因。15 分钟内连续两次技术失败后，从第二次失败起暂停 15 分钟；宿主额度恢复且冷却结束后，直接对原稿再次运行 review。初次材料在 extract/original-input.md，查找记录和运行回执在 process/，初稿、独立评审记录在 draft/，终稿在 deliver/final.md。生成过程不写知识库。
原有不可变的历史稿可按原契约复核。要用新流程验证历史需求，请从原始输入用独立 ID 开始。历史归档只用于追溯。

同一轮已完成两次业务审核、仍需人工重新开启时，可以由 PM 在写作会话明确要求重新审核并给出 PRD ID。用 `python3 common/hooks/prd_flow.py reopen PRD-ID <宿主JSONL> <用户消息ID> <含该ID的用户原话>` 记录后续跑。
Codex 或 Claude 原生写入受宿主 hook 信任设置和工具支持范围影响。使用 `check_source_lookup.py --doctor` 查注册，查看本次 process/hook-events.jsonl 的调用回执。用 shell、编辑器或其他工具写出的草稿，在 review、deliver 和 verify 仍须通过同一取证检查。
正式交付需要 pandoc。deliver 生成并检查 final.md 和 final.docx；verify 比对导出记录和嵌入的原型图片。
同一条需求有多条未答问题时，用 answer 的 `--question 消息ID` 对应具体问题。提问绑定稳定的需求编号和消息 ID。修改清单措辞应保留原编号。阻塞项必须有真实决定，并由独立评审逐题引用该答复与正文落点。
入口命令会实际加载当前仓对应的 skill 文件并保存路径和内容摘要到 process/skill-loads.json。原生 Skill 工具的调用链另看宿主 transcript。Claude 弹窗可用 AskUserQuestion 所在 assistant 消息 uuid 和真人提交答案所在 user 消息 uuid。
项目生成验收可运行 `bash tests/run-prd.sh`，覆盖取证、问答、独立审核回执、续跑及交付。

## 质量检查和复盘

每项需求先查项目知识库。查不到或来源冲突时保留记录，再核目标版本或询问对应负责人。ground 会实际加载当前项目的 writer 和类型模板。如果清单或证据变化，再运行一次 ground。来源位置移动后按新行号重新 read；引文内容也变了时，在新 read 命令加 --replaces-start 旧起始行，仅替换该需求同文件的那一条旧引用。主流程在用户输入到正文、正文每个区段到需求的两个方向做独立审核，允许解释得通的范围内方案。相同退回稿须先修订，再用本轮唯一一次复审机会。

原始图、表或文件可随 `start ID input.md --attachment 文件` 保存为原件，同时在 input.md 记录已读内容和未读边界。process/actions.jsonl 能区分开始、完成、失败或中断的命令。process/skills/ 保存实际读取的技能和模板，writer-input.json 对应本次写作清单及依据。process/reviews/ 按次保留实际送审包、写作快照和宿主回执；过程意见仍在 draft/review-log.md。正式交付回执为 process/release.json。宿主原生写入回执在 process/hook-events.jsonl，按 session、call、phase、outcome 核对；程序读取了 skill 和客户端原生调用 Skill 是两种不同证据。

金额、资格、状态、时限或承担方仍有疑点时，先读能回答该问题的规则。只能查到周边资料时，向负责人实际提问并登记为阻塞项，收到明确决定后续审。若评审后的证据核对发现上限变成下限、适用方或处理结果被改写，按业务退回修订，原回执和具体原因保留在评审记录中。

复审会交叉核对真人最终决定与正文，也会逐项核对修订前后的枚举、金额及失败处理。改写或拆段可以引用多个实际落点。业务规则确有变更时，保留给出变更决定的原话。查库后新增无关文件可以继续写作；查询范围或命中文件集合发生变化时，按提示重查该项。

## 生成质量评估（交付后可选，非写作流程）

交付后如需评估「这次 PRD 生成质量」，走全局 `prd-eval` 综合评估，不在此处六个写作文档 skill 内。它产出 `process/eval-report.md`（含过程八项、产物改造点逐条判定、参考账、feedback 回流区），用 `finalize_eval.py` 收尾并发布到 `~/.claude/skills/prd-eval/reporting.json` 配置的团队空间；不要手动挑目录、不要单独用 `prd-process-analyzer` 或 `prd-changepoint-scorer`（它们是 prd-eval 的子技能）。评估报告须逐条展开每个改造点与过程扣分，不得折叠成汇总行——finalize 准入会硬拦简略报告。
