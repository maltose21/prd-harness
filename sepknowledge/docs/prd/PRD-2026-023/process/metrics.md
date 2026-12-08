# PRD-2026-023 过程指标

## Phase 1 (extract)

| 轮次 | 需求点数 | 改动点数 | [产品]问题 | [研发] | [业务] | 🔧 | 知识库自动回答 | 剩余阻塞 |
|------|---------|---------|-----------|--------|--------|-----|--------------|---------|
| v1 | 6 | 7 | 1（已答收敛） | 6 | 2 | 1 | 架构定位/四套风控消歧/pin·店铺id现状/文案现状/降级现状 | 0 |
| v2 | 7 | 7 | 1（已答收敛） | 8 | 2 | 1 | 同上 + reviewer独立复核 | 0 |

- v2 变更：吸收 extract-reviewer 6 条 findings（订正现状风控口径/R1档位措辞/四态改二值/shopId透传口径 + 新增 R7 类型码确认 + R6 依据加强 + 补 R1 验收点）
- extract-reviewer 结论：清单通过、0 严重回修、6 条一般/提醒（已全吸收）

- 唯一 PM 问题：风控覆盖范围 → 答"全部PLUS异业权益"（真弹 AskUserQuestion 当场问、已答）
- 代拍决策：7 项（D1~D7），全部留痕供否决
- 代码取证：3 个 codegraph subagent（现状/链路/对抗），raw 证据落 gap-evidence-v1.md（GE-1-1~11）
- gap 判定：R1 经对抗从"要改底层"降为"配置为主+一小块待风控确认"；R2/R3店铺id/R5/R6=复用；R3判C-B/R4文案=少量新增/小改

## Phase 2 (draft)

| 轮次 | 功能点数 | 质量层级 | Reviewer findings | 结论 |
|------|---------|---------|-------------------|------|
| v1 | 3（R2/R5/R6/R7并入）| L1（自评）| — | Writer 产出 |
| v2 | 3 | **L1（Reviewer独立判定，非降级）**| 3条(F1步号/F3静默放行/F2灰态措辞) 全吸收 | 通过 |

- Reviewer 三阶段隔离：D1 四强断言读码核验全属实；D7 三功能点 A 级、零 trace 分歧
- v1→v2 吸收：F1删错误步号 / F3补两条静默放行路径+风控实际生效率监控 / F2灰态措辞精确化 / +原型发现(展示形态结果弹窗vs toast)

## Phase 2.5 (prototype)

- 路径 A/B 真实渲染成功（C 端真实 build-web 应用真渲染，非手写）
- 产出 4 图 + 4 同名 html 存证：01兑换入口/02二次确认/03风控命中拦截(核心)/04轻提示变体
- 关键发现：现状异业虚拟类兑换失败真实展示位=结果弹窗（非浮层轻提示）→ 反馈进 PRD [研发]项

## Phase 3 (deliver)

| 项 | 结果 |
|----|------|
| final.md 行数 | 232 |
| §3A | 3 功能点对应 + 引 4 张真图 png（各配同名 html）|
| Word 双版 | final.docx，4 图全嵌 word/media |
| completeness-checker | **通过**（F/G/H/I 四维无阻塞；G维风险闭环7条全存活；1条I维幂等只读WARNING已补）|
| language-compliance | 首轮不通过→清洗 A/B/C 档技术术语（plusPointTransaction/demandId/build-web/熔断/双写/fail-closed/QPS/限速器等）后达标；D档域术语(链路/透传)按 skill 不阻断保留 |

- 交付版：`deliver/final.md` + `deliver/final.docx`（Word 含嵌入原型图）
- 全流程仅问 PM 1 次（风控范围）；其余 D1~D8 代拍留痕 + 三方非阻塞项带入待确认
