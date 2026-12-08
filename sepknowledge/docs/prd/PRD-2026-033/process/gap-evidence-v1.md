# PRD-2026-033 gap 判定证据链 v1

> 本文件承载 **raw 技术证据**（接口名/能力名/文件位置/错误码），供 extract-reviewer 阶段 2 查证。
> extract/v1.md 与 draft/deliver 正文均为业务语言，不含本文件的技术标识。
> 检索范围：本地知识库 `sepknowledge`（domains/finance + applications + docs/prd）。**未执行 `~/jd-repos` codegraph 实时取证**——见文末「取证限制」。

## 一、判定结论总表

| 需求点 | gap 档位 | 结论 | 证据编号 |
|---|---|---|---|
| N1 洗衣地址准入校验挂载点 | **复用** | 现有提单前置校验链已有「区域」环节，且位置在活动/库存/积分之前 | E1 |
| N2 常用地址二值判定 | **复用** | 家政已有「是否常用地址」判定 + 结算页拦截弹窗分支，端到端链路齐全 | E2、E3、E4 |
| N3 服务范围判定 | **配置/待研发定档** | 现有区域校验能力存在，但「能否按业务区分覆盖范围」无证据 → 不预判改底层 | E2、E5 |
| N4 无常用地址分流（黑白名单） | **待研发定档** | 「会籍 sku 逻辑」「洗衣家政共用名单」全库检索未命中实现说明 | E6 |
| N5 异常放行口径 + 降级开关 | **复用** | 现状同类校验均自带独立降级开关；两类相反先例均有代码来源 | E7、E8 |
| N7 生效范围配置清单 | **配置** | 现状同类已用「仅配置清单内商品触发校验」与「业务组白名单」控制范围 | E7、E8、E9 |
| 拦截原因对外区分 | **要改（新增码）** | 现有家政验资码存在"端侧不可用"标注与重复码历史问题，不可直接复用 | E10、E11 |

> 结论：**无需走 /design**。唯一可能涉底层的 C2/C3（业务维度区分）取决于研发现状答复，已作为 [研发] D1 带入，未预判为"要改底层"。

## 二、证据条目

### E1 提单前置校验链（16 步固定顺序，含区域校验）
- 位置：`applications/exchange/knowledge/business-rules.md:29`
- 原文：`前置校验链 | 提交前按固定顺序做 16 步校验：参数→限流→重复提交→商铺→区域→活动→活动商品→幂等→用户→商品→运费→库存→兑换限制→积分→混合支付→权益预校验 | [arch:fin-point-mall] | R004`
- 用途：确认"区域"校验为第 5 步，早于活动、库存、积分、权益 → 地址类准入挂此环节天然满足"不通过不扣减"。
- 关联：`domains/finance/knowledge/business-rules.md` R004（责任链校验 `ExchangeOrderCheckChainFactory`）

### E2 家政区域校验能力（现有 functionId）
- 位置：`domains/finance/knowledge/architecture/frontend-context/jdreact-client/settlement.md:130`
- 原文：`| 家政区域校验 | 区域校验 | SEP_VALIDATE_AREA_HOUSEKEEPING | BFF → web-soa |`
- 另见：`.../address-list.md` 文末关联能力段 —— `关联能力（不在本页直接调，来自地址新增/编辑页）：级联省市区 SEP_AREA_QUERY_LIST（getAreaQueryList）、家政地址校验 SEP_VALIDATE_AREA_HOUSEKEEPING`
- 用途：证明"地址校验"在结算页与地址新增/编辑页两处均已接入；洗衣复用同一形态即可，不需新页面。
- **证据缺口**：该能力是否接受业务维度入参（区分家政/洗衣的服务范围）—— 两份文件均未记载 → [研发] D1。

### E3 结算页提交校验链与拦截分流（现状行为）
- 位置：`.../jdreact-client/settlement.md:99-114`
- 原文摘录：
  - `1. 无地址 → toast"请选择地址"`
  - `3. 京东自营实物(exchangeWareType=3) 或 中国移动权益 → 先调 SEP_EXCHANGE_VALIDATE_ADDRESS 校验地址（无货/不可配送弹"请更换地址"）`
  - `| 家政/库存/车权益(8202/8203/8023/7015)| 弹拦截说明弹窗（DomesticDia）|`
  - `| 其他失败 | 结果弹窗；已扣积分(hasConsumeScore)提示"已扣减的{积分}预计在 30 分钟内退回" |`
- 用途：证明"提交时校验 + 拦截说明弹窗"是现状既有形态（N2 自决为二值校验+拦截的依据之一）；洗衣复用该弹窗分支即无新造 UI。

### E4 地址列表页现状（无 TOP5 候选集概念）
- 位置：`.../jdreact-client/address-list.md`
- 原文摘录：`点击前判上限：地址数 ≥ 20 时 Toast"抱歉，当前地址已达上限~"`；`列表排序：选中项/默认地址置顶，其余顺次排列`；`改单换址…"订单仅支持修改一次"`
- 用途：证明现有地址列表**不做候选集裁剪、无 TOP5 概念**，若按 BRD 字面做候选式需新增列表能力 → 支撑 N2 的方案收敛。

### E5 product-scope 边界（服务供给侧不在本域）
- 位置：`domains/finance/knowledge/product-scope.md`「不做什么」
- 原文：`不做商品采购（商品由供应商/VOP/权益中心提供）`
- 用途：洗衣服务覆盖范围属供给侧数据，由洗衣提供，本方不维护 → N3 外部依赖定性依据。

### E6 「会籍 sku 逻辑 / 共用黑白名单」检索未命中（负向证据，重要）
- 检索命令与范围：
  - `grep -rn -i -E "HOUSEKEEPING|家政" --include=*.md --include=*.json domains/ docs/ common/`
  - `grep -rn -i -E "会籍\s*sku|会籍SKU|白名单" --include=*.md domains/finance/knowledge/architecture/ domains/finance/knowledge/*.md`
- 命中但**语义不同**的"白名单"（已排除，不可混用）：
  - `architecture/cross-calls.md:30` —— 兑换链路灰度白名单（`ExchangeWareHandler.checkSwitchRule` / `checkSwitchRuleOld`，按 businessType / activityWareId 分流新老链路）
  - `architecture/capability-map.md:77` —— 新架构权益层风控的业务组白名单
  - `architecture/frontend-context/man-fe/whitelist.md` —— 一品多商白名单（`/venderSupplierWhite/*`）
- 结论：**本地知识库无「会籍 sku 黑白名单」实现说明**。不得据灰度白名单/业务组白名单推断其机制 → [研发] D2，档位待研发答复后定。

### E7 五类权益兑换前置风控（现状同类模式，fail-open 一侧）
- 位置：`applications/exchange/knowledge/business-rules.md:37`
- 原文：`五类权益兑换前置风控（2026-10 上线） | PLUS券包/京东寄件/京东健康问诊/京东读书/爱康体检五类权益的兑换前置校验接入营销风控：命中即拦截（统一文案不暴露"被风控"）；**风控超时/异常一律放行不拦截**；各类有独立降级开关（默认不降级=风控生效）与业务组白名单（默认仅生活服务包业务组）；生活服务包非优惠券场景走专用风控通道 | [arch:fin-point-mall] | [from:代码 2026-11-03 sync]`
- 用途：①证明"兑换前置准入校验"在生活服务包业务组已有成熟现状模式（命中拦截 / 不暴露原因 / 独立降级开关 / 业务组白名单控范围）；②提供 N5 的 fail-open 对照先例。

### E8 读书资格校验（现状同类模式，fail-closed 一侧）
- 位置：`applications/exchange/knowledge/business-rules.md`（同表「读书资格校验（fail-closed）」行）
- 原文：`京东读书权益兑换前校验 PLUS 生活服务包读书资格：接口异常/超时一律判不通过（防资损），资格项列表为空视为通过；仅配置清单内的商品触发校验`
- 用途：①N5 自决 fail-closed 的直接先例（同为生活服务包权益、同为资格类校验、明确"防资损"）；②N7 "仅配置清单内商品触发校验"的直接先例。

### E9 业务组维度配置现状（范围控制机制存在）
- 位置：`applications/exchange/knowledge/business-rules.md`（月/年限购行）
- 原文：`仅 PLUS 会员积分业务组的店铺可配置月/年限购`
- 用途：证明"按业务组/店铺维度限定能力生效范围"是现成机制 → 支撑 N1 constraint②（按业务维度生效、不全局开启）可落地。

### E10 家政验资相关错误码（历史坑，新增码须避开）
- 位置：`domains/finance/knowledge/error-codes.md`
- 原文：
  - `:141` → `| P-3057 | 兑换地址不符合要求，非常用地址 | 系统识别到您当前的兑换地址非账户常用收货地址，请您切换为常用收货地址后再尝试兑换～ |`
  - `:307` → `| P-8202 | 家政验资失败，兑换地址非常用地址（client端 不要使用） | （用户提示同上） |`
  - `:309` → `| P-8203 | 家政验资失败，近期未消费实物商品（client端 不要使用） | 您近期未在京东消费过，请您养成良好购物习惯后过几日再来兑换～ |`
  - `:551-553` → `| 8201 | 家政验资服务调用异常 |`、`| 8202 | 家政验资失败，兑换地址非常用地址 |`、`| 8203 | 家政验资失败，近期未消费实物商品 |`
  - `:527` 节标题 → `### 8xxx 外部地址 / 四级地址 / 家政验资 / 库存日志`
- 补充现状（可复用的区域/地址类码）：`| 8023 | 抱歉，当前收货地址不支持销售或无货 |`、`| 8024 | 抱歉，当前地址不可兑换或达到兑换上限 |`、`| 8006 | 地址条数过多，请修改或删除 |`

### E11 错误码重复定义与端侧不可用的历史风险
- 位置：`docs/prd/PRD-2026-001/draft/v2.md:226`
- 原文摘录：`error-codes.md 已知坑——验资相关存在双码并存：「地址非常用」既有面向 client 的码、也有标注"client 端不要使用"的家政验资码；「近期未消费」同理；且系统中存在多个码值重复绑定不同语义、反查时只命中先定义者`
- 用途：新增洗衣拦截码时须避开重复码段并同步对外映射；不可直接复用家政验资码（否则客服与监控无法区分业务来源）→ [研发] D4。

### E12 错误码文案配置化下放（E9 因子现状做法）
- 位置：`domains/finance/knowledge/thinking-factors.md:65`
- 原文摘录：`家政紧急（风控码ducc map：key=errorCode/value=errorMsg覆盖文案）`
- 用途：N3/N4/N5 文案"配置化下放、改文案不发版"的现状依据。

### E13 不可取消性与"校验必须前置"的硬约束
- 位置：`domains/finance/knowledge/business-rules.md` R011/R012；`applications/exchange/knowledge/business-rules.md`「关键不变式：权益发放成功后，兑换强制成功、不回滚」
- 原文摘录：`R012 | 京东寄件(EXPRESS)、京东健康(ASK_DOCTOR)、京东读书(READ_BOOK)、体检(HEALTH_CHECK)、科技券、PLUS异业/券包 仅在兑换成功后可取消 | canCancelExchange=CANNOT_CANCEL_ONLY_SUCCESS`
- 用途：权益类兑换一旦发放即不可回滚 → 地址准入必须在提单前置链完成，不能留到履约后补救（N1 constraint③ 的硬依据，非主观选择）。

### E14 伊藤独立链路（自查依据）
- 位置：`domains/finance/knowledge/business-rules.md` R010（`伊藤商品(GIFT)` 可取消）；`CLAUDE.md` 伊藤必查条
- 原文摘录（CLAUDE.md）：`伊藤(GIFT类)有独立库存预占/归还/同步链路（外部库存系统对接）+ 父子店库存为0特殊处理`
- 用途：伊藤为独立商品类型与独立库存链路；本需求不动库存、且按业务与商品清单限定生效 → 不影响伊藤。

## 三、取证限制（诚实标注）

| 限制 | 说明 | 影响 |
|---|---|---|
| 未执行 codegraph 实时取证 | 本次仅检索本地知识库 `sepknowledge`，未在 `~/jd-repos/<repo>` 对 `origin/release` 做实时 diff/codegraph 查询 | 上述"现状"结论的时效以知识库最后同步为准（`_meta/kb-status.md` 记兑换模块 2026-11-03 sync-core 增量）。E2 的业务维度入参、E6 的名单机制两项**必须**由研发或后续 `/sync-core`、`/ground-check` 复核，不得当已确认事实 |
| 洗衣商品类型归属未坐实 | 知识库中「洗衣」仅在售后状态列举处出现（`judgment-cards/finance-jdg-004.md:23`），无链路级说明 | 已作为 [研发] D5 带入；本需求落点不依赖该结论（无论属哪类权益，均走同一提单前置校验链） |
| 交互图未取得 | BRD/主 PRD 内联图为文档内资源，附件接口返回 0 条 | 未据图推测交互细节；本需求复用现有拦截弹窗形态，不出新交互稿 |
