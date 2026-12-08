# 过程扣分 · PRD-2026-028

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/tmp/zero-prd-kit-110/unpacked/prd-process-analyzer/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 29

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 2 | 15 | 15 | |
| structure_wrong | 1 | 5 | 5 | |
| env_failure | 8 | 72 | 6(触及封顶) | |
| verbose_after_correction | 1 | 3 | 3 | |

- **P1**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣15):真人 2026-10-27 L89 已明确「这两个需求要生成 prd,你可以使用 sepknowledge」,该轮只跑 Agent:Explore 1 次 + 23 次知识文件读取,skill_calls 为空,未 invoke 任何 sep-* pipeline 就在 12:57 直接 Write deliver/final.md(b786c64f L240)。把明确的项目指定判为可选建议,属方向判断错;真人 L339「使用sepknowledge 完整跑一下」坐实。归因①:输入已给。

- **P10**(AI 判断错(方向/口径/定性反了),第2次,本次-10,该类实扣15):027 正文被混入 028 的异常处置、退分、重提、存量客服等内容,两篇边界未在生成前锁定;原始输入早已分成「需求 1 秒送字段／需求 2 通下异常」两段(a7a6f013 L5、b786c64f L3)。真人 2026-10-29 L1391「PRD-2026-028 这个是啥,不要收这个干扰……如果通下卡单那就另一个 prd 描述」坐实。归因①:输入已给没接住。该错误未映射到 028 任何改造点(表现在 027 正文),按未映射照常扣。

- **P2**(交付结构不符模板(缺章/错位),第1次,本次-5,该类实扣5):初版 v1.0(process/01-collect/initial-v1.0.md)章节为「## 1. 背景与目标／## 2. 功能需求／## 4. 验收标准／## 6. 联调与上线事项」,缺 3 和 5,编号不连续;同批生成的 027 因同样问题被真人质问「为什么标题是 1246 ,35 呢?」(b786c64f L1292)。028 直到 v1.3 才改为 1/2/3/4 连续编号(deliver/final.md 第5/9/40/46行)。

- **P7**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第1次,本次-2,该类实扣6 ⚠该类已封顶):2026-10-28T07:50:26 独立审核 Agent 以「API Error: Request rejected (429) tokens limit for minute」终止(b786c64f L840,skill_events ok=false)。非 AI 可控。

- **P8**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第2次,本次-4,该类实扣6 ⚠该类已封顶):2026-10-28T07:52:07 独立审核 Agent 以「API Error: Stream ended without receiving any events」终止(b786c64f L842)。

- **P9**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第3次,本次-6,该类实扣6 ⚠该类已封顶):2026-10-28T07:56:19 独立审核 Agent 再次以「Stream ended without receiving any events」终止(b786c64f L874);该日 10 次重试预算耗尽,0 份完整报告(027/process/independent-review-retries-20261028.json)。

- **P11**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第4次,本次-8,该类实扣6 ⚠该类已封顶):2026-11-02T07:30 源事实节点后台 Agent 以 499(no body)终止,无完整结果(revision-20261030/execution-status.json attempts[0])。

- **P12**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第5次,本次-10,该类实扣6 ⚠该类已封顶):2026-11-02T07:36 Writer 节点后台 Agent 以 429 tokens limit for minute 终止,仅返回执行意向无稿(execution-status.json attempts[1])。

- **P13**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第6次,本次-12,该类实扣6 ⚠该类已封顶):2026-11-02 Reviewer 节点后台 Agent 以 429 tokens limit for minute 终止,仅返回审核意向、covered_dimensions 为空(execution-status.json attempts[2])。

- **P14**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第7次,本次-14,该类实扣6 ⚠该类已封顶):2026-11-02 上下文耗尽续聊(b786c64f L2174)导致上一轮优化诉求未交付,真人不得不在 L2350 重发同一句「根据 027 生成遇到的问题优化后…进行彻底优化」。

- **P16**(环境故障(会话死亡/连续报错,非 AI 可控,轻扣),第8次,本次-16,该类实扣6 ⚠该类已封顶):2026-11-02 Word 转 PDF 两次失败(-1728 active document missing、-1708 save as 不理解),soffice 未安装,Word 全部分页至今未核(execution-status.json word_export_errors / word_full_pagination_validation=false)。

- **P15**(PM 纠'啰嗦'后才裁(交付粒度失配),第1次,本次-3,该类实扣3):真人 2026-11-02 L2645「有点太啰嗦了」后才压缩:v1.2 中文 2046 字 → v1.3 1123 字(−45.1%,revision-20261102-short/validation.json)。此前既存全局 feedback 记忆已要求「PRD 短、去重、说白话」,属已有规则未执行,归因①。

## 已映射改造点(只记录不扣,根因折入③产物账救援费)

- **P3**(wrong_decision → 已映射 CP4-R1,折入产物账):v1.0 §2.3 表写「无现金待支付…按现有规则完成兑换成功处理」,与 release 不符:ExchangeOrderRepositoryImpl.java:849-925 在 ERP+SKU 分支只对非零元置 WAIT_PAY,零元 ERP 并未在该分支置 PRODUCE_SUCCESS。根因已折进③产物账 CP4-R1 救援费,此处只记录不重复扣。
- **P4**(wrong_decision → 已映射 CP2-R1,折入产物账):v1.0 §2.2 把「超时、连接异常、无有效结果等不能确定是否成单的情况」统一标记待确认,未排除提单前校验失败;老编排 ExchangeWareStandardServiceImpl.java:344-451 在提单前即有可明确判败的分支,按 v1.0 写法会把真实失败也挂起、不退已扣资源。根因已折进③产物账 CP2-R1 救援费,只记录不重复扣。
- **P5**(wrong_decision → 已映射 CP3,折入产物账):v1.0 §2.2 与验收4 自拍「从本次提单开始满 24 小时仍未确认的,告警并转人工」。该时限无真人指示、无外部规则依据,来自旧 AI 草案(candidate.reasoning.md §4),v1.2 整条撤销。根因已折进③产物账 CP3(其下 CP3-R3 按 redundant 计终版缺陷),只记录不重复扣。
- **P6**(wrong_decision → 已映射 CP6-R3,折入产物账):v1.0 只写「不改变现金支付既有的到期取消规则」,未写「本地支付到期不代表京东订单已取消」,留下本地到期即按取消退还积分/库存而京东订单仍有效的资损口;v1.2 补齐(deliver/final.md 第37行)。根因已折进③产物账 CP6-R3 救援费,只记录不重复扣。
