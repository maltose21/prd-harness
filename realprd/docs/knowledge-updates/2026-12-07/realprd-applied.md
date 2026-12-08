# realprd 代码知识更新应用报告

- 应用日期：2026-12-08
- 确认包：`docs/knowledge-updates/2026-12-07/realprd-code-update-candidates.md` / `.json`
- 用户确认：选择“按报告写入”，覆盖 F01-F16、C01-C06 与 3 张判断卡的逐项处置。
- 代码仓：`virtual-card-sdk`
- 基线：`d64d594a863555f65ca4e8e3042569274444007e`
- 目标：`872c5a57a6a189fc1af74974635ebdd4bd82347e`（origin/master，2026-11-18）
- 执行边界：未 fetch/pull/checkout，未提交，未修改 Product 层或 v2 cards。以下行号均按目标快照。

## 1. F01-F16 实际写入

所有条目的目标证据 commit 均为 `872c5a57a6a189fc1af74974635ebdd4bd82347e`；“变更 commit”记录实际引入/最终修正提交。

| ID | 实际写入内容 | 实际文件 | 变更 commit | 未决项/边界 |
|---|---|---|---|---|
| F01 | 注册 V25；正赠金或 type=3 算法档保留，原顺序/金额不变，V4 不变；同步所有版本索引 | `knowledge/core/recommendation.md`、`global.md`、`shop-display.md`、`_aggregate/config-and-rules.md` | `1d059600561946deaa6eae573a1d3fdf4efc497a` | 静态注册不证明运行场景已配置 V25 |
| F02 | 注册 V26；写清活动/候选门禁、独立排序范围、比例第二小、空候选与最小本金回退，不回写改变 V10/V13 | `knowledge/core/recommendation.md`、`meal-card.md`、`global.md`、`shop-display.md`、`_aggregate/config-and-rules.md` | `2668eef907a300f8366fc1170a933d6209b8bc95`、`99014c0eb295eae9820386bd39be029978388618` | 静态代码不证明 V26 已在 DUCC 开启 |
| F03 | 写入 V26 双守门、>=/> 方向、默认值/合法区间、仅第二小在候选集时守门且不二次守门 | `knowledge/core/recommendation.md`、`meal-card.md`、`_aggregate/config-and-rules.md` | `bce70e64db77e06bd6498fbf475f001b7624e763`、`19b438342732daa7e3abb1898af45aa9929c4393`、`99014c0eb295eae9820386bd39be029978388618` | 实际运行配置待证 |
| F04 | 只写本仓 `Integer sdkRechargeSelectVersion` 字段及 JSON/26/非26 的源码注释契约，并显式标外部行为待证 | `knowledge/core/recommendation.md`、`meal-card.md`、`_aggregate/config-and-rules.md` | `f3d1d256e660e3a09edd7a4b61627027ae27623a`、`19b438342732daa7e3abb1898af45aa9929c4393` | 需读取 giftcard.export.sdk 对应版本源码，确认外部 V26 路由是否实现/生效 |
| F05 | SimpleStrategy 仍不走 doDecideCalMode；supportAlgorithm 直控模型查询标记，仅 true 时写查询 ext，默认 false/null 关闭 | `knowledge/core/recommendation.md`、`_aggregate/config-and-rules.md` | `35520a92420c10223019a090c1b3eafb028d790d`、`d2f2bcbddcbeb0d62bb1e17fb3e7b7efd3921dae` | 不等于主策略试金石分流；实际 DUCC 场景配置待证 |
| F06 | 修正两处旧表述为非礼品卡三段式：精确金额→stepId+类型3/2/5双区间并覆盖本赠金→原兜底；type=4 排除 | `knowledge/core/recommendation.md` | `f34534514d17bbaec380d512aa1a7c737ac631a6`、`8f956827538acccebbedaef132c0f5b6a92b611c`、`982605281a4d802e784b094270751915a32bd7e9` | 最终逐项强一致校验保留 |
| F07 | 补七类失败均返回非 null data，并以 data.subMsg 携带同失败原因；finish/code 不变 | `knowledge/core/recommendation.md` | `d21b3682de2dc2e38b94990d8abafb54179a5a7d` | 不解释为校验放宽或收紧 |
| F08 | 写 monthlyActivityFilterSwitch 默认关闭、三策略 mid 活动交集、空集全裁、type=3/4 数据源边界及 Check 未接入 | `knowledge/core/recommendation.md`、`meal-card.md`、`_aggregate/config-and-rules.md` | `62b7a56c5c7c14c5fbb7defde23897d26672c275`、`a69bc1ad0c6f747f55f36dc9dd2872080ebe7a9d`、`d0038f9daa99766b4cc3b9bb0d51e9981f359cf6`、`0292a9adebc5650f0389a6eeb57f74921ea61b17` | 实际生效场景和 DUCC 是否开启待证 |
| F09 | 修正 QueryAndRecommend“完整卡列表”：开关开启时仅双条件月卡按 mid 从出参移除；不推广到其他策略 | `knowledge/core/meal-card.md` | `a69bc1ad0c6f747f55f36dc9dd2872080ebe7a9d`、`0292a9adebc5650f0389a6eeb57f74921ea61b17` | 与 mid 可用性裁剪分两层记录 |
| F10 | 写 CardQueryResultDTO→RPC 防腐层→CardQueryResultVo 的 extMap 透传及 subMsg 同 key 覆盖 | `knowledge/core/shop-display.md`、`my-cards.md` | `02e2f58119ba621e7e8693376e8fd9063fe5d7c7` | 下游扩展 key 的业务含义待下游契约证明 |
| F11 | FinalPriceCalConfig 新增 extMap；仅四个月卡/购物卡 QueryAndRecommend/StrictSelect 调用点确认透传 | `knowledge/core/recommendation.md`、`meal-card.md` | `043a4a1d4cae03c6c8ad48326cd53361a52411088` | 其他策略不推定；外部 SDK 消费语义待证 |
| F12 | 单卡回滚仅校验 param/pin；删除金额/来源/机构/卡类型强校验，null 卡类型默认 giftCard，新增 extMap；注明注释冲突和旧分支下游风险 | `knowledge/core/settlement.md`、`global.md` | `e36f28cbd78e79616fae102a5c4fad978c5a31d7`、`c96ec0a4f6bb0fcfb0bf487763fdedca859ec589` | 校验移除不证明所有场景可安全缺省下游定位字段 |
| F13 | 增加 grayTag=1 优先五路并行、先提交后逐路1000ms汇合及整体失败规则；非1保留 doLegacyRollback 和旧四路 | `knowledge/core/settlement.md`、`global.md`、`_aggregate/call-chains.md` | `e36f28cbd78e79616fae102a5c4fad978c5a31d7`、`857f5232bcc87c7593c16e4d09c8708aeec60c93` | 静态路径不证明 grayTag 灰度已开启 |
| F14 | 写灰度订单回滚固定协议金额1、rfType/rfId 稳定、仅 authPin、内部 uuid 与订单级定位字段 | `knowledge/core/settlement.md`、`global.md`、`_aggregate/config-and-rules.md` | `e36f28cbd78e79616fae102a5c4fad978c5a31d7`、`857f5232bcc87c7593c16e4d09c8708aeec60c93` | 固定1不是实际回滚本金；内部 uuid 未写入红包交易下游请求 |
| F15 | 写交易/发放两个 rollbackForOrder、下游方法、成功条件、异常映射；明确318为固定值而非可执行 DUCC 白名单 | `knowledge/core/settlement.md`、`global.md`、`_aggregate/call-chains.md` | `1d5f92c1635486ea231d4aa97be6241fb84532f7`、`f24b0323b80257c1fa16732f7dc0e22de6c245a3` | 318 的下游业务含义未由本仓证明 |
| F16 | 更新 finalprice/order/两个红包 rollback 依赖版本及 export 自身和各模块引用1.3.21 | `knowledge/core/global.md` | `66feb0671ff937c69906cd82c0882c506d97600e`、`bc693399f5a162a89bf538eeb9fe5e2fabd6e2b4` | 不从版本号推断外部业务行为 |

## 2. 六项 Core 冲突处置

| ID | 结果 |
|---|---|
| C01 | 已替换 recommendation 的表格与关键差异两处“购物卡只按金额一致”表述，补三段式与类型边界 |
| C02 | 已同步 recommendation/global/shop-display/config-and-rules 的 V25/V26 版本表与月卡算法，不只改单文件 |
| C03 | 已修正 settlement/global 的单卡回滚可执行必填项、默认路由和注释不一致 |
| C04 | 已在 settlement/global/call-chains 建灰度/非灰度双路径，保留旧四路 |
| C05 | 已在 meal-card 修默认关闭、三策略 mid 过滤及仅 QueryAndRecommend 的卡片出参剔除 |
| C06 | 已更新 global 当前依赖版本，旧3.1.59只作为历史值保留 |

## 3. 判断卡失效扫描写入

| 卡 | 文件 | 实际处置 |
|---|---|---|
| REC-JDG-001 | `knowledge/judgment-cards/recommendation-recharge-tiers.md` | last_verified=2026-12-08；保留原可能过时警告，补 V25/V26 命中行与版本复核要求；未推翻 V1/V2 等未变断言 |
| REC-JDG-003 | `knowledge/judgment-cards/cart-group-recommend-vs-jmjy.md` | last_verified=2026-12-08；补 SimpleStrategy 与 GroupRecommend 的场景边界；无 DUCC 实际配置证据，不宣称购物车分堆已有算法 |
| MEA-JDG-002 | `knowledge/judgment-cards/monthly-card-multi-unit.md` | last_verified=2026-12-08；补活动过滤/V26 输入侧复核点；MonthlyCardUsageCalculator 未变，不改写已核计次算法 |

未修改 `knowledge/cards/` 下 v2 cards。

## 4. Product 层冲突扫描（只报告，未写入）

扫描了 `knowledge/product-facts/recommendation.md`、`meal-card.md`、`settlement.md`、`shop-display.md`、`my-cards.md` 与 `knowledge/modules/global.md`。

| 编号 | Product 位置 | 扫描结果 | 建议 owning command |
|---|---|---|---|
| P01 | `product-facts/recommendation.md:80-85` | “购物卡按金额一致匹配”只覆盖新三段式第一段，和 F06 当前代码口径不完整一致 | PM 决定是否通过 `/learn` 或 `/distill` 更新为“精确匹配→stepId区间匹配→原兜底”；本次不改 |
| P02 | `product-facts/meal-card.md:84-102` | 统一写“向上最近档”，未区分 V10/V13 与 V26；次数分配也仍是2026-11已扫描出的旧口径 | 先由 PM 界定产品规则适用版本/场景，再走 `/learn` 或 `/distill`；不能由代码直接覆盖 PM 口径 |
| P03 | `product-facts/meal-card.md:90-103` | “筛选月卡可用MID/完整决策流程”未包含 monthlyActivityFilterSwitch 开启时的活动存在过滤；属条件性缺口，不证明默认开启 | PM 决定是否把可选过滤写成产品规则；运行配置另取证 |
| P04 | `modules/global.md:15-22,56-69` 与 `product-facts/shop-display.md:22,62` | 广义“不做业务过滤/数据透传不过滤/返回完整数据”与 QueryAndRecommend 开关开启时移除无活动月卡卡片存在边界张力；其他过滤早已存在，需明确这些原则的适用范围 | 通过 `/ground-check` 汇总后由 PM 裁决；不在 Core 同步中修改 Product 原则 |
| P05 | `product-facts/recommendation.md:50-56` | “E卡档位策略已上线、即将被新策略替代”仍是2026-11已知的旧产品叙述；本次 V25/V26 增量没有直接改变该断言 | 保持既有待 PM 复核，不借本次更新扩大冲突范围 |
| — | `product-facts/settlement.md`、`my-cards.md` | 未发现本轮 F12-F16 或 F10 直接 contradict 的具体 Product 断言；F12 参数校验/F15 成功码属尚未记录的技术契约 | 如 PM 要沉淀对外业务契约，另走确认流程 |

## 5. 元数据与索引

- `knowledge/index.md`：更新 Core、横切聚合、判断卡、知识元数据、代码知识索引的受影响时间/状态；未刷新 Product 等无变化层。
- `knowledge/_meta/freshness.yaml`：仅 recommendation/global/meal-card/my-cards/settlement/shop-display 更新到目标 commit 和 2026-12-08；claim-fund/recharge/transfer-gift 保持 d64d594a/2026-11-03。
- `knowledge/_meta/evolution-log.md`：追加本次 F01-F16、C01-C06、判断卡与 Product 边界记录。
- `knowledge/_index/cards.json`：用旧构建器 `hooks/build-card-index.sh` 重建，298 条目、305 行。

## 6. 校验与回归

| 校验 | 结果 | 说明 |
|---|---|---|
| `hooks/build-card-index.sh` | 通过 | 298 条目，305 行 |
| `hooks/check-knowledge-format.sh` | advisory，36项 | 均为 Product 既有章节/来源风险；本次 Core 未新增格式告警。按提示由 `/ground-check` 汇总，Product 修复走 `/learn`、`/distill` 或 `/intake` |
| `hooks/check-knowledge-boundary.sh` | advisory，4项 | 均为既有 Core 混入 PM/待产研来源：global:97、recommendation:47/91、shop-display 风控段；本次未改这些历史来源。分流到 `/sync-core` 或 `/learn`，冲突未裁决不改层 |
| `hooks/validate-knowledge-graph.sh` | 通过 | 图谱结构一致；另提示 LR-005~015 未映射 graph.md，非硬失败 |
| `hooks/check-knowledge-session.sh` | advisory 完成 | 仍按 freshness 中最老的未变模块/旧代码文档提示保鲜；未为消警空刷 claim-fund/recharge/transfer-gift 或研发文档。Product 过期仍需 PM 复核 |
| `hooks/validate-card-schema.sh` | 通过 | 3张判断卡无 Schema 问题 |
| `tests/test-sync-core-gates.sh` | 15/15通过 | — |
| `tests/test-knowledge-format.sh` | 31/31通过 | — |
| `tests/test-knowledge-boundary.sh` | 34/34通过 | — |
| `tests/test-check-knowledge-session.sh` | 19/19通过 | — |
| `tests/test-card-schema-index.sh` | 26/26通过 | 含真实索引重建与3卡 Schema |
| `tests/test-ground-check-graph.sh` | 31/31通过 | — |
| `tests/test-knowledge-index-consistency.sh` | 9通过/2失败 | 既有台账与当前文件树不一致：未登记 integration-template/source-lookup-record-template/prd-by-type/v2-migration-report，模板/元数据计数随之不符；与本次知识事实写入无关，未改无关流程或 v2 资料 |
| `tests/run-all.sh` | 退出1：40 suites，22通过/18失败 | 关闭 stdin 后完整跑完（避免无参数 hook 用例阻塞）。含已知缺 `skills/card-draft-pipeline/SKILL.md`，其余为当前工作树既有 plugin/hooks、命令-skill 接线、模板/索引、workflow 等失败；未为消错修改无关流程 |

## 7. 保留未决项

1. giftcard.export.sdk 外部 V26 路由实现/生效尚未核实，F04 仅本仓字段和注释契约已落库。
2. monthlyActivityFilterSwitch/supportAlgorithm/V26 与 grayTag 的实际运行配置、灰度开启状态均未由静态代码证明。
3. 下游 extMap key 语义、到手价 SDK 对 extMap 的消费语义、红包交易318业务含义待对应外部契约/源码。
4. 单卡回滚金额/来源/机构校验虽已移除，旧分支下游是否允许缺省仍需逐链路证明。
5. Product 冲突 P01-P05 只报告未修改；格式/边界/session 的既有 advisory 不以刷新 metadata 掩盖。
