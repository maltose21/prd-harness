# PRD-2026-017 过程指标

## Phase 1 (extract) 迭代收敛

| 轮次 | 需求点 | 改动点 | [产品]问题 | 知识库/代码自动回答 | 剩余人工确认 |
|------|--------|--------|-----------|-------------------|-------------|
| v1 | 3 | 4 | 2（当场问）| 过期语义/青绿/伊藤/幂等 均代码事实自决 | Q1批次粒度 + Q2撤销边界 |
| v2 | 4 | 5 | 2（已答清零）| + reviewer 补漏全部落地 | 0（[产品]清零，剩 [研发]×5 [业务]×1 非阻塞）|

## 质量闸门执行记录

| 闸 | 执行 | 结果 |
|----|------|------|
| Step2.4 证伪扫描 | 命中 4 失效模式 | F-入口形态错配(自决)/F-放大存量坑(R1)/F-库存超卖(R)/F-幂等(改动点1) |
| Step2.5 类型识别 | 混合多功能点 | 消费写+状态流转+展示聚合，批处理/定时 overlay |
| Step4.5 gap 判定 | 3 档 + 对抗 subagent | 初判"四条全改底层"被对抗打回三条（防造错轮子）|
| Step4.7 清单审核 | extract-reviewer 独立 fork | 抓出 2 严重（改动点4判定档错+过期伪事实）+ 4 一般，全核实修入 v2 |

## 关键纠错（本次 extract 的价值兑现）

1. **对抗 subagent**：把"批量创建/撤销/透出/实际量四条全要改底层"打回——透出是配置层、实际量复用 remark、批次用现成键。防止 design 白造 DB 字段。
2. **extract-reviewer**：抓出对抗+我都漏的两处——
   - 改动点4"复用软删"是错判：现状软删无 status 守卫，照做会删掉已执行任务、违背 PM Q2。判定档升级为"要改底层·逻辑层"。
   - "过期标终态"是伪代码事实：现状无 sweeper，滞留 Processing 任务在放开查询后会误显示"待执行"，毁 req3 价值。新增改动点5。
3. **三 agent 交叉 + 独立 grep 复核**：所有代码事实按行核到 origin/release，未信任彼此行号。

## Phase 2.5 (design) + Phase 2 (draft)

| 阶段 | 执行 | 结果 |
|------|------|------|
| design 五段证据链 | 现状/gap/改造/影响面(codegraph impact)/验证(5A+5B) | 影响面查清最关键连锁：update mapper 被 worker 回写与撤销共用 |
| design 对抗 两阶段 | 查产出物 + 拿代码反驳 reasoning | **证伪了改动点4的原论据**（"加mapper会误伤回写"不成立→worker回写恒Processing）；4处修正全吸收 |
| draft Writer | v1.md（9章）+ reasoning | 3功能点，design风险7项全落点，术语零泄漏 |
| draft Reviewer 三阶段 | D1-D8 独立核验 + 实查origin/release | **L1，无严重finding**；D7三功能点全A级零分歧；D8风险闭环7/7 |
| Reviewer findings 处置 | 1一般+2提醒 | 全修：BR-3.3补"需新增成功写入"、软删→作废隐藏、补空态 |

## 关键纠错（design+draft 的价值兑现）

4. **design 对抗证伪自身论据**：我 reasoning 里"撤销守卫加mapper会连锁误伤worker回写"被对抗用代码打掉——worker只捞Processing行、回写时恒Processing，守卫条件挡不住它。结论对（守卫加业务层）但理由错，改为"通用共用写入方法不该被单一业务约束污染"。自我审查未及，靠独立对抗抓出。
5. **draft Reviewer L1 一次过**：extract/design 两轮已把硬伤清干净，draft 无严重 finding，仅 1 处措辞精修（实际量落库非零改动）。

## 全流程提问账本

- [产品] 问题全流程共问 2 个（Q1 批次粒度 / Q2 撤销边界），均 extract 阶段当场弹 AskUserQuestion、PM 已答。design/draft 无新增 [产品] 问题（均自决+列出供否决）。**3 个上限还剩 1 个**，留 prototype/评审。
- [研发] R1-R6 非阻塞收集到 §6。[业务] B1 非阻塞。

## 状态

**全链跑完（extract→design→draft→prototype→deliver）**，待 PM 终审 + /harvest 采集。

## Phase 2.6 (prototype) + Phase 3 (deliver)

| 阶段 | 执行 | 结果 |
|------|------|------|
| prototype 真实渲染 | 起 fed.shop-brand + playwright + 改.vue源码 + 还原 | 9 帧真图（7必需帧全覆盖）；agent 自查纠错：04超限从假标改为真触发600>500、补09创建部分跳过帧 |
| deliver 裁剪 | draft v1 → final.md（226行）+ final.docx（9图嵌入）| §3A 逐帧引真图；Step1.4 风险硬保留 |
| deliver 2维验证 | language-compliance + completeness-checker（含G维）| 结构+风险闭环**通过**（G维7/7、F维7帧全覆盖）；语言合规抓软技术词、已全清 |

## 关键纠错（prototype+deliver）

6. **prototype agent 自查纠错**：主体渲染打通后自己核出"04异常态其实360<500没超限=假异常"+"缺创建侧部分跳过帧"，重造真超限600+补09帧。诚实核查未蒙混。
7. **deliver 语言合规**：硬术语/溯源全干净，但软技术词泄漏（缓存一致性/事务粒度/链路/展示层/落库×9/削峰限流）——全翻成业务后果语言（如"缓存一致性"→"补货结果与前台展示对齐"）。

## 全链产出清单

- extract/：v1 v2 + answers（2轮PM答问）
- design/：批量追加库存任务.md + reasoning + adversary
- draft/：v1.md + v1.reasoning + review-report-v1（L1）
- prototypes/PRD-2026-017/：9 png + 9 html存证 + _render-notes + _vue-sources
- deliver/：final.md + final.docx（Word含嵌图）
