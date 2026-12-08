# 技术方案草案 — 积分商城兑换·展示币种屏蔽

> PRD-2026-024 | 需求点 R-核心（要改底层）| 供产研评审的方案草案，非可开工终稿，不替代评审。
> 事实分级：`[from:代码 Xxx.java:NN]`=实锤；`[推测]`=推测；`⚠️[需确认:研发]`=盲区。
> 新鲜度：code-context 已 TTL 到期，本方案现状/改造结论全部用 `~/jd-repos/*@origin/release` 实时 codegraph/源码取证，未采信过期摘要。
> reasoning 见同目录 `.reasoning.md`；对抗见 `.adversary.md`。

## 需求一句话
用户当前展示币种非人民币（如港澳选 HKD/MOP）时，积分商城整单屏蔽兑换，给不可兑换提示。展示币种由端在提交兑换时透传。两条兑换链路（jd-sep 老 + fin-point-mall 新）都做。

---

## 第1段 · 现状层（这类"读属性→屏蔽"现在怎么实现）

积分商城两链路都已有成熟的"读某商品/请求属性 → 按开关条件屏蔽兑换"机制，**海外购屏蔽是同构活样板**：

- **fin-point-mall（新架构）**：兑换提交是注解驱动责任链——`@CheckStep(StepType.X)` 标注 handler，工厂按注解装配 `[from:代码 ExchangeOrderCheckChainFactory.java:88-93]`，`stepOrder` 硬编码链序 `[from:代码 ExchangeOrderCheckChainFactory.java:32-82]`。海外购屏蔽 handler `FreightCheckHandler`：从上下文取参 `[from:代码 FreightCheckHandler.java:51]`、读 DUCC 开关 `[from:代码 FreightCheckHandler.java:79]`、命中 `context.setError(枚举)` 屏蔽 `[from:代码 FreightCheckHandler.java:81]`。各 handler 通过 `SubmitCheckContext` 拿提交参数 `[from:代码 SubmitCheckContext.java:26 + AbstractExchangeOrderCheckHandler.java:38]`。
- **jd-sep（老架构）**：`doExchangeStandard` 硬编码顺序方法流 `[from:代码 ExchangeWareStandardServiceImpl.java:236-395]`，海外购屏蔽 `checkOverseaPurchaseAndGetFaxFromCache`：取参 `[from:代码 :600]`、读开关 `sepConfig.isSupportOverseaPurchaseExchange()` `[from:代码 :615]`、`throw ApiErrCodeException` 屏蔽 `[from:代码 :618]`。
- **错误码模板**：fin-pm `ResultCodeEnum ERROR_CODE_SUBMIT_NOT_SUPPORT_OVERSEA_PURCHASE("P-4023")` `[from:代码 ResultCodeEnum.java:179]`；jd-sep `SepApiResponseEnum`（两份：`jd-sep-api/.../SepApiResponseEnum.java:210` + `jd-sep-paas-ext/.../SepApiResponseEnum.java:144`）。
- **DUCC 开关模板**：fin-pm `WareBaseInfoConfig.getIsSupportOverseaPurchaseExchange` `[from:代码 WareBaseInfoConfig.java:9,18]`；jd-sep `SepConfig @LafValue("is.support.oversea.purchase.exchange")` `[from:代码 SepConfig.java:795-796]`。

> **现状层结论**：屏蔽的"机制骨架"完整可仿（海外购）。但屏蔽的"输入信号=展示币种"在现状代码里**不存在**——这是本需求要新增的部分（第2段）。

---

## 第2段 · gap 层（差哪一点）

**只差一个点：展示币种这个信号，从端到屏蔽判断点，全链路不存在。**

- 兑换对外入参 `ExchangeApiParam` 无展示币种字段 `[from:代码 ExchangeApiParam.java 字段清单]`；兑换链路 grep `dongcontext` 零命中。
- 屏蔽"机制"不缺（海外购样板），缺的是喂给它的"展示币种值"。
- 深查铁律确认：不是"现成能力被漏看"——展示币种是多币种项目才引入的全新概念，两仓无 currency/HKD/多币种任何痕迹（前轮 GE-1-05 已查全），非命名不直觉的现成解法藏着。

---

## 第3段 · 改造层（改这点动什么）

> **⚠️ 兑换有三条拓扑，不是两条（对抗修正）**：兑换请求统一进 jd-sep `ExchangeWareHandler.doProcess`，按开关分流——①命中白名单 → `rewardNewFinPointMall` **转发 fin-point-mall** 并 return，走不到 jd-sep 本地校验 `[from:代码 ExchangeWareHandler.java:138]`；②未命中 → jd-sep 本地 `doExchangeStandard` 老链路 `[from:代码 :188]`；③直连 fin-pm 的兑换。所以屏蔽要覆盖全部人群，必须堵**三个点**：老链路本地校验 + fin-pm 责任链 + **转发时的展示币种透传**（否则白名单内人群屏蔽落空）。

四块改动：

### 改动A · 新增"展示币种"入参并透传到屏蔽判断点（含转发路）
| 链路 | 怎么改 | 改动面 | 证据 |
|----|--------|--------|------|
| jd-sep 老链路（本地） | 端把展示币种放入 `ExchangeWareParam.extMap`，经 `BeanUtils.copyProperties` 自动透传到 paas-ext 层，校验方法 `param.getExchangeWareParam().getExtMap()` 读取 | 小（extMap 现成） | `[from:代码 ExchangeWareParam.java:148（两层均有extMap）+ ExchangeWareHandler.java:146 BeanUtils]` |
| **jd-sep→fin-pm 转发路** | **转发前把展示币种带上**：转发用的 `convertExchangeParam` 当前不 copy extMap `[from:代码 ExchangeWareHandler.java:460-505 全方法0处setExtMap]`——需在 `convertExchangeParam` 补透传展示币种到 fin-pm 入参（或在 doProcess:138 转发前先拦一道币种校验） | 中（补透传，是漏洞修复） | `[from:代码 ExchangeWareHandler.java:138 转发/return + :460-505 转换不搬extMap]` |
| fin-point-mall（含直连+接收转发） | 对外 `ExchangeApiParam` 用现有 `extMap` 承载；domain 层 `SubmitExchangeParam` **加正式字段** `currency`（无 extMap 兜底）；转换类 `buildSubmitExchangeParam` 加一行从 extMap 取值 set | 中（domain 加字段+转换加赋值） | `[from:代码 ExchangeApiParam.java:140 extMap + SubmitExchangeParam.java:8-207 无Map + ExchangeOrderCommandApiImpl.java:157-193 逐字段组装不搬extMap]` |

> ⚠️ 转发路是本方案**最易漏的要害**：白名单内（灰度中）的兑换走转发，若只改老链路本地校验+fin-pm责任链、不管转发透传，则 fin-pm 收到展示币种=null → fail-open 放行 → 白名单人群屏蔽全部落空。必须三点齐堵。

### 改动B · 新增"展示币种屏蔽"校验节点（check 链内，Saga 扣减前）
| 仓 | 怎么改 | 插位 | 证据 |
|----|--------|------|------|
| fin-point-mall | 改3处：①`StepType` 加枚举 `CURRENCY_CHECK` ②`stepOrder` List 插位 ③新增 `@CheckStep(CURRENCY_CHECK)` handler（仿 FreightCheckHandler） | 插在 check 链内任意位置即可（**整条 check 链都在 Saga 扣减之前**，见下注）；建议就近 `FREIGHT_CHECK` 与同类屏蔽聚类 | `[from:代码 StepType.java 枚举 + ExchangeOrderCheckChainFactory.java:99-111 按stepOrder顺序装配]` |
| jd-sep 老链路 | 在 `doExchangeStandard` 插一行 `checkCurrency(param)`（仿 checkOverseaPurchase 写法） | 插在 `checkStock`(333) 之前；就近 `checkOverseaPurchase`(305) 之后 | `[from:代码 ExchangeWareStandardServiceImpl.java:305/333]` |

> **屏蔽必在扣减前——论证修正（对抗）**：check 链里的 STOCK_CHECK/POINT_CHECK 是**预校验**（`StockCheckHandler.activityWareStockPreCheck` 注释"兑换单id还未生成"、`PointCheckHandler.getUserPointBalance` 只查余额不扣）`[from:代码 StockCheckHandler.java:72-74 + PointCheckHandler.java:48-50]`；**真扣减在整条 check 链跑完后的 Saga 状态机** `[from:代码 ExchangeOrderDomainService.java:94-96]`。所以币种屏蔽 handler 插在 check 链**任意位置**都在扣减前，无需纠结精确插位——就近海外购屏蔽是为聚类可读，非扣减前提。

判断逻辑（三点一致）：读展示币种 → 非CNY且开关开启 → 屏蔽（fin-pm setError / jd-sep throw / 转发前拦截）；CNY或空 → 放行。

### 改动C · 新增错误码 + DUCC 开关
- 错误码：fin-pm `ResultCodeEnum` 加一条币种屏蔽码（仿 P-4023）；jd-sep `SepApiResponseEnum` **两份都加**。
- 开关：fin-pm 挂 `WareBaseInfoConfig`；jd-sep 加 `@LafValue` 字段。仿海外购开关，便于灰度/回退。

---

## 第4段 · 影响面层（改了碰倒什么）

改造是**新增旁路校验节点 + 新增入参字段 + 补转发透传**，不改动任何现有扣减/回滚/状态逻辑：

- **新增 handler/check 步无侵入**：责任链按 stepOrder List 顺序 setNext 装配（非 enum ordinal），插入新 StepType 不改既有 handler 相对顺序 `[from:代码 ExchangeOrderCheckChainFactory.java:99-111]`。
- **新增入参字段**：jd-sep 走 extMap（对现有字段零影响）；fin-pm SubmitExchangeParam 加字段是加法，转换类加一行赋值，不改现有字段组装 `[from:代码 ExchangeOrderCommandApiImpl.java:157-193 逐字段独立 set]`。SubmitExchangeParam 是 domain 对象非 RPC 边界，加字段不动 JSF 契约。
- **★转发路要害（对抗补）**：`convertExchangeParam` 补展示币种透传是**修漏洞**，本身不碰现有转发字段（加法）；但需注意 `SubmitExchangeParamUtil.removeDeviceDTO:79` 手工重建 SubmitExchangeParam 落库时会丢新字段 `[from:代码 SubmitExchangeParamUtil.java:79 + CreateExchangeOrderActionImpl.java:311]`——**对"提交前屏蔽"无害**（屏蔽在 check 链完成、Saga 落库前就拦了，落库丢 currency 不影响屏蔽），但若后续要在 Saga 阶段用 currency 需另补。本期屏蔽不依赖，标记备查。
- **持久化形状**：SubmitExchangeContext 持久化加字段改 JSON 形状 `[from:代码 SubmitExchangeContext.java:34]`，JSON 容忍新字段、低风险。
- **要害点核对**：屏蔽在 check 链（Saga 扣减前）拦截，命中即中断、不进入 Saga 扣减 → 不产生库存预占/积分扣减 → 无回滚/补偿涉及。伊藤库存链在屏蔽之后，非CNY直接拦、走不到，不影响伊藤。

**影响面结论**：纯增量改造（新增节点+字段+补透传），无对现有交易内核的侵入性修改。唯一要害是**转发路必须补透传**（否则白名单人群屏蔽落空），已列改动A。

---

## 第5段 · 验证层

### 5A · 自身失效扫描（方案自己会不会崩）
| 失效模式 | 覆盖情况 |
|---------|---------|
| 幂等(E6) | 不适用——屏蔽是只读判断，无写操作、无重复扣减风险 |
| 超卖/库存(STK) | 不适用——屏蔽在库存预占前，命中不占库存 |
| 逆向越界(CN5) | 不适用——无退/回滚语义 |
| 扣减顺序(CN1) | 不适用——命中即拦，不进扣减 |
| **入参缺失降级** | **需补→已定**：展示币种缺失/空→fail-open放行（视为CNY）。理由见 reasoning 决策4：整单误挡面 > 漏挡代价 |
| **两链路口径一致** | **需补→已定**：老新链路屏蔽判断逻辑、错误文案须一致口径，各自实现（防白名单内外行为不一） |

### 5B · 放大扫描（审存量坑）
- **触发判定**：本需求是"新增一道屏蔽校验"，**不批量化/不定时化/不放开限制/不提频/不扩量**——它是**收紧**（多挡一类请求），不是放大。第4段影响面为"新增旁路节点"，未抬高任何现有下游链路的量级/频率/并发/复用面。
- **结论**：无放大存量坑触发。屏蔽拦截减少进入扣减链路的请求量，方向是降载不是增载。

---

## 第6段 · 对抗结论

对抗 subagent 两阶段（查产出物+查reasoning），详见 `.adversary.md`。查出 2 处必修，**已回补进本方案 v2**：
1. **决策2 假实锤**（证据层）：原写"扣减位置 STOCK_CHECK(75)/POINT_CHECK(80)"——(75)(80) 是枚举声明行非扣减点，且这两步是预校验、真扣减在 Saga。已改写第3段改动B 注：整条 check 链都在 Saga 扣减前，插任意位置即可，撤销"必须插FREIGHT与STOCK之间"的伪精度。
2. **转发拓扑漏判**（方案层影响面，致命）：原"两条并行链路"模型漏了 jd-sep→fin-pm 转发链——白名单内兑换走转发、`convertExchangeParam` 不 copy extMap → fin-pm 收到币种null → 屏蔽落空。已补第3段"三条拓扑+转发路透传"改动A。
- 其余：实锤主体成立（屏蔽机制/责任链插入安全/RPC契约/extMap路径全查实）；小洞（removeDeviceDTO 落库丢字段、持久化JSON形状）已在第4段标记备查，对本期屏蔽无害。
- 根因在方案层/证据层（非判定层判错）→ 步内修完成，未回弹 extract。对抗裁决：修掉2点后可进 /draft。

---

## 第7段 · 需确认行动表（给产研评审）

### 已自决（不进待确认，列出供否决）
| 项 | 自决结论 | 依据 |
|----|---------|------|
| 入参走 extMap 还是正式字段 | jd-sep extMap / fin-pm SubmitExchangeParam 正式字段 | 代码事实：jd-sep 有 extMap+BeanUtils 透传，fin-pm domain 无 extMap（reasoning 决策1） |
| 屏蔽挂哪 | 扣减前，就近海外购屏蔽 | 代码事实：链序扣减位置（reasoning 决策2） |
| 错误码/开关 | 仿海外购模板 | 现成模板可仿（reasoning 决策3） |
| 缺失降级 | fail-open 放行 | 整单误挡面>漏挡（reasoning 决策4，研发可回退fail-closed） |
| 伊藤 | 不特殊，统一屏蔽 | 屏蔽在库存预占前，不碰伊藤库存链 |

### 需人定（真取决于研发工程取舍/外部约束）
| # | 待确认 | 什么逼出的 | 路由 |
|---|--------|-----------|------|
| 1 | 展示币种由端透传——端（jdreact-client等）提交兑换时**能否拿到当前展示币种**、以什么字段名放入 extMap？ | 盲区（端侧能力，本域代码查不到）；信号源头可行性 | [研发]·端 |
| 2 | 缺失降级 fail-open：研发是否认可"漏挡无资损"？若多币种上线后漏挡会导致资损，则回退 fail-closed | 资损取向确认 | [研发] |
| 3 | 与多币种项目的**上线时序对齐**——屏蔽先埋点+开关默认关，等多币种上线再开？ | 上线时序（外部项目约束） | [研发]·排期 |

> [产品] 唯一名额已在 extract 用掉（范围边界，PM 已答"只做展示币种整单屏蔽"）。§七无 [产品] 待问项——上述均 [研发] 工程/外部约束，走评审收集，不当场问 PM。

---

## 第8段 · 方案结论

- **可行性**：高。屏蔽机制有海外购同构活样板，改造路径清晰、影响面小（纯增量、不碰交易内核）。
- **核心改动（三点齐堵，缺一屏蔽落空）**：①端透传展示币种（jd-sep 走 extMap / fin-pm 加正式字段 / **转发路 convertExchangeParam 补透传**）②check 链新增屏蔽校验节点（仿海外购，Saga 扣减前）③新增错误码+DUCC开关。
- **⚠️ 最易漏的要害**：jd-sep→fin-pm 转发路（白名单内人群）必须补展示币种透传，否则灰度期屏蔽对这批人全落空。
- **改动量级**：jd-sep 本地小（extMap 现成）；转发路中（补透传）；fin-pm 中（domain 加字段+转换赋值+3处链改）。
- **关键依赖**：端能否透传展示币种（§七-1，唯一硬前置）。
- **风险**：低-中。最大不确定=端侧信号可行性（盲区，需研发确认）+ 转发路透传要落实（已识别，不落实则灰度期漏屏蔽）。
- **上线**：与多币种项目对齐，开关默认关、埋点先行、多币种上线再开灰度。
- **建议**：方案成立（经对抗2处必修已回补），可进 /draft。§七三项 [研发] 项带入评审闭环，不阻塞。
