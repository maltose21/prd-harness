# 对抗报告 — 展示币种屏蔽方案（PRD-2026-024）

> 对抗 subagent（干净上下文+codegraph）两阶段：查产出物实锤 + 查 reasoning。2026-09-13。
> 结论：不推倒重来，但有 2 处必修（回补后进 /draft）。已按本报告修方案正文 v2。

## 阶段1 · 产出物实锤核验

### 站得住的实锤
- FreightCheckHandler :51取参/:79读开关/:81 setError —— 准确。
- extMap 路径全对：ExchangeApiParam.java:140 有 extMap；jd-sep 两层 ExchangeWareParam.java:148 均有；ExchangeWareHandler.java:146 BeanUtils.copyProperties API→ext 层透传。
- SubmitExchangeParam 全正式字段无 extMap（8-207 确认）；buildSubmitExchangeParam:157-193 逐字段 set、不搬 extMap → 决策1成立。
- 错误码 P-4023 / jd-sep 4023 两份 / 开关位置 —— 全对。
- 责任链插入无侵入：工厂按 stepOrder List 顺序 setNext 装配（:99-111），非 enum ordinal → 插入不改他人顺序，成立。
- RPC 契约不破：SubmitExchangeParam 是 domain 对象非 RPC 边界；加 domain 字段不动 JSF 契约。

### 必修洞
- **【中等·冒充实锤】决策2 扣减位置假实锤**：方案写"扣减位置 fin-pm STOCK_CHECK(75)/POINT_CHECK(80)"——(75)(80) 是 StepType.java 的**枚举声明行**，不是扣减执行点。且 StockCheckHandler 做 `activityWareStockPreCheck`（:72/74，注释"兑换单id还未生成"=预校验不扣减）、PointCheckHandler 做 `getUserPointBalance` 比较（:48-50，只查余额不扣）。**真扣减在整条 check 链跑完后的 Saga 状态机**（ExchangeOrderDomainService.java:94-96）。故"必须插 FREIGHT 与 STOCK 之间才在扣减前"是伪精度——插 check 链任意位置都在扣减前。结论侥幸对，论证/证据错，置信"高"虚高。

- **【致命·影响面漏要害】转发拓扑漏判**：方案建"两条并行链路"模型，漏了 **jd-sep→fin-pm 串行转发**这条既有链。`ExchangeWareHandler.doProcess:138` 命中开关即 `rewardNewFinPointMall` 转发 fin-pm 并 return，**走不到 doExchangeStandard**（jd-sep checkCurrency 插在 305，只在非转发分支 :188 执行）；转发用的 `convertExchangeParam:460-505` **不 copy extMap**（0 处 setExtMap）→ fin-pm 收到 currency=null → fail-open 放行。**转发（白名单内）人群两道屏蔽全部落空**。修复：doProcess:138 转发前拦，或 convertExchangeParam 补 extMap 透传。

### 小洞
- SubmitExchangeParamUtil.removeDeviceDTO:79 手工逐字段重建 SubmitExchangeParam 落库（CreateExchangeOrderActionImpl:311），新增 currency 会被丢——对"提交前屏蔽"无害（Saga 阶段不需 currency），但方案零提及。
- SubmitExchangeContext 持久化（:34），加字段改持久 JSON 形状；JSON 容忍新字段、低风险，方案"纯增量"对此零讨论。

## 阶段2 · reasoning 决策反驳
- 决策1：证据全查实，SubmitExchangeParam 无其他扩展位、加字段属必要 → 站得住。
- 决策2：假实锤（见上），枚举声明行冒充扣减位置、预校验冒充扣减，置信应降级；结论对但理由须重写为"整条 check 链均在 Saga 扣减前，插链任意处即可"。
- 决策4：产品判断不算错；但"整单误挡面>SKU级"部分失真——SubmitExchangeParam 单 wareBusinessId/quantity，**一单即一SKU，整单==单品**，误挡面无量级差。且 fail-open 叠加转发路 extMap 丢失 → 多币种上线后系统性放过转发人群该屏蔽的请求（与致命洞叠加）。
- 盲区诚实性：端能否透传币种标盲区——backend 两仓确查不到端能力（端在独立 jdreact 仓），标注诚实。
- 放大扫描：收紧不放大方向对；漏转发链是真缺口（已计致命洞）。

## 最终裁决
不推倒重来，主体成立（屏蔽机制/五段实锤/责任链插入安全/RPC 契约判断都对）。**2 处必修后进 /draft**：
1. 决策2 假实锤（证据层）：撤"高"置信，改写论证为"整条 check 链在 Saga 扣减前"。
2. 转发拓扑漏判（方案层影响面）：补 jd-sep→fin-pm 转发路的屏蔽/透传，否则"两链路全覆盖"不成立。

根因均在方案层/证据层（非判定层"要改底层"判错）→ 步内修，不回弹 extract。

## [读取清单]
见对抗 subagent 报告：fin-pm FreightCheckHandler/ExchangeOrderCheckChainFactory/StepType/SubmitExchangeParam/ExchangeApiParam/ExchangeOrderCommandApiImpl/StockCheckHandler/PointCheckHandler/ExchangeOrderDomainService/SubmitExchangeParamUtil 等；jd-sep ExchangeWareStandardServiceImpl(305/333/382/388)/ExchangeWareHandler(138转发/460-505 convertExchangeParam 无 setExtMap/188)/ExchangeWareParam×2/SepApiResponseEnum/SepConfig。命令 git branch -r --contains HEAD / codegraph query / grep。
