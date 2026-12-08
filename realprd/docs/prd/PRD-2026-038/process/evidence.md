# 本次依据与能力核验

日期：2026-10-29。需求：外卖 APP 1分钱月卡即买即用，仅卡中台部分。

## 1. 原始材料

- JoySpace：[BRD-外卖APP 1分钱月卡即买即用链路](https://joyspace.jd.com/pages/KddHVEdC7G43WIDIZhHd)。已完整读取 Markdown 和原始 JSON 块；原文保存在 `../source/raw/BRD.md`、`../source/raw/joyspace.json`，块数据保存在 `../source/blocks/blocks.json`。
- 卡中台截图：`../source/images/channel.png`。已实际读图，并放大核对参数区。
- 3 张线上样式图：`../source/images/store-page.png`、`settlement-page.png`、`card-dialog.png`。已实际读图；它们是 BRD 标明的线上现状图，不是本次新原型。
- Markdown 生成的 `/v2/pages/{page}/file/{id}/link` 返回 errCode=1；原始块的 `/v1/files/{id}/link` 成功下载图片。未提取或打印凭证。
- 原始块还包含行云需求链接，demandId=4892672；本次未读取行云正文，不能声称用其补全了需求。

## 2. 截图提供的传参契约

截图客户端信息行：`clientInfo`，类型 `Map<String, Object>`。

| 业务信息 | 原始字段 | BRD 截图取值 | 证据性质 |
|---|---|---|---|
| 外卖 APP 应用标识 | `x_app_key` | `ozwma5fg1fust7kb` | 截图称 Color 网关参数；示例值，不等同已确认生产值，需联调核对 |
| 超级月卡访问来源 | `superMonthCardRechargeSource` | 字符串 `"5"` | 截图称访问来源、找缪凯分配固定值，示例为字符串 `"5"`；按 BRD 作为本次接入值，联调确认分配口径 |

这些是原始材料给出的技术载体，只用于对接核验。产品 PRD 正文用业务名称、来源和取值表达，不另造字段、配置或协议。

## 3. 职责核验

BRD §5 卡中台行只要求：购物车和结算请求月卡权益下发时，给月卡 SOA 透传特殊渠道值。购物车行明确提供应用标识及渠道值。

- 卡中台：提供调用所需渠道信息，沿已有月卡权益查询链路处理返回结果。
- 月卡 SOA：外卖 APP 新客 + 月卡新客双条件、渠道隔离、目标月卡商品和身份下发。
- 购物车中台：向卡中台传应用标识/渠道值；价格供门详和结算使用。
- 门详/结算前台：展示、勾选与“新客专享”文案。
- 结算页中台：订单中记录 SOA 下发的用户命中身份。

依据：BRD §5；`knowledge/core/global.md` 外部系统依赖；Product 域包 meal-card/recommendation/settlement 的 scope_boundary.md。普通购物卡新人标签由卡中台查询的旧规则，不可套成月卡双新识别，本次以 BRD 明确分工为准。

## 4. 本地代码核验与新鲜度

最新已找到代码快照：`knowledge/code-context/virtual-card-sdk`，commit `43de5317c`，2026-07-01。额外检查 `ai_native/virtual-card-sdk`、`prdswitch/virtual-card-sdk`，均为 `c31bdc97f`，2026-05-28，比项目内快照更旧。未拉取远程代码、未做现网调用或联调。

### 已核实的快照事实（不等同现网）

| 判断 | 证据 |
|---|---|
| 已有月卡权益查询通道，可复用 | `knowledge/core/meal-card.md:296-315`；`virtual-card-sdk-service/src/main/java/com/jd/trade/card/integrate/service/strategy/shopcard/QueryMonthlyCardRechargeInfoStrategy.java:55-81` |
| 查询 DTO 未包含上述客户端信息和两项新参数 | `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/dto/mealcard/MonthlyCardRulesReqDTO.java:12-25` |
| 请求构造包含用户、地址、风控扩展和屏蔽标签，未见应用标识/访问来源 | `QueryMonthlyCardRechargeInfoStrategy.java:162-189` |
| 最终 SOA 转换未传客户端信息及这两项参数，不能把内部扩展容器存在当端到端透传已实现 | `virtual-card-sdk-rpc/src/main/java/com/jd/trade/card/rpc/convert/CardConvertUtil.java:109-124` |
| 返回已有商品、售价、身份等转换能力，不需要据 BRD 增造价格或新客字段 | `CardConvertUtil.java:141-159`；`knowledge/core/meal-card.md:307-313` |

入口全集查询：公共推荐入口 `CommonRechargeInfoServiceImpl.java:489`、提单校验入口 `MonthlyCardRechargeInfoCheckStrategy.java:594`、充值档位查询路由 `QueryVirtualCardRechargeInfoService.java:260`；它们均指向既有月卡查询策略。已全文检索生产源码中 `clientInfo`、`x_app_key`、`superMonthCardRechargeSource`，未找到月卡查询中的实现。非月卡消息示例的 clientInfo 不构成复用证据。

定性：**复用既有查询通道 + 补充业务信息透传**。快照中确有端到端传参缺口；现网是否已补齐仍需研发核实，不能直接判定“必须新增接口”，也不能判定“零开发已完成”。

## 5. BRD 逻辑人工复核（不是独立 skill 审查）

- 3.3万 / 12万 = 27.5%，与 BRD 一致。
- 17,517 × 4.3 = 75,323.1，约 7.5万，近似一致。
- 75,000 × 2% × 15% = 225 单/月，与 BRD 一致。
- 1.1 × 1.1 − 1 = 21%，与 BRD 假设计算一致；这是业务预估，不是已实现收益，也不作为卡中台技术验收。
- 一期目标 10月14日、项目节奏 11月24日、部分模块 1208、卡中台 1124 不一致；不替用户选定最终排期。

## 6. 流程与独立审查状态

- card-extract-pipeline 初次调用 Unknown skill；客户端后续注册恢复后调用成功。
- card-knowledge-loader、card-question-router、card-solution-design、card-draft-pipeline 均已加载。
- card-brd-logic-critic 独立调用两次均未成功产生审查：429、Stream ended without receiving any events。
- card-reality-gap-checker 独立调用两次均429，无有效判定报告。
- card-scope-filter 独立审查成功：阻塞型产品问题0，Q1研发/Q2业务非阻塞，4类外部职责仅列依赖；有实际读取清单。
- card-prd-writer 首次独立调用429，无写稿产物。不得把主流程补写称为独立 Writer 成功。
- 后续独立 design/draft 审查结果另存对应目录；只有实际报告通过才可更新质量状态。

PRD 阶段未写知识库、未修改业务代码、未发布到外部空间。
