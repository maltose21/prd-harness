# PRD 质量评估卡片

- 域: sep
- 域包版本: 2026-09-15
- 域包状态: valid（有效）
- golden PRD 数量: 5
- 降级标签: 降级（缺过程数据/反推）
- 知识接地率: 36.8%（每段主张能追溯到具体来源的比例）
- ⚠️ 置信度: 低置信（low）——降级分，不可比较、不可排名或趋势，勿当正式结论；缺失部分为保守反推估值
- 可比性: not_comparable（不可比较）
- 算分策略: 过程数据/画像缺失，缺失部分保守估值反推后出低置信分；只作诊断，不可比较、不可排名或趋势
- 综合分: 47.0（低置信）（含反推估值）
- 等级: D
- 基础等级: D
- 降档规则: 无
- 公式版本: references/_fallback/scoring-rubric.md@2026-09-10, references/_fallback/impact-radius-standard.md@2026-09-10, references/_fallback/quality-check-matrix.md@2026-09-10, references/_fallback/complexity-rules.md@2026-09-10, score.py:p1-p22-deterministic
- 语义影响分布: critical（致命） 0个/0.0%；major（重要） 2个/40.0%；normal（一般） 1个/20.0%；minor（轻微） 2个/40.0%
- 改进优先级: major（重要）

## 分层结果
- input（输入层）: not_evaluable（不可评） (not_evaluable（不可评）)
- decision（决策层）: not_evaluable（不可评） (not_evaluable（不可评）)
- result（结果层）: 27.5 (evaluable（可评）)

## 跨层降档信号
- result: [yellow（一般）/major（重要）] 交付稿缺验收标准、待确认事项、§3A交互页面等核心章节 (ISSUE-001)
- result: [yellow（一般）/major（重要）] 决策型必检流程图缺失 (ISSUE-002)
- result: [yellow（一般）/normal（一般）] 店铺id区分Cplus/Bplus的判定规则被压缩，决策逻辑不完整 (ISSUE-003)
- result: [yellow（一般）/minor（轻微）] 命中文案环节残留研发/接口口径 (ISSUE-004)
- result: [green（提醒）/minor（轻微）] PRD正文内嵌约50万字符base64图片，可读性与可维护性受损 (ISSUE-005)

## 算分明细
- result（结果层）: base_score=100；total_deduct=72.5

## 结果层扣分
- ISSUE-001: 缺核心内容 / major（重要） / 扣 40.0 分（基础 20.0 × 权重 2.0）
- ISSUE-002: 部分缺失 / major（重要） / 扣 20.0 分（基础 10.0 × 权重 2.0）
  - 一致性修正: severity yellow→yellow；impact normal→major
- ISSUE-003: 部分缺失 / normal（一般） / 扣 10.0 分（基础 10.0 × 权重 1.0）
- ISSUE-004: 表述问题 / minor（轻微） / 扣 1.5 分（基础 3.0 × 权重 0.5）
- ISSUE-005: 格式问题 / minor（轻微） / 扣 1.0 分（基础 2.0 × 权重 0.5）

## 评估项激活
- 需求类型: decision
- 必检项: 范围准确、无遗漏、字段定义清晰、流程图、三流/风控、决策逻辑、过度设计、知识接地（没编造事实）、术语统一、来源标注、按模板输出、没出现研发内容
- 可选项: 无

## 纠偏成本
- 纠正次数: 0；方向性纠正: 0；致命问题: 0；成本等级: low

## 问题清单
- [yellow（一般）] 交付稿缺验收标准、待确认事项、§3A交互页面等核心章节: sep 域按模板输出要求交付版必须含背景/用户故事/功能需求/验收/待确认核心章节，交互相关需求须含§3A。本交付稿精简后只剩背景/用户故事/功能需求/降级异常/命中文案，删掉了独立验收标准章节（含上线核实降级开关关闭、风控实际生效率监控等防偷懒达标验收点）、待确认事项章节（大促降级口径fail-open/fail-closed、接入方式A/B、生活服务包类型码防逃逸等待研发/产研项）、以及命中文案的§3A展示形态说明。下游据此验收与联调缺抓手。 （归因: unknown（未知））
  - 证据: output.md 全文章节（止于§3命中文案+接口，无§4验收/§6待确认/§3A） — ## 3. 功能需求 ... #### 降级与异常（涉资损，重点）... **风控命中拦截文案** ... **接口：**<https://joyspace.jd.com/pages/mG4t2gmlojUyiGJ4758Z>
- [yellow（一般）] 决策型必检流程图缺失: sep 域决策型需求必检流程图（状态流转/决策分支必须有图）。本 PRD 核心是风控命中/放行的决策判定，正文用文字与降级异常描述，未提供决策分支流程图（放行条件A-E→调风控→命中拦截/未命中放行/降级放行的分支走向）。缺图后读者需自行拼装分支，易漏降级/静默放行路径。 （归因: unknown（未知））
  - 证据: output.md §3.1 兑换提交前风控校验与命中拦截 — 在新链路提交前置校验链中，对 PLUS 异业权益（类型码 29）兑换在扣积分 / 扣库存 / 发放之前增加一道风控校验；则携带 pin + 店铺 id + 业务组 + 风控场景参数调外部风控系统，命中风险拦截、否则放行。
- [yellow（一般）] 店铺id区分Cplus/Bplus的判定规则被压缩，决策逻辑不完整: 原始输入明确要求新增必传店铺id、按店铺id区分个人版Cplus与企业版Bplus分别管控。sep 域决策型必检决策逻辑清晰可落地。交付稿把该功能点压缩进§3.1入参一句“店铺 id（区分 C/B）；风控的一些参数”，判定C/B的具体规则、店铺id为积分侧非主站店铺、Cplus/Bplus取值清单待业务方提供等要点均缺失，下游对“怎么按店铺id区分C/B并分别管控”无可执行说明。且“风控的一些参数”表述含糊。 （归因: unknown（未知））
  - 证据: output.md §3.1 入参 — 店铺 id（区分 C/B）；风控的一些参数
- [yellow（一般）] 命中文案环节残留研发/接口口径: sep 域要求交付版用业务语言、不出现研发内容。命中文案处写“依赖接口是否下发对应的 message，如果没下发，需要积分商城根据错误码自己映射一个”，出现 message、错误码这类接口/研发口径；且正文末尾直接贴 joyspace 接口云文档链接作为“接口：”一节，属研发联调材料，不宜进交付版正文。业务语言应为“若风控未返回提示文案，则由积分商城按风险类型映射统一文案”。 （归因: unknown（未知））
  - 证据: output.md §3 命中文案 + 接口 — 文案：依赖接口是否下发对应的 message，如果没下发，需要积分商城根据错误码自己映射一个 / **接口：**<https://joyspace.jd.com/pages/mG4t2gmlojUyiGJ4758Z>
- [green（提醒）] PRD正文内嵌约50万字符base64图片，可读性与可维护性受损: 交付版把一张原型图以约497369字符的base64直接内联进markdown正文，编辑器打开呈现大片乱码，影响正文阅读与版本diff。建议改为外链png引用（Word导出照样嵌图）。不影响业务内容正确性，仅格式层面。 （归因: unknown（未知））
  - 证据: docs/prd/PRD-2026-023/deliver/final.md 内嵌图片行 — data:image/...(约497369字符base64，本次评估已从output.md剥离以免撑爆评委上下文)

## 未知项
- 输入层：追问覆盖率、追问有效性、平均追问轮次: 本次生成过程未落盘 transcript（对话 jsonl）与执行日志，体检判 input 层 not_evaluable。按铁律不从 PRD 正文或事后合并的决策记录反推追问。实际过程有多轮 codegraph 取证与一次向 PM 的当场追问（风控覆盖范围），但无对话流水佐证。；绕过: input 层交给 score.py 保守反推（reverse_inferred），标低置信；补 transcript 后重评可升高置信。
- 决策层：AI 代拍数量、PM 纠正次数与方向性纠正: 缺 transcript + 执行日志（decision-record 有合并版，但工具要求过程三件套齐备才评决策层），体检判 decision 层 not_evaluable。按铁律不从 PRD 正文反推代拍/纠正。实际有约8项代拍决策与1次PM范围确认（全异业），但无对话流水独立佐证。；绕过: decision 层交给 score.py 保守反推（reverse_inferred），标低置信、不可比。
- issues 归因（attribution）保守标 unknown: 本交付稿被产品 owner 手工精简改写（用户明确说明手动改了定稿）。生成版draft/v2.md本含独立§4验收/§6待确认/§3A交互，最终稿的章节精简与研发口径残留无法确定是AI生成缺陷还是人工改写取向，故不甩锅 writer_behavior。；绕过: 对比 draft/v2.md 与 deliver/final.md diff + owner 确认改写意图，可区分生成缺陷与人工取向。
- 大促降级口径 fail-open vs fail-closed、接入方式A/B、生活服务包类型码防逃逸: 均为待产研/待研发结论项，生成版列在§6待确认，最终稿精简后未保留；属流转中的开放项，非PRD正文本身缺陷。；绕过: 作为已知开放项随PRD流转，产研/风控方确认后回填。

## 反作弊与下一步
- 反作弊标记: force_complex_applied:状态流转
- 下一步: 补齐可观测性缺失记录；缺失层保持 not_evaluable
