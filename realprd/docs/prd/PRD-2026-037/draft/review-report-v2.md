# V2首次图文与场景定点审查

2026-11-04 · PRD-2026-037。独立Reviewer `a2f1279690c1d120d` 回报，由主流程归档。对象为初次去推理稿312行、49981字节，SHA256 `c9dd18cd3ce358b6984d6c05e7b296b54f66de6cd06e1c8dadce57f328fce49b`；该快照保存在`process/draft-review-input-v2-before-language.md`。本报告是D4/D5/D7受影响规则复验及11图核对，不是重跑全量D1–D7、第二次clean-context或整体L2认证。

## 1. 结论与层级边界

受影响业务规则未发现新增缺陷，满足对应L1要求；存在附属场景表draft/交付版定位身份未注明的L2提醒。Reviewer后续消息明确：不是失效引用、正文不存在或业务遗漏，其本轮未重读当前final，不能把交付版第2节拿来要求draft同章。

主流程另运行新鲜L0发现初次稿正文JSON为真实技术措辞、附件绝对路径和原型URL被不豁免链接的扫描器误报。初次稿L0未通过，不以本报告业务复验代替门禁。Writer已回最小修复；修后独立定点结果另归档`draft/review-report-v2.1.md`。本报告不判final已验、生产/上线或用户定稿。

## 2. 受影响规则

| 核对 | 初次去推理稿行号（1起算） | 结果 |
|---|---|---|
| C1订单强关联 | 62；V16 207 | 强订单关联及不引流/唤端/无强关联均有落点，不以商品适用绕过，不扩外部功能 |
| 图标下发/缺失错配 | 111、171、V17 208、Q7 232 | 卡中台下发与订单/选中超市卡/权益对应图标，缺错沿错误分支，不扩其他卡设计 |
| 背景色对象 | 115、V19 210、Q7 232 | 原文00BB80保留，对象待Q7，不自行定整条绿/粉 |
| 标红/限量 | 67、115、128、210 | 双金额红不推翻一个数标红；限量未绘不撤销要求或造限量 |
| 普通按钮与送/赠 | Z3 97；148、201、210、250 | 去充值仅D4候选，D4/Q5/Q7不关闭，500/20不固化档位，送不替正文赠 |
| 七图/九策略 | 124–154；V18 209 | I1→B0；I2→B1/Z0；I3→B2；I4→B3/Z1；I5→B4；I6→Z2；I7→Z3；I8规范；路径与实际打开图片对应 |
| 原型仅引用 | 158–163；209 | 未打开/核验内容，链接不证明承接，上轮图册一致；本分支未核源JSON |
| 单店5源表冲突 | C2 63；Q6 231；V20 211 | 实际完整零余额仍C2，源表不假改组、外层排序不改，Q6 OPEN |
| Q7协同 | 232 | 图标/订单关联/颜色对象/单双金额红/限量/按钮/入口/历史授权均在 |
| 九策略关键差异 | 62–98 | 48/72小时、≥1元、OR/AND、3%、至高50及原顺序保留；P4不加1元门槛 |
| 正常空/失败/未知 | C4/C5 65–66；98、165–171 | 明确未中才继续，未知不当0/无活动/无资格，不以低级或旧引导掩盖；正常空不造赠金，单订单隔离 |
| D1–D6/Q1–Q8 | 11–12、222–256、293–299、311 | 未决身份不变，图/测试不升格生产资格、供给、容量或用户确认 |

“保留”是与原文/上轮已读知识和正文的对账，不是Reviewer逐字读取draft/v1或源码差分。V16–V20分别有输入→可观察结果，原图与原型只能静态引用检查；正文明确为待执行测试，代拍须先确认，不是假生产测试。

## 3. 原图与场景

完整图像逐项报告见`process/brd-image-review-v2.md`。本分支实际打开11张：七权益、点位规范、存档H1、品牌动线及健康4元/24小时/去领取实例；说明映射准确，三整体图不扩本期。TOM FORD、618.68、待付款、倒计时和示例权益金额不构成准入/阈值，绿色肉眼不证明精确色值或对象。

14外层分类成立：4品牌排除、9全局选中超市卡后条件承接、1源表冲突；不是14个均无歧义或生产已支持。

## 4. 读取清单

### 本次新读：正文/图册/场景表及11张PNG

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/draft-review-input-v2.md` — 初次c9dd版本全文。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/brd-image-atlas-v2.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/process/brd-scene-coverage-v2.md`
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

### 上轮已读、本轮沿用

- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/overall/source.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/deliver/final.md` — 修订前。
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/design/feature-list-v1.md`
- `/Users/cuizhaoming1/.claude/skills/card-prd-reviewer/SKILL.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/prd-writing-contract.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/requirement-type-spines.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/thinking-model-checklist.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/process/thinking-model-grading.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/card-platform-constitution.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/learned-rules.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/recommendation.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/my-cards.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/recommendation/scope_boundary.md`
- `/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/product-prd-framework/03_domain_packs/my-cards/scope_boundary.md`

没有Read正式draft推理、Writer manifest、原型、源JSON、无权限历史文档、实际源码或生产数据；未独立重算主流程hash、不冒称采集签名复核。未写文件/下载/Git/改模型或另分派。后续消息更正只改定位身份结论，没有新增Read，不当用户确认。
