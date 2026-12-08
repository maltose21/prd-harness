# SEP 生成、修订、定稿的自动留痕

本文件由 extract/draft/deliver 入口强制执行，不要求用户单独运行指标技能。只写本地，不入库或发布。

## 路径和原始证据

`P` 为用户指定且存在 AGENTS.md、common/skills 的项目根，不能把当前 shell 目录当项目根；`D="$P/docs/prd/$PRD_ID"`，`F="$P/common/skills/sep-prd-metrics/scripts/flow.py"`。安装技能后仍以传入项目根取知识和模板，不绑定本机路径。Python标准库即可。
稳定ID使用原始真人消息ID／工具调用ID／响应ID，加阶段或动作后缀；不能用时间戳生成新ID来绕过去重。没有身份或usage证据就记录缺源，不猜真人数/token，不让用户填比例。

## 三处实际入口

1. **extract开始**：原样存 original-input.md 后，记录原始真人start（初始需求不计后续互动）。每个实际阶段开始／结束都写事件；设计和原型不需要时在route记录理由，不运行它们。不得只读技能后手写稿冒充执行。
2. **生成和修订**：每次Writer产出先记录base快照；每个真人后续消息记录human及clarification/correction/approval/other，自动重试／系统注入／工具加载记automatic，不能计真人。内部修正和失败分别留事件。每次调用后自动刷新本篇指标，版本号按目录最大值递增，修订cycle用触发真人消息ID，循环轮次与版本号分开。
3. **首次阅读和接受**：第一次将完整稿交用户前冻结first-delivery；以后修订不能重置该角色。只有真实真人接受消息到达才记录accept并冻结accepted。接受仅代表内容接受，prod-review须有另外的产研评审证据。

```bash
python3 "$F" event --prd-dir "$D" --id "$MESSAGE_ID" --kind start --actor human --evidence "$SOURCE_LOCATION"
python3 "$F" event --prd-dir "$D" --id "$CALL_ID:base" --kind artifact --actor assistant --stage draft --evidence "$SOURCE_LOCATION" --artifact "$D/draft/v1.md" --role base
python3 "$F" event --prd-dir "$D" --id "$MESSAGE_ID" --kind human --actor human --category correction --evidence "$SOURCE_LOCATION"
python3 "$F" event --prd-dir "$D" --id "$CALL_ID:first" --kind artifact --actor assistant --stage deliver --evidence "$SOURCE_LOCATION" --artifact "$D/deliver/final.md" --role first-delivery
python3 "$F" event --prd-dir "$D" --id "$MESSAGE_ID:accept" --kind accept --actor human --evidence "$SOURCE_LOCATION" --artifact "$D/deliver/final.md" --role accepted
```

每个event成功后自动refresh；失败必须报告并恢复，不得声称留痕完整。单一账本 `process/events.jsonl`；快照在 `process/snapshots/`，指标JSON/MD均由它复算。相同事件ID同内容幂等，不同内容冲突报错。phase end不等于审核通过；调用入口success也不等于有效报告。

## 有效独立审核

主流程先计算当前稿SHA256，把目标、必审维度与读取清单要求交给独立Reviewer。只读Reviewer返回正文，由主流程原样保存；不得让主流程自检代替。Reviewer末尾返回以下元数据，实际调用ID由主流程与返回调用记录绑定；缺证据不能填unknown或占位。先判后对照的分阶段读取仍按Reviewer技能执行。

```text
<!-- sep-review: {"target_sha256":"当前稿实际SHA256","status":"complete","context":"independent","covered":["D1","D2","D3","D4","D5","D6","D7","D8","D9"],"level":"L1","reviewer_call_id":"实际独立调用ID"} -->
```

extract必审D1-D5且正文有阶段1/2/3、Findings、Summary；draft必审D1-D9且有L0/L1 Checks、Findings、D7-A/B、D8、D9、Summary。已核后判不适用也写理由，未执行不计covered。deliver独立执行language-compliance、completeness两维，保存两份原始结果并合并 `deliver/validation-report.md`；合并报告附两维实际调用ID、覆盖与final SHA256。任一失败，返回failed及未审维度，不能造complete。

```bash
python3 "$F" check-review --prd-dir "$D" --stage draft --draft "$D/draft/v1.md" --report "$D/draft/review-report-v1.md"
python3 "$F" event --prd-dir "$D" --id "$CALL_ID:review" --cycle "$CYCLE_ID" --kind review --actor assistant --stage draft --evidence "$SOURCE_LOCATION" --draft "$D/draft/v1.md" --report "$D/draft/review-report-v1.md"
```

check-review返回valid与passed：报告有效但L0仍不通过。空、坏、旧稿、缺维度／调用证据的报告不得记录review，改记录review-failed（可带现有报告和当前稿，也可仅记录失败证据）。审核调用和恢复失败均计入既有每cycle三次上限；达到上限保存未审／未收敛状态，不能再重试或把降级洗成L1。资损、风险丢失、矛盾等不可降级项仍退回。

## route和条件前置

extract把**职责四分类**保存 `process/scope-vN.json`（需求项、负责方、归属依据、分类[本方新增/本方复用/本方不做/外部依赖]、授权来源、待核现状），现状核验后更新本方新增／复用结论。Step 0.5 的需求成立性四问结论另存 `process/premise-vN.json`（需求项、四问各自结论、证据file:line或"已确认无现成接口+查了哪里"）。route示例：

```json
{"profile":"return-fields","shape":"feature","modules":["ware-stock"],"design_required":false,"prototype_required":false,"design_skip_reason":"仅新增返回字段，未发现底层gap","prototype_skip_reason":"没有本方新增UI"}
```

```json
{"profile":"return-fields","shape":"integration","modules":["exchange"],"design_required":false,"prototype_required":false,"design_skip_reason":"能力现成，调用方直连，本方零改造","prototype_skip_reason":"页面在对方侧，本方无UI"}
```

profile取return-fields/interaction/rules，不新增第五主类型。**shape取feature/integration/mixed**，由职责四分类结果决定：全部需求点落「本方不做」=integration（正文走 `common/templates/prd-integration-template.md`，Reviewer的D7/D9/因子锚点判n/a）；部分落=mixed；其余=feature。shape缺失视为extract未完成Step 1.5，不得进draft。design_required只由实证底层gap决定；prototype_required只由本方新增UI决定。命中时必须实际执行并记录stage-start/end及产物，未命中记录理由。
交付收尾实际执行 `python3 "$F" check-completion --prd-dir "$D"`；它核当前版本独立报告、route、Word和必需阶段记录，不替代业务审核。失败只能说明达到的阶段、未审项和降级，不报告全流程完成。Stop只核本次PRD，不扫描历史稿给本次假绿。

## token与真人来源

原生响应usage可以随event记录 `--response-id "$RESPONSE_ID" --usage-json "$USAGE_JSON"`，缺原始usage不能推算。
使用可读原始Claude形状JSONL时：`refresh --prd-dir "$D" --transcript "$TRANSCRIPT" --from-line "$START_LINE" --until-line "$ACCEPT_LINE"`。自动确定本次需求起止行并存证，接受后复盘不能读进定稿后的分析成本。缺对应格式或范围时只报告覆盖不足；Zero/Codex来源不能先假定与Claude相同。
同response ID的多个内容块原文全留，usage按字段最大累计快照只计一次并标冲突；不同ID真实重试照计。缓存分项去重，reasoning不再叠加到已包含它的output；缺ID的观测值注明未去重，不能宣称完整成本。真人按稳定ID幂等，不按相同文本去重；自动提醒、Tool loaded、system-reminder、任务通知和技能注入排除。分类没有证据时unknown，不能猜。

## 接受后自动两率

accept自动生成 `process/adoption/adoption-units.json`，文本率立即可算；主流程读取首次交付与接受快照，对每个非逐字单元自动判kept/changed/dropped并写 `process/adoption/adoption-judgements.json`，带 `initial_sha256`、`final_sha256` 和 `judgements` 列表（id/semantic/note；changed必须difference）。不是让用户判比例。
随后实际执行refresh（可传--judgements）；缺判定、版本错配或判定失败时语义率null＋原因，绝不用字面相似度代替。两率不是准确率或实测省时，语义率注明AI判定。单元算法复用prd-process-analyzer `units-2026-10-24`，本地副本为scripts/adoption_rate.py，口径更新须记录版本。
