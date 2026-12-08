# 口径来源与查找记录 — 增加 to c 接口：业务订单 id 查询兑换信息

- prd_id：PRD-2026-037-toc-bizorder-query
- 填写人/轮次：主流程 / 第 1 轮
- knowledge-loader 新鲜度告警已读：是；其中状态为 TTL到期/过期/stale 的源：系统全景（system-overview）、架构协作层（overview/capability-map/cross-calls/migration-status）、代码知识索引（jd-sep/fin-point-mall code-context）、兑换模块 exchange。这些来源仅作待复核线索；本需求涉现状结论均已用 `~/jd-repos/fin-point-mall` + `~/jd-repos/jd-sep` 实时代码取证（见下）。

## 第 0 部分 · 需求成立性四问（强制）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 成立性1 该能力是否已有现成接口（必须含**其他端在用的**） | ~/jd-repos/fin-point-mall 的 ExchangeOrderRepositoryImpl.java:1017-1025 + FinExchangeOrderMapper.xml:592-597 + ExchangeOrderQueryApi.java / QueryExchangeOrderApiParam.java | 查到 | 底层「凭用户+业务订单号查兑换单」能力已存在（SQL `WHERE user_pin AND business_order_id`），但只被 ERP 订单消息内部调用；对外查询接口入参无业务订单id，未对外暴露 |
| 成立性2 调用方能否直接调而不经本方 | ~/jd-repos/fin-point-mall QueryExchangeOrderApiParam.java；~/jd-repos/jd-sep ExchangeInfoQueryController.java | 查到 | 不能。现有对外查询接口入参只认兑换单id（exchangeId）/uuid，调用方持业务订单id无法直接调 |
| 成立性3 「本方代码零引用」是否等于「必须新接」 | ~/jd-repos/fin-point-mall grep queryExchangeByBusinessOrderId 全调用点 | 查到 | 不是零引用。有 6 个 ERP 订单 MQ 消费方内部调用（OrderRefund/Reconciliation/Complete/Cancel/SelfMarketOutStorage/PopOutStorage Gateway）。缺的是对外接口层，不是底层数据能力 |
| 成立性4 页面侧归谁 | 需求原文（extract/original-input.md） | 查到 | 无页面侧。纯后端 to c 接口，无页面变更 |

## 第 1 部分 · 查找记录

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 底层按业务订单id查兑换单能力是否存在 | ~/jd-repos/fin-point-mall ExchangeOrderRepository.java:265 + ExchangeOrderRepositoryImpl.java:1017-1025 | 查到 | 存在且在用（仅内部 MQ） |
| 现有对外查询接口入参是否含业务订单id | ~/jd-repos/fin-point-mall QueryExchangeOrderApiParam.java / QueryExchangeOrderListApiParam.java / shop QueryExchangeOrderDetailApiParam | 查到 | 均不含。入参为 exchangeId/oldExchangeId/uuid/userPin 等 |
| C 端兑换查询入口现状 | ~/jd-repos/jd-sep ExchangeInfoQueryController.java（/color/exchangeQuery/order/detail） | 查到 | 入参 body 解析 businessType+exchangeId+userPin，无业务订单id |
| 业务订单id 的语义（同一字段多写入者） | ~/jd-repos/fin-point-mall ERPOrderHandlerImpl.java:298 / CouponPackageHandlerImpl.java:293 / PayCouponHandlerImpl.java:102-105 | 查到 | 多义：ERP 实物单是 ERP 单号、PLUS 券包是兑换单id、券类有拼接规则 |
| 兑换单权威源迁移状态 | domains/finance/knowledge/architecture/capability-map.md §一「兑换查询」行 | 查到 | 兑换单权威源正由 jd-sep→fin-point-mall 迁移中，老架构反向消费新架构查询接口（⚠️ 该文件 TTL 到期，已按代码核实 fin-point-mall 侧查询能力） |
| 架构归属（C 端入口/数据层） | domains/finance/knowledge/architecture/capability-map.md §一 + §六 | 查到 | C 端入口 jd-sep web-client；兑换单数据与查询底层 fin-point-mall（跨两仓） |
| 同类历史 PRD 先例 | docs/prd/PRD-2026-031/draft/v1.md（orderId=本次兑换对应的业务订单ID，不用兑换单ID替代） | 查到 | 历史已确认「业务订单ID ≠ 兑换单ID」口径；但无「凭业务订单id反查兑换信息的对外接口」直接先例 |
| 产品边界（是否越界） | domains/finance/knowledge/product-scope.md | 查到 | 兑换单查询属「承载积分兑换全流程」职责内，不越界 |

## 第 2 部分 · 比对记录

| 本次方案 | 对标的先例 | 一致还是不同 | 不同的理由 |
|---|---|---|---|
| 业务订单id ≠ 兑换单id 的口径 | docs/prd/PRD-2026-031（orderId=业务订单ID） | 一致 | 沿用 |
| 对外接口新增业务订单id入参 | 无同类先例（grep 了 docs/prd/*/ 关键词：业务订单/兑换单查询） | — | 首次（底层能力现成，本次仅补对外接口层） |
| 查询返回兑换单详情 | 现有兑换单详情查询（jd-sep C 端 /color/exchangeQuery/order/detail） | 一致 | 复用现有兑换单详情返回语义 |

## 第 3 部分 · 没查到的怎么处理

| 没查到的口径 | 本期怎么定 | 谁来确认 | 阻塞排期吗 |
|---|---|---|---|
| 业务订单 id 的具体口径（调用方传入的是哪种单号） | 复用现有兑换单业务订单号字段语义，具体解析规则研发联调时与调用方对齐，PRD 不写死 | 研发 | 否 |
| 覆盖范围：老链路（jd-sep）兑换单是否同口径可查 | 本期按「新链路兑换单可查」写；老链路能否同口径覆盖标研发确认，若不能则在查无结果时按正常返回处理 | 研发 | 否 |
| to c 接口的调用方身份与鉴权方式 | 代拍：仅查发起人本人兑换单（用户身份校验），防越权；若为系统间查询另行提出 | 研发（实现层）+ 产品（已代拍） | 否 |
