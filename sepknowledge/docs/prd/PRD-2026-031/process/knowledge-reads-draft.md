# Draft 读取证据与执行边界

## 1. 已取得产物

独立 Writer 已实际写出 `draft/v1.md` 与 `draft/v1.reasoning.md`；主流程从该任务的隔离目录拷回两文件，并读全文。正文 SHA256：`9c4325e090a69bdaee75c8e3a62c3b1b16fc2d99da409645b80515eccd4cb87f`。

任务后续返回 `400 __ZERO_NON_RETRYABLE_LLM_PROXY_ERROR_v1__当前 SDK 执行已结束或已取消`（通知工具调用 ID：`call_Rh2GU38R6XAUazIU61wpdNQ6`）。不盲目重试该已结束执行，不切换模型。两份已写文件保留，交给新的独立 PRD Reviewer 核验；不能把异常通知或现成文件等同审核通过。

## 2. Writer 自报、但未取得逐项工具读取台账的部分

Writer 在 `v1.reasoning.md` 末尾自报：复用原提取台账；补读当前 route、GE、前端 ref 复核、清单审核，以及业务语言、来源规范、质量标准、思维模式 checklist/grading、Writer checklist 与两份模板全文。

这些是 Writer 文件中的自报读取信息，不是主流程取得的逐条工具日志。原计划的本轮读取台账没有在该任务结束前写出，故不能编造其实际行范围、次数、token 或耗时。提取阶段的实际读取台账仍见 [knowledge-reads.md](knowledge-reads.md)；本轮独立 Reviewer 的实际读取范围以其完整报告为准。

## 3. 主流程实际补读（交付准备，不冒充 Writer 日志）

| 文件 | 已读范围 | 用途 |
|---|---|---|
| common/knowledge/business-language-guide.md | 全文 0–60 | 字段表达和实现词改写 |
| common/knowledge/source-annotation-standard.md | 全文 0–45 | 草稿溯源、交付去标注、版本证据边界 |
| common/knowledge/prd-standard.md | 全文 0–212 | 质量层、字段规格、必要衔接、可测性、去重 |

主流程已读的提取/草稿/交付入口、交付模板、聚焦写作约定、两维验证技能与 flow-runtime 均已在本会话加载；不据此宣称 Writer 独立调用完成了其全部收尾。知识库、旧 PRD、技能及源码都未修改。
