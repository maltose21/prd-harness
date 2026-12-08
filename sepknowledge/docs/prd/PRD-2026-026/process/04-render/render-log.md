# 渲染过程记录（新版重渲染 · 2026-10-22；10-23 增量补渲染）

## 10-23 增量补渲染

- 触发：用户"skill 又改了，再次生成"——②于 10-22 17:30-17:34 增量更新（rework_trace.py + SKILL.md 4.7 步 +
  report-template 数据边界"返工轨迹"行 + 自检 19z）；③与入口未变
- 新动作：跑 rework_trace.py 版本链清点 → 02-clean/rework-trace.json/.md（3 版本全零记录、gaps 1 条）；
  process-report.md 三处补（数据边界行/弯路第 5 条/数据来源注释）
- ⚠️ 插曲：上一轮产出的 eval-report.md/html 在磁盘上消失（10-23 09:34 前后被外部删除，git 无记录、
  全仓 find 无果，非本会话删除）——本次按新要求全量重拼 eval-report.md 并重渲染 html，
  内容与上一轮一致 + 同步②两处新增（数据边界行/弯路第 5 条）
- 分值链不变：③ P=15、② Z=6、净提效分 9

## 本次渲染

- 输入：2026-10-22 上午 prd-process-analyzer skill 更新后的 report-template.md 新骨架
- 触发：用户指令"skill 已更新，重新测评下，不要被上一次影响"——旧报告（10-21 改版前）为旧骨架，
  按新版重跑阶段2.5（对话分桶）与阶段3 7.9（采纳率）后整篇重渲染
- 产出：`process/process-report.md`（全文重写）
- html：**不由本 skill 单独渲染**——沿用既有约定，由 prd-eval 入口的
  `render_html.py` 在拼合并报告（eval-report.html）时统一脚本渲染，本目录不手拼 html
- 新增数据源：02-clean/dialogue-summary.md（三桶 6/3/0/3）、03-analyze/adoption-summary.md（两率 4.6%/13.7%）

## 与旧版的差异点（重渲染动因）

1. 数字概览旧版是"AI弹窗提问/PM纠正轮次"6 行旧口径 → 新版前六行固定（对话总次数/纠偏/合理对话/澄清/其他/两率）
2. 旧版"AI 弹窗提问 0"与三桶并存两套互动数字 → 新版并入三桶+总数口径，明细表进互动路径节首
3. 新增"下次怎么少走弯路"四段式（对着数字→为什么→怎么改→预期变化），旧版为编号列表
4. 过程扣分从旧版正文中部挪到文末（只留总扣分一行+指向）
5. 新增两率及其归因（低采纳=PM 亲授框架整篇重写+分层裁剪设计，非 AI 乱删）
6. 新增"先讲人话"黑话翻译节、体检数据边界含检索词留痕状况

## 自查

- 行长：awk 长测 0 行超限
- 章节顺序与模板一致（standard-format.md 对照表）
- 自检清单 19 项全过（report-checklist.md）
- 分值链未动：③ P=15、② Z=6，净提效分 9 由入口合并报告计算，本报告不重复给总评分

## 10-23 合并报告自查（eval-report.md/html）

- 行长：awk 字节口径 0 行超限（含返工轨迹行反复压缩 217→213 字节内）
- 骨架：merge-template 18 节全在（总评4弹点/账本5行/逐条18行/证据备查/关键数字/过程失误/
  输入完整度/问答/流程还原/知识库7列/hooks/数据边界/建议5条/计分口径折叠）
- 只搬不改：净提效分 9 = ③independent_gross 15 − ②total_deduction 6（脚本复验通过）
- 内部记号：正文（计分口径折叠块之前）零泄漏；mapped_to/CP-* 等仅出现在文末折叠块（模板允许）
- 缺失测试：③②产物在盘（process/scored.json、process-scoreed.json、rework-trace 等），
  ③产物位于 process/ 根而非 changepoint-score/ 子目录（路径差异非缺失）
- html：render_html.py 脚本渲染 22564 字节，残留 ** 0 处、details 折叠 2 处、
  返工轨迹行+建议第 5 条均已同步

## 2026-10-23 重渲染（skill 10-23 更新·第三次）

| 步骤 | 动作 | 结果 |
|------|------|------|
| 1 | 采纳率 v2 重跑：compare 重切 308 单元（剔 64 非内容）→ judgements 308 条全量重写 → aggregate 两率 0.0%/38.0% | rule_version=units-2026-10-23 入 units/summary |
| 2 | 7.10 八项对账落盘 analysis-log.md（③=④+⑤+⑥ 校验 6=3+0+3 ✅） | ②SKILL 7.10 必做 |
| 3 | process-report.md 按新骨架重写：首节"一、提效事实"八行同序、删"合理对话"行、两率换 v2、弯路节按根因五要素、过程扣分挪文末 | 全文重排，正文人话不变量保留 |
| 4 | check_process_report.py 准入闸 | **exit 0**（八项齐全同序/无旧口径行/无分数/两率与 v2 一致） |
| 5 | render_html.py 渲染 process-report.html | 23974 字节，自包含无外链，9 表格包裹 |

## 2026-10-23 合并报告重拼（eval-report.md/html · 新四部分 merge-template）

| 步骤 | 动作 | 结果 |
|------|------|------|
| 1 | 按新四部分骨架拼 eval-report.md：总评4弹点（无分数）→ 一、提效事实八行 → 二、提效参考（账本5行/计分口径/逐条判定18行/证据备查/怎么走到终版/过程失误）→ 三、实际生成过程 → 四、优化建议5根因 | "待你确认/需求没提"两边皆无→整节省略（③needs_human=0/input_gap=0） |
| 2 | 分数位置：净提效分 +9 与公式只出现在"二、提效参考"及文末折叠块 | 总评/第一部分零分数字样（grep 验证：仅"分母/第三部分"正常用词） |
| 3 | render_html.py 渲染 eval-report.html | 20049 字节；** 残留 0；details 折叠 2 处（证据备查18条+公式全文挪文末）；scroll 表格 6 个；外链 0；tldr 卡片在 |
| 4 | 行长自查 | awk length()>200 为 0 行 |
| 5 | 只搬不改复验 | 净提效分 9 = ③independent_gross 15 − ②total_deduction 6 |

## 2026-10-24 第四次重生成（skill 红队第二轮修复后·耗时/token 口径大改）

| 步骤 | 动作 | 结果 |
|------|------|------|
| 1 | scan 重跑：新增 time_cost 与 token 三类分解落盘 scan.json | 活跃 2.53h/9 块/跨度 91.13h；未缓存输入 445万/缓存读 1535万/写 0/输出 11.3万（两会话合计，旧口径 1826 万只含主会话且混缓存） |
| 2 | adoption compare 用收窄切法重切：308 单元内容 diff=0，judgements 复用，aggregate 重出 summary | 指纹 units-2026-10-23→units-2026-10-24；两率不变 0.0%/38.0%；summary 带自洽校验与 comparison_scale（体量比 7.5% 仅示收缩） |
| 3 | process-report.md 改口径：耗时行主数改活跃时长（跨度进括注）、token 三类分列、一句话总结/耗时消耗节/数据边界同步、补体量比披露行 | 3 处超 200 字节行折行归零 |
| 4 | check_process_report.py（8 项检查版） | **exit 0**（新增命中：耗时主数=活跃、summary 自洽、体量收缩披露） |
| 5 | render_html.py 渲染 process-report.html | 24421 字节，** 残留 0 |
| 6 | eval-report.md 同步三处：总评耗时弹点、八行表耗时/token 行、体量比披露；渲染 eval-report.html | 20393 字节；fold 折叠 2；scroll 表 8；外链 0；总评无分数字样复验通过 |
