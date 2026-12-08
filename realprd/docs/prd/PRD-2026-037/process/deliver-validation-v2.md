# V2交付版独立两维核验

2026-11-04 · PRD-2026-037。独立语言分支`a8762686d6ffed293`和完整性分支`a467daa26f340acd3`回报，由主流程归档。当前交付MD171行、15520字节，SHA256 `e7e862e87b6c59b6cbedac9db6679b899de5055bf9486deed00f0c9a058f0ae9`；与已验候选相同。不是PM定稿、人审、原型/生产或浏览器视觉验收。

## 1. 语言：初次失败及定点通过

初次候选171行、15526字节，SHA256 `4baf676af6adebd2ce4e62f2571d0ad767efdb216a7daa9cc105501969ffa81d`；完整Read逐行核验170/171，Soft1、Hard0。真实问题为第151行“当前图像节点”是文档解析称谓，不是业务材料名称。保存`process/deliver-candidate-v2-before-language.md`，未覆盖失败。

只将该行改成“2026-11-04补充取得的11张原图”。语言分支实际Read修订行、计算前后hash并比较差异，确认只有第151行变化，未变170行沿用全量结果：**171/171、Soft0、Hard0**。图片替代文本/图注及正文均纳入初次检查，URL/图片路径不是技术正文，Cross是原型名称，00BB80及优先级不计违规。

正式final归档后，语言分支实际执行hash、行字节统计与cmp：`deliver/final.md`和`process/deliver-candidate-v2.md`字节完全相同，当前hash一致，正式稿语言归属通过；未再次全量Read171行，不虚构重复执行。

### 语言读取与操作清单

- 本轮初次全文Read：`/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/deliver-candidate-v2.md`；修后Read第151行。
- 哈希及差异比较（不是Read）：`/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/deliver-candidate-v2-before-language.md`。
- 正式归属hash/cmp/统计（不是Read）：`/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/deliver/final.md`及上述当前候选。
- 本次未新读知识；沿用此前实际全文Read合同：`/Users/cuizhaoming1/.claude/skills/card-language-compliance/SKILL.md`。
- 此前知识锚点未重读：`/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md`、`/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/glossary.md`。
- 唯一判定为合同软技术表达及语言常识，无额外KB依据；不判业务或结构、不打开原图/外链、不修改文件。

## 2. 完整性：候选通过

按deliver模式，不强补draft章节、镜像验收或非功能章。完整Read初次候选，再Read147–156行唯一改词；将改词还原后hash与原候选一致，其他未变。当前候选171行、15520字节、上述e7e862 hash实测，**真实结构及裁剪缺口0**。

| 检查 | 结果 |
|---|---|
| 第1–6章 | 连续、非空；背景、图示、功能、可行性、数据、依赖各有用途 |
| 三功能及九策略 | 有余额5/5、无余额4/4，唯一规则在§3；共用限时/存钱罐准确复用，§2只作图示及差异 |
| 本期8图/全册11图 | 七权益及规范保留解释，全册11张均实际Read且PNG有效，附件及原型章节锚点存在 |
| 图文差异 | 示例不升格，双金额红/限量未绘/按钮候选/色值对象明确处理或待核 |
| 范围/图标 | 当前订单强关联、不引流唤端或无强关联；图标下发与缺错错误处理保留，不扩其他卡或交易 |
| 资金与资格 | 48/72小时、≥1元、≥1000、3%、至高50、真实可享/同档/准确动作入口及完整本赠不丢；P4无新增1元门槛 |
| 空/失败/未知 | 不当0/无资格/无活动，零赠金仍开放，单订单错误隔离 |
| 未决/协同 | D1–D6未写死、8组依赖未闭合；Q6原文冲突及版本/专属可达、Q7图标点位动作/颜色标红限量/历史授权不裁丢 |
| 分析裁剪 | 推理及逐规则来源/分析章节已剥离；关联/机制配对沿用首轮依据，无新增提醒 |

本轮未核原型内容或浏览器布局，不替代D4/D5/D7业务审查，不判语言或评分。独立补报已实际Read当前`deliver/final.md`147–156行，另作全文字节/hash核对：171行、15520字节，e7e862 hash与当前候选一致，正式稿归属通过。正式HTML另作8图附件静态检查，未列为Read或视觉验收。

本次新增Read路径：`/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/deliver/final.md`（147–156行）。正式final与新候选字节一致、当前材料行实际Read及模板/合同支持此归属，最终两维2/2通过。

### 完整性本次实际Read

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/deliver-candidate-v2.md` — 全文；修后147–156行。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-review-input-v2.md` — 全文；不冒称已读随后修订正式draft。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/templates/deliver-template.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/overall/source.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/design/feature-list-v1.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/brd-image-atlas-v2.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/brd-image-atlas-v2.html` — 178–258行。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/brd-scene-coverage-v2.md` — 含定位修订。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/nixYMOSb7G4QuPVbW5Yx/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/zSqJEhdMEujhbHIjmCnd/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/rdlDgoLjBxg3J4sbhoQa/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/t7b0PH0XlRfjVB9VBTrx/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/gEuetzVshSWKHgEWkRFx/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/9EuXp4UhZJaQAMKU3zNX/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/zO1RIj7TpfJ8qZ77QJgI/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/deHrbGFJj6nrtxfFSgJJ/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/41N4m82LTYbXcoPXClfC/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/47N61iJ0fl49C8TGFNy6/original.png`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/images-2026-11-04/dqav7LyU7WiT15gUnJWz/original.png`

沿用首轮已Read，本次不重读：

- `/Users/cuizhaoming1/.claude/skills/card-completeness-checker/SKILL.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/learned-rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-analysis-spines.md`

章节依据模板/合同；覆盖依据候选、draft输入、原文及feature-list；图/场景/引用依据图册、覆盖表、11实读图及静态附件检查。各分支均保持当前模型、只读、不写文件/开Agent/外链访问/Git或发布。
