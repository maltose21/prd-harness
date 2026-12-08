# PRD 质量评估卡片

- 域: points-mall
- 域包版本: fallback
- 域包状态: invalid（无效）
- golden PRD 数量: 0
- 降级标签: 低置信/fallback/需建域包
- 可比性: not_comparable（不可比较）
- 算分策略: 只允许低置信诊断，不输出可比较综合分
- 综合分: 不输出（只允许低置信诊断，不输出可比较综合分）
- 等级: 不输出
- 基础等级: 不输出
- 降档规则: 无
- 公式版本: references/_fallback/scoring-rubric.md@2026-09-10, references/_fallback/impact-radius-standard.md@2026-09-10, references/_fallback/quality-check-matrix.md@2026-09-10, references/_fallback/complexity-rules.md@2026-09-10, score.py:p1-p22-deterministic
- 语义影响分布: critical（致命） 0个/0.0%；major（重要） 0个/0.0%；normal（一般） 2个/40.0%；minor（轻微） 3个/60.0%
- 改进优先级: normal（一般）

## 分层结果
- input（输入层）: not_evaluable（不可评） (not_evaluable（不可评）)
- decision（决策层）: not_evaluable（不可评） (not_evaluable（不可评）)
- result（结果层）: 76.0 (evaluable（可评）)

## 跨层降档信号
- result: [yellow（一般）/minor（轻微）] 命中文案环节残留研发口径（message/错误码映射） (ISSUE-001)
- result: [yellow（一般）/minor（轻微）] 正文直接贴接口云文档链接 (ISSUE-002)
- result: [yellow（一般）/normal（一般）] 决策型必检的验收标准章节在最终稿缺失 (ISSUE-003)
- result: [yellow（一般）/normal（一般）] 店铺id区分Cplus/Bplus的功能点在最终稿被压缩 (ISSUE-004)
- result: [green（提醒）/minor（轻微）] PRD正文内嵌大体积base64图片，可读性受损 (ISSUE-005)

## 算分明细
- result（结果层）: base_score=100；total_deduct=24.0

## 结果层扣分
- ISSUE-001: 表述问题 / minor（轻微） / 扣 1.5 分（基础 3.0 × 权重 0.5）
- ISSUE-002: 表述问题 / minor（轻微） / 扣 1.5 分（基础 3.0 × 权重 0.5）
- ISSUE-003: 部分缺失 / normal（一般） / 扣 10.0 分（基础 10.0 × 权重 1.0）
- ISSUE-004: 部分缺失 / normal（一般） / 扣 10.0 分（基础 10.0 × 权重 1.0）
- ISSUE-005: 格式问题 / minor（轻微） / 扣 1.0 分（基础 2.0 × 权重 0.5）

## 评估项激活
- 需求类型: decision
- 必检项: 范围准确、无遗漏、字段定义清晰、流程图、三流/风控、决策逻辑、过度设计、知识接地（没编造事实）、术语统一、来源标注、按模板输出、没出现研发内容
- 可选项: 无

## 纠偏成本
- 纠正次数: 0；方向性纠正: 0；致命问题: 0；成本等级: low

## 问题清单
- [yellow（一般）] 命中文案环节残留研发口径（message/错误码映射）: 交付版最终稿在风控命中文案处写“依赖接口是否下发对应的 message，如果没下发，需要积分商城根据错误码自己映射一个”，出现 message、错误码这类研发/接口口径，属交付版应避免的技术术语（业务语言应为“若风控未返回提示文案，则由积分商城按风险类型映射统一文案”）。 （归因: unknown（未知））
  - 证据: docs/prd/PRD-2026-023/deliver/final.md #L46 — 文案：依赖接口是否下发对应的 message，如果没下发，需要积分商城根据错误码自己映射一个
- [yellow（一般）] 正文直接贴接口云文档链接: 交付版正文末尾直接贴出 joyspace 接口云文档 URL 作为“接口：”一节，属研发内容/接口协议入口，交付版 PRD 正文一般不直接放接口文档链接（可作为附录或研发联调材料）。 （归因: unknown（未知））
  - 证据: docs/prd/PRD-2026-023/deliver/final.md #L48 — **接口：**<https://joyspace.jd.com/pages/mG4t2gmlojUyiGJ4758Z>
- [yellow（一般）] 决策型必检的验收标准章节在最终稿缺失: 按结果质量矩阵，决策型需求范围准确/决策逻辑为必检，且验收标准是可落地性的重要支撑。生成版曾含独立“验收标准”章节（含上线核实降级开关关闭、风控实际生效率监控等防偷懒达标项），最终交付稿精简后未保留独立验收标准章节，关键验收点（如风控是否真生效的监控口径）散落或缺失，下游据此验收会缺抓手。 （归因: unknown（未知））
  - 证据: docs/prd/PRD-2026-023/deliver/final.md §3 功能需求（无§4验收标准） — ## 3. 功能需求 ... #### 降级与异常（涉资损，重点） ... **风控命中拦截文案** ... **接口：**
- [yellow（一般）] 店铺id区分Cplus/Bplus的功能点在最终稿被压缩: 原始输入明确要求“新增必传店铺id、区分Cplus个人版与企业Bplus分别管控”，生成版有独立功能点（店铺id透传+按店铺id判C/B）。最终交付稿把它压进§3.1入参一句“店铺id（区分C/B）”，判定C/B的规则、店铺id为积分侧非主站、取值清单待业务方提供等要点在最终稿弱化，下游对“怎么区分C/B”缺可执行说明。 （归因: unknown（未知））
  - 证据: docs/prd/PRD-2026-023/deliver/final.md #L45 入参 — 店铺 id（区分 C/B）；风控的一些参数
- [green（提醒）] PRD正文内嵌大体积base64图片，可读性受损: 交付版把一张图片以约50万字符的base64内联进markdown正文，编辑器打开呈现大片乱码，影响正文可读性与版本diff；建议改为外链引用（png文件），Word导出照样嵌图。不影响业务内容正确性。 （归因: unknown（未知））
  - 证据: docs/prd/PRD-2026-023/deliver/final.md #L36 内嵌图 — data:image/...(约497369字符base64)

## 未知项
- 输入层（追问覆盖率/有效性/效率）无法评估: 本次生成过程未落盘 transcript（对话记录 jsonl）与 execution_log，观测性体检判 input 层 not_evaluable；不得从 PRD 正文或事后合并的决策记录反推追问，避免作弊。；绕过: 如需评输入层，补录本轮对话为 .jsonl transcript + execution log 后重跑。
- 决策层（代拍/纠正/方案采纳）无法评估: 缺 transcript + execution_log + 独立决策记录三件套中的前两件（decision_record 有，但工具要求三者齐备才评决策层），故 not_evaluable。实际过程中AI有大量代拍决策与一次PM纠正范围（全异业），但无对话流水佐证，不硬评。；绕过: 补 transcript + execution log 后可评 ai_led 模式的代拍与纠正权重。
- issues 归因多为 unknown: 最终交付稿被产品 owner 手工精简改写（用户明确说明“我手动改了一版定稿”），生成版与最终稿差异部分（章节精简、研发口径残留）无法确定是AI生成缺陷还是人工改写取向，故 attribution 保守标 unknown，不甩锅 writer_behavior。；绕过: 对比 draft/v2.md 与 deliver/final.md 的 diff + owner 确认改写意图，可区分生成缺陷与人工取向。

## 反作弊与下一步
- 反作弊标记: llm_judge_claim_without_evidence（judge 提出问题但没有证据）, raw_layer_scores_ignored（已忽略 judge 直接给分）
- 下一步: 运行 prd-domain-standard-builder 建域包，并补产品 owner 确认与具体 source_refs
- 下一步: 补齐可观测性缺失记录；缺失层保持 not_evaluable
- 下一步: 让 LLM judge 按 output-schema.md 重出 JSON，并为每条 issue 与算分信号补完整证据字段
- contract_error: EVIDENCE_LIST_MISSING: scoring_signals.decision.evidence 缺少证据 evidence
- validation_error: DOMAIN_PACK_MISSING: 域包目录不存在: /Users/cuizhaoming1/Documents/trae_projects/ainative1/skills/prd-quality-judge/references/points-mall
