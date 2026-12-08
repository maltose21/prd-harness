---
name: jdbean-prd-framework-trained
description: 京豆 PRD 生成思维框架已用 ~30 篇 PM 历史 PRD 一手训练 + 6轮深化收敛（2026-06-23）；京豆特有模式、证据位置、防过拟合纪律
metadata: 
  node_type: memory
  type: project
  originSessionId: f303df75-c556-43f7-a46e-b04461802356
---

京豆知识库项目的 PRD 生成思维框架已用 **PM 历史 PRD 一手训练 + 6 轮深化，已 factor 级饱和收敛 + rubric 级一致性收敛**（2026-06-23；原20篇+扩展10篇新域，全部一手 markdown 非总结）。

**前4轮深化（goal:不计token再来3遍）**：
- Round1 全量抽取+逆向验证+综合 → 框架京豆实证化
- Round2 独立盲抽20篇(评分者间信度=高,核心稳定) + 全skill/agent再审计(修复"新模式只进factors没接generators"关键bug) + 扩展语料新域检验 → 闭合6跨域缺口
- Round3 生成式验证(盲生成vs真实PM diff,4域53-80%覆盖,核心近100%,常超真实PRD) → 闭合5缺口
- Round4 红队5场景+饱和度 → **factor级收敛**(4必补→0新因子→1薄缺口,误报60%,核心稳定)。仅THIN补2候选

**后3轮 agent-team 深化（goal:再做三遍用agent team多维优化验证）**：
- Round5 5-lens 并行审计(一致性/简洁/可用性/模块均衡/卡中台残留) → 修复5严重(判级desync→单一真相源/L1-6补F2/普通豆错误描述/发豆双类型/glossary强制加载)+10一般+卡中台残留(7条高置信示例替换)
- Round6 4-lens 生成式/对抗验证(全PRD生成diff/闸门对抗/交叉评分/eval扩展) → 抓到 **CN6 broken-chain**(与R5 S2修F2同型:模式在骨架+reviewer但判级路径全缺,可被降级放过) → CN6 6处传播+CN2/COMP1条件标记对齐+M9/M16补齐;新增 holdout-4 POP写 eval 案例
- Round7 终审 → **rubric级一致性收敛**(决策类A级三源一致/CN6齐/零卡中台泄漏/core未污染)
- 收敛声明见 docs/training/round4/convergence-declaration.md + docs/training/round7/CONVERGENCE.md。继续深化=过拟合。
- **R5-7 关键教训**：收敛后的剩余问题几乎全是"判级标准在 spines/checklist/L1-6 多处各写一遍→漂移"的 broken-chain 型(F2/CN6 同根)。新模式必须同时进**骨架+判级路径(A级锚点+L1-6+checklist)+reviewer+hooks 全链**,否则"exists but doesn't bite"。单一真相源=spines §一 A级锚点。

**Why**：框架原从卡中台域 7 篇 PRD 提炼（M1-M17），用京豆真实 PRD 重标定+扩展语料新域加固，覆盖全京豆域。

**证据与产物位置**（一手材料，跨会话可复用）：
- `docs/training/raw-prds/*.md` — 20 篇 PRD 一手原文（joyclaw get_normal_markdown_content 抓取，非总结）+ 大盘规则 docx
- `docs/training/extraction/{NN}-extract.json` — 每篇思维抽取（带原文引用）
- `docs/training/extraction/_aggregate.md` — **驱动所有框架修改的单一真相源**（de-overfit，模式强度/京豆特有模式/新因子/骨架族/过拟合陷阱）
- `docs/training/MASTER-PLAN.md` — 主计划+断点状态
- `docs/training/rounds/phase1-skill-audit.md` + `phase3-framework-rewrite.md` — 修改记录

**京豆特有模式（已写入框架,卡中台无）**：
- 三条逆向语义 CN5：回滚(还原)/逆向退豆(聚宝盆触发京豆执行)/过期；**是否重算有效期=产品决策开关非固定语义**；过期有延期宽限窗口(每笔一次)
- M17 京豆形态=**错误码对照表**(code×message×字段状态+复用去重)，不是缺口
- 多维屏蔽叠加裁决 F2(sendpay位+buid站点+scope渠道编码+人工∪风控并集)
- 京享值分档抵扣 50%-90%；SN 幂等(发豆/写类必查不豁免)；营销豆 marketingBalance0-4 分桶
- 到账模式二分+双时钟(领取30天 vs 资产180天)；资损不对称→保守默认；防薅羊毛反刷单
- 黑名单管理标准子模式；4 骨架族(运营后台四列表主力/标准feature/登记列schema/stub)
- **扩展语料新增(R2/R3/R4)**：MG-MIGRATE资产币值迁移子骨架(并存期治理三件套/换算全链路一致/存量刷数/下游对账/借机改规则) / EX1预扣实付差额回补 / EX2延迟确认窗口+追溯止损 / EX3跨主体账面穿透中性 / EX4资源验资前置 / EX5能力降级对冲资损保守 / M9b干系人三角色 / 后台CRUD交互件 / 下游联动面 / 需求体量自适应(防过度追问轻量需求) / CN5候选第4态冻结(可逆挂起)

**How to apply**：改框架前先读 `_aggregate.md` + `round2/generality-gaps.md` + `round4/convergence-declaration.md`。通用化纪律：≥2篇跨≥2模块才算通法，n=1降级"候选"(当前~14处候选,复现才promote)。[实证#NN]=问题load-bearing非答案。对称性必走"豆种×业务线(自营/POP)×正逆向"三轴。**收敛后=维护非扩张**：真实京豆PRD替换~45处卡中台残留示例(/extract-thinking);候选层复现才升级。

相关：[[knowledge-no-prd-content]]（PRD阶段不写知识库，训练产物在 docs/training/ 非 knowledge/）
