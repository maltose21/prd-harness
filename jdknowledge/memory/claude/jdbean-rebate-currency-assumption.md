---
name: jdbean-rebate-currency-assumption
description: 返豆系统当前是纯人民币假设(CURRENCY=CNY默认值/全链路无币种判断);多币种改造需在预返实返两侧加币种屏蔽闸门
metadata: 
  node_type: memory
  type: project
  originSessionId: 5a92d29f-bf86-4f1c-bf9e-db11aac82e0f
  modified: 2026-09-14T07:17:35.074Z
---

# 购物返豆当前是"纯人民币假设",多币种需新增币种屏蔽

**事实**(2026-09-13 核实,源码锚点 `~/jd-repos/admin.shoppingbeans.jd.local`):
- 返豆发豆 MQ `EPopAccountMq.CURRENCY("CNY","交易币种")` 是**默认值、注释明写"CNY 不用赋值"**;返豆计算全是"sku金额 × 送京豆比例 × 京豆人民币比率"——**整套返豆逻辑假定人民币,没有任何币种判断**。
- 抵扣侧(《多币种-京豆+积分商城屏蔽》§3.1)已评审上线币种屏蔽:展示币种(dongcontext)非人民币→整单不可用豆;SKU定价币种(商品主数据currency)非人民币→对应SKU不可用豆。
- 预返接口入参 `PredictRequest/PredictSkuRequest/OrderSkuPredictRequest` **无币种专用字段但都有 extMap 扩展位**(与号段解耦透传 flbusimodel 同款通道),币种可走 extMap 透传不改接口签名。

**Why**:主站全球售项目把交易改成多币种。京豆是人民币计价资产,非人民币商品用不了京豆(已被抵扣屏蔽),若返豆侧不同步屏蔽会"发了也用不掉"+与抵扣口径矛盾。这条藏在 MQ 注释里,代码一眼看不出,是多币种类需求的关键前提。

**How to apply**:
- 遇到"多币种×返豆/预返/实返"类需求,默认前提是"返豆侧当前零币种判断,需从0新增屏蔽闸门",不要假设已有币种逻辑。
- 币种屏蔽是**两个独立维度并列判断**(不是嵌套):①整单级——预返看展示币种(dongcontext)、实返看**结算/支付币种**(PM终版定调用词,别用"锁定币种"这种含糊词),非人民币→整单不返;②SKU级——看定价币种(商品主数据currency),非人民币→该SKU不返。取空按非人民币保守屏蔽(资损不对称:误发不可逆)。
- 实返具体按结算还是支付币种,源码无既成字段(返豆纯人民币假设),属**待确认项交PM/交易侧**,别自行裁决。
- 返豆业务线拆分**易漏两条**:①黔货出山(R002,与Plus分开计算);②购物送豆(PM终版标"待确认--暂不处理")。完整返豆线=大盘/PLUS/多倍返(京豆)+黔货出山/青绿/酒类(积分)。含积分是否一刀切屏蔽由PM定(本案PM确认一刀切)。
- 产物见 `docs/prd/PRD-2026-009-multicurrency-rebate-shield/`(PM已手改终版:砍到148行、剥Claim Ledger/验收/风险节)。相关:[[jdbean-realprd-flow-sync]] 预返实返机制、[[prd-must-be-solution-not-flow]] 方案四问、[[prd-draft-deliver-two-phase]] 交付要瘦身。
