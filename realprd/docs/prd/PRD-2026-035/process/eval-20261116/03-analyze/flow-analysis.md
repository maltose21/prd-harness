# 03-analyze / 真实生成流程重建

数据源：`scan.json` 的 `skill_sequence`（13 步）、`flow_analysis`、`agent_stats`、`knowledge_accesses`，加产物版本链 `02-clean/rework-trace.json`（15 个版本、0 个待复核缺口）。

## 一、实际走了什么流程

RealPRD 的标准五阶段是 `/extract → /design → /draft → /deliver`。本次（第 3 次执行）实际形态：

| 阶段 | 实际动作 | 产物 | 校验 |
|---|---|---|---|
| 输入采集 | 读 BPRD／旧触点 BRD／旧搜索余额 PRD 三份 JoySpace 原文 + 27 张图；检索 8 场会议慧记 | `input/20261105/`、`process/会议版本对账.md`、`process/图示与例子对账.md` | 图片逐张解码校验；6 场会议未检索到，如实标注未取得 |
| 现状核验 | 读 `knowledge/core/shop-display.md`、`recommendation.md`、`code-context/virtual-card-sdk` 代码快照 | 记入 extract/v2 | 代码证据来自本地快照，不代表线上已部署（已披露） |
| extract | 需求提取 | `extract/v2.md` | logic-critic / reality-gap-checker **因服务连接中断未产出**，现状核验由主流程完成（已标注） |
| design | 功能点拆分 | `feature-list-v2.md`（按查询维度）→ **指令一后重拆** `feature-list-v3.md`（按触点 F1~F7 + C1~C5） | — |
| draft | v2 → v12 共 11 版 | `draft/v2.md` ~ `v12.md` | 每版跑 L0 门禁 + 聚焦检查；最终 L0=0、聚焦 WARN 16 条（语义复核后保留） |
| 独立审查 | card-prd-reviewer 独立上下文 6 轮 | `review-v2.md` ~ `review-v7.md` | review-v6/v7 结论均「可交付」 |
| deliver | 裁剪为交付版 | `deliver/final.md` | 与 v12 正文逐行差分 = 0 |
| 对外交付 | HTML（图 base64 内嵌）+ Markdown + README；JoySpace 图文版 | `~/Desktop/native/...`、JoySpace `cdt4ADLVixigBquUFSSh` | JoySpace 读回核验：7 图/6 章/7 触点节/10 表/104 行正文零缺失 |

## 二、子 Agent 调用（13 次，成功率 100%）

| 时间 | 类型 | 用途 |
|---|---|---|
| 11-05 07:01 | Explore | 定位 realprd 项目结构与技能入口 |
| 11-05 07:01~07:14 | general-purpose ×5 | 并行读三份 JoySpace 原文、检索慧记、取图 |
| 11-05 08:46~10:31 | general-purpose ×4 | card-prd-reviewer 独立审查 v2~v5 |
| 11-05 13:00 | general-purpose | 审查 v5（按触点重排稿）→ review-v6 |
| 11-05 13:32、14:53 | (default) ×2 | 审查 v6（自包含稿）→ review-v7 |

`agent_stats` 全部 ok，但**这只统计调用返回状态**。实际有 3 次复验 agent 因 API 连接中断（StreamTruncated）报告未落盘，换模型（sonnet）+ 要求「先 Write 占位、逐条 Edit 追加、读原文分段 ≤200 行」后第 4 次成功——这类失败在 `agent_stats` 里不可见，是**扫描器的盲区**，已单列为 env_failure。

11-12 之后（指令四起，共 7 轮）**零 Agent 调用**：后续 7 轮都是主流程直接改写 + 脚本校验，未再起独立审查。这是 v8~v12 未经独立复验的直接原因。

## 三、循环与失败恢复

| 循环 | 轮次 | 性质 |
|---|---|---|
| 功能点拆分轴 | 2 次（查询维度 → 触点） | **返工**。指令一否决按查询维度合并，design 与 draft 都要重做 |
| 规则组织形态 | 4 次（共用规则章 → 各节自包含 → 步骤表 → 查询/选择分写 → 1查出什么/2怎么比较） | **返工**。每次都是形态不满足，内容基本承接 |
| 章节体量 | 2 次（§1 三件改动被删、§3~§6 压缩 4050→2315 字符） | **预期裁剪**，用户主动要求去模板化 |
| 规则正确性 | 3 次（品类卡全序被否、触点4/5 两边不靠、触点6/7 商品可用被推翻） | 前两次是 AI 判断/表达问题，第三次是 BPRD 字面与业务意图不一致 |
| 失败恢复 | 复验 agent 3 次 API 中断 → 换模型+分段落盘；source-coverage 脚本超时 → 移后台，L0 clean 放行；PIL 不可用 → 改 sips；JoySpace fetch failed → 加 `NODE_EXTRA_CA_CERTS` | 全部恢复成功，无未解决故障 |

## 四、程序闸门的实际执行

| 闸门 | 执行 | 结果 |
|---|---|---|
| `validate-prd-l0.sh` | 每版必跑，20+ 次 | 最终 exit=0 |
| `check_prd_focus.py` | 每版必跑 | 最终 16 条 WARN，**逐条语义复核后保留**（各节自包含是用户明确要求） |
| `validate-prd-source-coverage.sh` | 尝试 2 次 | **超时未跑完**（脚本慢且有表头行误判），以 L0 clean 放行——这是本次唯一未闭合的程序闸门 |
| 草稿↔交付版差分 | 每轮改完必跑 | 全部 0 行差异 |
| JoySpace 读回核验 | 1 次 | 104 行正文零缺失 |

闸门执行全部是**手工 bash 调用**，不是 hook 事件，故 `hooks_fired` 为空——不等于未设闸。
