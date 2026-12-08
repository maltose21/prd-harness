# PRD 知识库评测地图（10 方法 × realprd 落地状态）

> 来源：《评测方法地图》（桌面，2026-09-28 读入）。用途：知识库和 PRD 生成质量的评测体系索引——每个方法在哪落地、缺什么、什么时候补。
> 推荐最小组合（文档原文）：**Schema 自动校验 + 证据反查 + 抽样人工质检 + 小金标对比 + 历史任务回放**。

## 一、十方法现状映射

| # | 方法 | 一句话 | realprd 落地现状 | 缺口与补法 |
|---|------|--------|----------------|-----------|
| 1 | 金标对比法 | 人工标金标，系统输出比对 | ✅ V1 已建：6 好 + 2 坏真实历史样本，绑定路径/SHA/证据，见 `real-history-benchmark-v1/`；另有判断卡来源快照与对抗 fixtures | L0 可自动回放；语义复评仍须独立 reviewer，历史方案不作为唯一正确答案 |
| 2 | 抽样人工质检 | 抽系统输出人工判可信度 | PRD 侧：PM 纠错环节天然存在；知识侧：/ground-check 的证据反查抽检（每次 3-5 条 confirmed/code_backed 卡） | 质检结论无回流：抽检结果记 `knowledge/_meta/` 或 PRD process 目录，发现的问题按告警分流回写 |
| 3 | 证据反查法 | 回原文判支持等级 direct/partial/weak/unsupported | 🟡 部分落地：自动部分已通（`hooks/validate-card-schema.sh`：source_refs 文件/锚点可解析，每次写卡/ground-check 必跑）；语义分级（direct/partial/weak/unsupported）流程已写入 `card-ground-check` 维度 8，但**尚无一次真实运行记录**，PM 首次 /ground-check 后才算闭环 | code_refs 的 grep_hint 回源码验证目前靠本地代码上下文（code-context/），环境无代码时标 ⚠️ |
| 4 | 对抗样本法 | 构造易错样本测边界 | ✅ 已落地：`tests/test-adversarial-bypass-cases.sh`；brd-logic-critic/reality-gap-checker 两道闸 | 持续扩充：每次 PM 纠错翻案（如 031 购物车无算法）沉淀对抗样本进 tests |
| 5 | 多模型/多轮一致性法 | 同材料多轮处理看分歧 | ✅ 部分落地：Writer-Reviewer loop（两独立上下文）；PRD-2026-031 对抗闸两轮深查 | 分歧点本身无结构化记录：review-log.md 已有雏形，可加"高分歧条目"标记 |
| 6 | 专家评审会法 | 专家共同确认/驳回/裁决 | ✅ 已落地：PM 评审环（draft 纠错、终版确认闸）；宪法/规则靠 PM 确认写入 | 无（成本决定不全量，关键规则才上——与文档建议一致） |
| 7 | 历史任务回放法 | 历史 BRD 只给当时信息，对比真实结果 | ✅ 已落地：prd-process-analyzer / prd-eval（跨会话回溯 transcript）；PRD-2026-024/028/031 eval-report | 历史真实方案当唯一答案的风险已知（文档也提示）；回放时标注"非唯一正确答案" |
| 8 | 消融实验法 | 无KB vs 原文RAG vs 治理后KB | ❌ 未落地 | 后续任务：同 BRD 三条件生成对比（无知识库 / 只给 BRD / 走 loader 双层加载），评审者盲比。价值：证明知识库相对直接读原文的增益 |
| 9 | 规则/Schema 自动校验法 | schema/必填/枚举/关系校验 | ✅ 已落地：`hooks/validate-card-schema.sh`（frontmatter/枚举/ID 唯一/证据锚点/悬空引用）+ 既有 PRD validator hooks | 卡片类型扩展时同步更新 ALLOWED_TYPES；Learned 规则等若卡片化走同校验 |
| 10 | 运行期反馈法 | 记录采纳/驳回/修改 | ✅ 已落地：skill-observer 采集 + Grafana 看板（团队级）；PM 纠错→/learn 回流 | "知识被引用后的采纳率/误导案例"指标待长期积累（文档也定位为后期） |

## 二、最小组合落地状态

| 组合项 | 状态 | 入口 |
|--------|------|------|
| Schema 自动校验（方法9） | ✅ | `hooks/validate-card-schema.sh`（/ground-check 必跑） |
| 3 | 证据反查（方法3） | 🟡 自动部分 ✅ + 语义抽检未运行 | validate-card-schema.sh + card-ground-check 维度8（待首次真实运行） |
| 抽样人工质检（方法2） | ✅ 流程在，回流待补 | /ground-check 证据反查抽检 3-5 条 |
| 小金标对比（方法1） | ✅ V1（自动部分） | `real-history-benchmark-v1/`：6 好 + 2 坏；语义部分待独立 reviewer 复跑 |
| 历史任务回放（方法7） | ✅ | prd-process-analyzer / prd-eval |

## 三、评测时点约定

- **入库前**（每次写卡片型知识）：方法9 Schema 校验 + 方法3 证据反查自动部分 —— 硬闸
- **周期体检**（/ground-check）：方法9 + 3 全量 + 方法2 抽检
- **PRD 生成后**（按需）：方法7 回放（prd-eval）+ 方法5 一致性（review-log 高分歧）
- **大版本演进前**（后续）：方法8 消融 + 方法1 小金标
