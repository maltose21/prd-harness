---
schema_version: 1
id: MALL-RULE-022
type: business-rule
title: fin-point-mall · business-rules ·…（4）
domain: mall
tags:
- business-rules
- 代码同步2026-11-fin-point-mall
- mall
- fin-point-mall:business-rules#代码同步2026-11-fin-point-mall
summary: '[代码同步2026-11-fin-point-mall] - [fin-point-mall-R019] RiskControlService.checkRiskForSubmitExchange ：券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动…'
confidence: tentative
source_refs:
- applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall
owner: 待确认
effective_from: 待确认
last_verified: '2026-12-08'
review_cycle_days: 60
version: 1
related: []
fields:
  legacy_id: fin-point-mall:business-rules#代码同步2026-11-fin-point-mall
  legacy_type: section
  legacy_path: applications/fin-point-mall/system_facts/business-rules.md
  legacy_line: 33
  legacy_end_line: 49
  last_verified_basis: legacy_index_generated_at
  source: code
  repo: fin-point-mall
  rule_type: section
  trigger: 代码同步2026-11-fin-point-mall
  conclusion: '[代码同步2026-11-fin-point-mall] - [fin-point-mall-R019] RiskControlService.checkRiskForSubmitExchange ：券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动…'
  exception: 原文未列条件待确认
  failure: 条件不满足或证据不足时不得套用本卡结论，回查来源并登记待确认
code_refs: []
gaps:
- 动作
---

# fin-point-mall · business-rules ·…（4）

## 定义
[代码同步2026-11-fin-point-mall] - [fin-point-mall-R019] RiskControlService.checkRiskForSubmitExchange ：券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动…

## 结构
#### [代码同步2026-11-fin-point-mall]

- [fin-point-mall-R019] `RiskControlService.checkRiskForSubmitExchange`：券包、京东寄件、京东健康问诊、京东读书、爱康国宾体检五类权益兑换提单前需过营销风控，命中风控即拦截并统一返回文案"活动太火爆啦没抢到"（P-7017）；每类权益有独立 DUCC 降级开关（默认不降级）和业务组白名单（默认 7007 生活服务包）；风控超时或异常一律放行不拦截；风控请求携带用户PIN、设备信息、首个真实IP（多IP逗号分隔取第一个）、手机号（有则传）和sku；本次增量：补充设备缺失新口径：deviceInfoDTO 为 null 时营销风控与 RCS 均不发起请求、直接放行并打 WARN；对象存在但 eid 为空仍请求风控；多 IP 仍取第一个。(来源:代码同步2026-12-08;source_type:code_verified;target_commit:7a757f6ecbfc6dfeeb88f62a38fd54f1bb7ca56e;代码证据:fin-point-mall:fin-pointmall-domain/src/main/java/com/jd/fin/pointmall/domain/rights/service/impl/RiskControlService.java:113#RiskControlService.checkRiskForSubmitExchange/checkRcsRisk,last_verified:2026-12-08)。
- [fin-point-mall-R020] `RiskServiceGatewayImpl.findRsTypeByExchangeWareType`：兑换商品类型映射风控营销资源类型——优惠券=1、京东商品=4、科技券=5、PLUS异业=6、PLUS券包=7、京东寄件=8、京东健康问诊=9、京东读书=10、爱康国宾体检=11；未映射的新权益类型会走风控异常放行（本次跳过风控不拦截），新增权益类型接入兑换时必须同步补映射(last_verified:2026-11-02)。
- [fin-point-mall-R021] `RiskServiceGatewayImpl.queryStrategy`：生活服务包业务组（DUCC 配置，默认7007）且兑换非优惠券商品时，风控查询走专用通道 plusPointTransaction，其余场景走 simple_activity 通道；调整生活服务包业务组配置时需同步维护各权益的风控业务组白名单(last_verified:2026-11-02)。
- [fin-point-mall-R022] `ActivityWareServiceImpl.buildExchangeLimitWareCacheKey`：活动与活动商品维度支持"每人每月/每人每年"限购，限购重置周期可配置（每月固定日、每年固定月日，精确到时分秒）；月/年限购次数按下单时间所属周期累计，取消兑换和存量回刷也用下单时间生成同一缓存key保证口径一致(last_verified:2026-11-02)。
- [fin-point-mall-R023] `ActivityServiceImpl.buildActivityLimitCacheKey`：活动限购类型为"绑定主活动限购"时，限购次数和月/年重置周期均按主活动的配置计算（子活动只作跳转引用），主活动不允许再嵌套绑定主活动，否则报错(last_verified:2026-11-02)。
- [fin-point-mall-R024] `UserCheckHandler.doCheck`：BPinPlus 业务组（DUCC 配置清单）兑换需同时满足"PLUS会员"和"Bpin企业购用户"双重资格，任一不满足拦截提单；plus 业务组会员身份校验前置到提单校验链；BPinPlus 业务下单 sendPay 按 Bpin/企业购/政企集中开票/电子普票规则打标（0元单与非0元单标识不同）(last_verified:2026-11-02)。
- [fin-point-mall-R025] `PointServiceImpl.rollbackDeductPointFromCancel`：ERP订单取消退积分时，店铺命中"无需积分回退"业务组配置（DUCC 配置，当前为plus/bplus业务组）且用户在下单时点PLUS有效期已中断，则不回滚积分（支付状态置为无需回滚）；有效期未中断或非命中业务组正常回滚(last_verified:2026-11-02)。
- [fin-point-mall-R026] `JdPassSubmitOrderGatewayImpl.writeCostInProductXML`：促销/京豆成本分摊信息仅京豆通业务组写入通下商品XML，非京豆通业务组跳过不写，成本分摊相关需求需先确认店铺业务组(last_verified:2026-11-02)。
- [fin-point-mall-R027] `PayCouponHandlerImpl.checkCanCancelRights`：白条券（科技券）订单取消前需验资——从商品扩展信息取白条活动ID调券系统取消验资接口，验资失败不允许取消；降级开关开启（DUCC 配置）或商品/活动ID缺失时默认允许取消(last_verified:2026-11-02)。
- [fin-point-mall-R028] `JdReadRightsHandlerImpl.checkReadingQualification`：配置在读书资格sku清单（DUCC 配置）中的商品兑换前需校验用户PLUS生活服务读书资格，校验不通过返回"当前读书兑换活动已结束"（P-3177）；清单外sku不校验(last_verified:2026-11-02)。
- [fin-point-mall-R029] `WareBusinessService.checkWareCustomProductModel`：PLUS异业商品在商品扩展信息中配置账号模式（8种：手机号-手机号/京东pin-京东pin/openId-openId/QQ号-QQ号/微信号-微信号/京东pin-openId/京东pin-手机号/手机号-京东pin），模式左侧决定按什么账号提单、右侧决定按什么账号履约；其中手机号-手机号模式强制传手机号（见R011）(last_verified:2026-11-02)。
- [fin-point-mall-R030] `CompareAddressEncryptJob.execute`：兑换订单物流地址敏感字段改为加密存储（新增密文字段），存量明文地址二阶段回填——先仅加密写入不清明文，定时比对密文一致后再清除明文并补加密其他字段；管理后台支持全量/分库分表/单条回填和仅查询回显模式，地址隐私类需求需沿用该分阶段口径(last_verified:2026-11-02)。
- [fin-point-mall-R031] `EncryptedDataValidator.validate`：加密数据验签支持用户PIN白名单（DUCC 配置），白名单内用户跳过验签，用于问题用户排查兜底(last_verified:2026-11-02)。
- [fin-point-mall-R032] `AreaCheckHandler.doCheck`：区域限购校验未通过时，命中特殊sku清单（DUCC 配置）的商品返回专用文案"当前地址尚未覆盖该服务"（P-8025），未命中返回通用区域限购错误(last_verified:2026-11-02)。

## 边界
| 情形 | 结论 |
|---|---|
| 来源明确列出的对象与触发条件 | 按本卡「结构」中的原始结论执行 |
| 来源未列出的对象、条件或时间窗 | 错误：直接外推 → 正确：登记待确认并回查 `source_refs` / `code_refs` |

## 路由
| 类型 | 入口 |
|---|---|
| 原始来源 | `applications/fin-point-mall/system_facts/business-rules.md#代码同步2026-11-fin-point-mall` |
