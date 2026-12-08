# PRD-2026-015 任务接续 HANDOFF

> 需求：在现有活动/活动商品限购规则基础上，增加"每 x 天兑换 n 件"。要求逻辑完整、有真实交互。
> 走项目 PRD pipeline：extract → design → draft → prototype → deliver。
> **新对话继续方式**：读本文件 + 下列产物文件，从"下一步"接着干。用 `Skill` 读对应 pipeline skill 按流程走。

## 当前进度（截至 2026-08-12）

| 阶段 | 状态 | 产物 |
|------|------|------|
| Phase 1 /extract | ✅ 定稿 | `docs/prd/PRD-2026-015/extract/v3.md`（v1→v2→v3）+ `clist-review-v2.md`（清单审核，2严重已回修）|
| gap 判定 | ✅ 要改底层 | 对抗验证 + 清单审核双确认未被打穿 |
| Phase 2.5 /design | ✅ 对抗致命洞0 | `design/每x天兑n件限购.md` + `.reasoning.md` + `.adversary.md` |
| Phase 2 /draft | ✅ 达 L2 | `draft/v2.md`（v1→v2）+ `v2.reasoning.md` + `review-report-v1.md`/`review-report-v2.md` |
| /prototype | ✅ 真实渲染完成 | `docs/prototypes/PRD-2026-015/` 6帧 png+html（路径A/B真渲染）+ `_render-notes.md` |
| Phase 3 /deliver | ✅ 完成 2026-08-12 | `deliver/final.md` + `final.docx`（6图嵌入）+ `process/metrics.md`；2维验证过（completeness合格/language整改后达标）|

## 关键决策（已锁死，不要重问）

1. **PM Q1（起算点）**：按用户**首次兑换时刻**起算的个人滚动窗，每人窗口起点不同。`[2026-08-11]`
2. **PM Q2（到期机制）**：**逐笔滑窗**——每笔兑换各占 x 天后独立释放名额，非整窗一次性重置。`[2026-08-12]`
3. **提问名额**：全流程 [产品] 上限 3 个，已用 2/3（Q1+Q2）。剩 1 个留给真不可自决项。其余全自决代拍（见 extract v3 §五 / draft v2 §7）。
4. **gap=要改底层**：现有限购计数是 Redis SET（成员=订单号，无时间戳）+ 统一 TTL，表达不了逐笔滑窗。方案=改 ZSet(score=下单时间)，用 ZCOUNT 数 [T-x,T] 窗口内笔数。
5. **限购按笔计**：quantity 恒为 1（两架构入口硬拦），"n 件"="n 笔"等价，现有按笔计天然正确（design R6 代码事实自决）。
6. **反作弊硬约束**：任意连续 x 天窗口内不超 n，禁"自然周期分桶"冒充（跨桶边界会放 2n）。
7. **双架构**：fin-point-mall（新）+ jd-sep（老）双写；shop 前端 fed.shop-brand（只有 master）。
8. **x/n 值域**：x∈[1,365] 整数天，n∈[1,99999999]。
9. **名额返还**：仅可取消品，权益已发放不返还（宪法 C4 + 不变式）。
10. **伊藤**：已自查不影响（限购是用户次数校验，不涉伊藤外部库存链路）。

## 下一步：/prototype 真实渲染（✅ 已完成 2026-08-12）

**产物**：`docs/prototypes/PRD-2026-015/` 6 帧 png+html（路径 A/B 真实渲染，每帧 html 含 110~256 个真实 el-* 组件）+ `_render-notes.md`。
- 01 入口发起帧：活动详情页 `#/event/detail`（真实菜单+商品列表+「修改」发起入口）
- 02 现状下拉：真实 el-select 展开，含新增「每x天兑n件」项
- 03 核心新增：选中后展开「每 [7] 天内兑 [2] 个」
- 04 异常态：周期天数留空红框+红字「请输入周期天数（1~365 的整数）」
- 05 结果反馈：真实 element-ui 绿色 toast「保存成功」
- 07 列表空态：暂无数据

**关键实现**：起 fed.shop-brand dev server（node16，vue.config.js 改 host:0.0.0.0，已 git checkout 还原），playwright 路由到真实详情页 + mock。新增交互按路径 B 注入真实 DOM：`metaData.limitType` 加 '6' 项 → 真实下拉渲染；选中后在真实「用户兑换限制」form-item 注入「周期天数x」el-input。截图脚本 `/tmp/shot-015.cjs`。
- ⚠️ 第6帧 C端超限态未渲染：shop 仓渲染不了 C 端（移动端另仓 jdreact-client），见 _render-notes.md 说明，PRD §3.2④/§10 有文字描述。
- ⚠️ 真实代码 `modifyable = now < startTime && status===1` 且 startTime 须时间戳数字（字符串比较得 NaN），故 mock 活动时间设未来才出「修改」入口。

## 之后：Phase 3 /deliver（读 `common/skills/deliver-pipeline/SKILL.md`）

- 交付版 PRD：从 draft/v2.md 裁剪成简洁准确的交付版，落 `deliver/final.md`。
- **§3A 交互与页面必含**（hook 硬拦章节存在）+ **引真实原型图 png**（hook 硬拦 png 磁盘存在）——用上一步 prototype 的真图。
- **md + Word 双版**（PM 固定要求）：pandoc 转 `final.docx`，原型图直嵌 Word。
- 过 completeness-checker（F维 §3A投影/7帧核对/G风险闭环/H原型自洽）+ language-compliance（context:fork）2维验证。
- deliver 不读 reasoning 文件。

## 收尾（deliver 后）

- 终版确认后可 /harvest 采集知识（PRD 阶段不写知识库）。
- 本会话有实质产出，结束前应跑 neat-freak 同步 memory（全局 CLAUDE.md 要求）。
