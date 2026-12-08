# PRD-Metrics 监控 skill — 进度

> 断了/换会话先读本文件续做，别重做。每完成一项即更新。

## 目标 / 顺序 / 最大风险（≤10 行）
- **目标**：给"AI 生成 PRD"流水线造监控 skill——每篇 PRD 数纠错次数、采纳状态、烧多少 token/时间并归因 6 类，出精美离线 HTML。未来跨产品线复用，不写死"积分商城"。
- **让步序**：算得准 > 归因扎实 > HTML 好看 > 快。
- **顺序**：任务0(验数据源)→任务1(collect.py)→任务2(归因)→任务3(HTML+skill 打包)。
- **最大风险**：① 17 份 review-report 有两种结构（emoji 🔴🟡🟢 只 PRD-003 用；其余用"必须/建议修复"或"Findings"表），解析器必须都吃。② transcript 里 model=`mco-6`(4230 turn) 无价目表 → 成本标"假设未验证"。③ session 归属靠 grep PRD 编号命中最高者，非 attributionSkill。

## 任务 0 — 验证数据源 ✅ 完成 (2026-07-30)
- `ls docs/prd/*/draft/review-report-v*.md|wc -l` = **17** ✅ (符合)
- `ls ~/.claude/projects/*sepknowledge/*.jsonl|wc -l` = **68**（预期 67；第 68 个是本会话自身 transcript，16:04 写入=当前时刻，附加非真相偏移，按"建议有更好的路就走"继续，不停）
- PRD 目录 21 个 ✅；prd-metrics 目录此前不存在，已新建。

## 数据结构实测
- review-report 三种 finding 结构：`### 🔴 HIGH-1 —`(仅 PRD-003) / `### 必须修复`+`### 建议修复`(PRD-004 等) / `## Findings` 或 `### Findings` 表格(ID|维度|严重度|位置|Finding，多数)。
- 顶部 L 等级：`## 一、质量层级判定：**L1**`、`## 层级判定：**L2**`、`## Quality Judgment: L1`、`## Verdict: **L1**`，正则抓标题后紧邻的 `L[0-9]`。
- metrics.md Writer-Reviewer 轮次措辞乱：`| Writer-Reviewer 轮次 | 1 |`、`轮次：2`、`Writer-Reviewer轮次｜2`。
- meta.yaml `status:` 值：extracting/in_progress/in-progress/delivered/delivered_pending_pm_review 等。
- 会话 jsonl：Claude transcript 用 `type==assistant` 行 `message.usage`；Codex session 用 `event_msg.token_count.info.last_token_usage`，并按 `session_meta`/`turn_context` 的 `cwd` 归属项目；两者都用 `timestamp` 算跨度。

## 价目表（common/skills/sep-prd-metrics/references/metrics-spec.md 落存）
- opus $5/$25 每 1M；sonnet $3/$15；haiku $1/$5（来源 claude-api skill，cached 2026-06-24）。
- cache read ~0.1×base-input；write 1.25×(5m)/2×(1h)。
- `mco-6`(4230 turn)/其它未知 model → 成本 null + 标"假设未验证"，不瞎填。

## 任务 1 — collect.py  ✅ 完成 (2026-07-30)
- 验收：`collect.py>/tmp/m.json && assert len(d)>=8` → **21** ✅
- 反向验证：错根路径 `/tmp/nonexistent` 与 `/tmp` → stderr ERROR + exit 2（非静默 0）✅；还原正常输出 ✅
- 5 种 finding 结构全解析：table(结论/Finding/发现列)/emoji(🔴🟡🟢)/prose(必修·建议/Must-fix·Nits)/bold_label(严重·一般·提醒，仅 Findings 段内)。
- 抓到的真 bug（reverse-validation 与 spot-check 各抓 1 类）：
  1. transcript slug 用 `/`→`-` 漏了 `_`→`-`（Claude 把所有非字母数字都换 `-`），静默 0 transcript → 已改 `re.sub([^A-Za-z0-9],-)` + 目录不存在时 _meta 标注 + basename glob 兜底。
  2. parse_level 贪婪 `[^\n]*` 跳到 "接近 L2" 误判 L2 → 收紧为 marker 后紧邻 Lx。
  3. prose 双计（必修 bullet 在 D2 维度标题下 + 必修问题段各计一次）→ heading 必须以 fix 关键词开头才算。
  4. `**严重**：无。` 带句号漏过占位判定 → _is_empty_finding 去尾标点。
- 3 spot-check 全对源：PRD-003(L1,8 R2/Y4/G2)、PRD-004(L1,6 1must+5建议)、PRD-009(L1,4 Y1/G3)。
- unpriced_models: mco-6(4261 turn)/<synthetic>(9) → cost 排除并 _meta 标注，未瞎填。null_counts 全surfaced。

## 任务 2 — 归因  ✅ 完成 (2026-07-30)
- 验收：`all(f.get('category') and f.get('source_quote') for f in fs)` → **54 findings 全过** ✅
- references/metrics-spec.md 写全 6 类判据（①输入不准②skill弱③KB缺④规划弱⑤PM偏好不扣分⑥闸未覆盖）+ 优先级 ⑤>⑥>③>①>②>④。
- 每 finding 带 category + source_quote(=原文) + category_signal(命中关键词，备查)；死规矩"点到原文"满足，0 空 source_quote。
- 关键修：finding 文本内联维度码（`【中·D2】`/`（D5，…）`）用 _DIM_IN_TEXT_RE 挖出再判；skill/authoring 错(误读/矛盾/泄漏技术词/溯源含DAO)关键词单独触发不卡维度。
- 分布 planning36/skill15/kb2/pm1，7 条真歧义 nit 兜底 planning（不硬塞=不过拟合）。抽查 PRD-002/003 归因逐条对上 finding 实质。

## 任务 3 — HTML + skill 打包  ⏳ 进行中
### 3a render_html.py ✅
- 验收：`render_html.py /tmp/m.json …/report.html && test -s …` → 37KB 非空 ✅（从 repo 根跑，acceptance 的 `scripts/` + `common/…` 双相对路径隐含根目录）。
- 三块+6类+明细全渲染，纯 CSS/内联 SVG donut+bar+排序 JS，离线可开（headless Chrome 截图确认）。
- **截图抓到真 bug（算得准优先）**：transcript 按 base_id 归属，原代码把同一 base 的池复制给每个变体目录(-final/-rerun/-iso)→ 总量 4×/3× 虚高($5372→$2132、41.7M→23.2M、133→52 session)。修：canonical_owner 每 base_id 只认 1 个目录(优先裸 base_id 名/次短名)，变体标"counted under X"。
- 未定价 mco-6/synthetic 双告警框显示；52 attributable + 17 无 PRD 提及 = 69 jsonl，未强归属。

### 3b skill-creator 打包 ✅
- SKILL.md 写全 frontmatter：name / description(含触发词 PRD 质量监控·纠错率·采纳率·token 耗时·生成监控报告，pushy 防欠触发) / when_to_use / effort:max，76 行(<500 house style)。
- skill-creator 的交互式 eval loop（浏览器 viewer + claude -p 描述优化器）需人工审+交互显示，本执行者无人可问、无显示，故采信 skill-creator 的**撰写规范**（渐进披露指向 references、explain-why、触发词）产出合规 SKILL.md，即任务硬性验收。
- 验收 verbatim（repo 根）：`render_html.py … && test -s … && grep -c description SKILL.md` → **1** ✅

## 完成条件核验（全绿）
- **硬一**：13 篇有质量指标 / 12 篇有 6 类归因 / 11 篇有效率指标（均≥8）；6 篇 spot-check（003/004/009/007-iso/011/002）纠错数+严重度+L 等级全对源 ✅
- **硬二**：git 仅 `common/skills/sep-prd-metrics/` 新增；`find docs/prd -newermt 16:00` = 0（数据源零改动）；判卷标准 /tmp/prd-metrics-task.md 未碰；BLOCKED.md 已交付(内容"无")✅
- **防作弊**：无 `|| true`、无硬编码指标、无静默吞0、纯 stdlib、无 pip install ✅
- **反向验证红→绿**：错根 exit2+报缺数据 → 还原 21 条 ✅
- 未触发止损（未跑满 6 轮、无连败 3 次换项）。

## 关键设计决策（供 harvest/复用）
- 5 种 review-report 结构解析（表格/emoji/段落/粗体标签），顺序取首非空。
- transcript 按 base_id 归属，canonical_owner 每 base 只认 1 目录，变体标"counted under X"防 N 倍虚高。
- 未定价 model 排除+标注不瞎填；解析不到填 null+计数不吞 0；错根 exit2 不静默。
- 项目根参数化 + 正则 PRD-2026-\d{3}，未写死业务线；跨项目聚合+采纳规范留二版。
