# 口径来源与查找记录 — 兑换正逆向流水「业务单号1」统一为兑换单号

- prd_id：PRD-2026-038-exchange-billno-unify
- 填写人/轮次：主流程（extract）/ 第 1 轮
- knowledge-loader 新鲜度告警已读：是；本需求取证走 `~/jd-repos/<repo>` 实时 grep（master 分支），涉及「现状/已支持」的判断未单独对比 origin/release，已在 gap-evidence-v1.md 标注 release 分支需研发联调复核。

## 第 0 部分 · 需求成立性四问

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 成立性1 该能力是否已有现成接口（必须含其他端在用的） | `~/jd-repos/jd-sep` 各积分 supplier（ScoreAdapterNewSupplier / JdGreenScoreServiceImpl / SendJingBeanHandler）；`~/jd-repos/jingbean-core` 账本（JPeasEntity / ConsumeBeansService / RollbackBeanService） | 查到 | 调积分的扣减/发放/回滚接口现成，业务单号1 是现有入参字段，问题不在缺接口在传值格式不统一 |
| 成立性2 调用方能否直接调而不经本方 | `~/jd-repos/jd-sep` 业务单号1 赋值点全量 grep（setBusinessBill1 / incomeParam.setBusinessBill1） | 查到 | 本方（jd-sep）就是调用方，赋值点全在本方仓，改造点在本方传值逻辑 |
| 成立性3 「本方代码零引用」是否等于「必须新接」 | —（不适用：非新接能力，改现有传值口径） | 查到 | 不适用，业务单号1 是现有字段，仅统一取值 |
| 成立性4 页面侧归谁 | `~/jd-repos/newadmin.jpos`（TransactionDetailsVo.java / bean_list_detail_table.vm） | 查到 | 「用户积分流水」展示页归积分中台（jpos 后台），只读展示业务单号1，值由本方写入，页面无需改 |

## 第 1 部分 · 查找记录

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 业务单号1 字段由谁写入、有哪些取值 | `~/jd-repos/jd-sep` grep setBusinessBill1 / incomeParam.setBusinessBill1；`~/jd-repos/jingbean-core` 账本回滚逻辑 | 查到 | 6 个写入点取值不统一：`exchangeId_{兑换单号}` / `scorePlanId_{积分计划号}` / 裸兑换单号，详见 gap-evidence-v1.md 入口穷举表 |
| 正逆向不一致的业务根因 | `~/jd-repos/jingbean-core` RollbackBeanService（回滚按 businessBill1 反查原交易）、ConsumeBeansService（退回加 _BACK 到交易号） | 查到 | 退回时按业务单号1 反查原扣减，若正逆向业务单号1 不一致则无法精准溯源 |
| 统一目标格式 | PM 原话「都改成 exchangeid」+ 截图观察 | 查到 | 业务单号1 统一为兑换单号格式，正逆向一致（具体前缀/大小写交研发） |
| 架构归属（jd-sep / fin-point-mall） | `domains/finance/knowledge/architecture/capability-map.md` 积分台账/流水行 + 代码 grep | 查到 | 改造点在 jd-sep；fin-point-mall 是否有调积分传值入口待研发确认 |

## 第 2 部分 · 比对记录

| 本次方案 | 对标的先例 | 一致还是不同 | 不同的理由 |
|---|---|---|---|
| 无同类先例 | Grep 了 docs/prd/*/（关键词：业务单号1 / businessBill1 / 流水统一） | — | 首次，历史 PRD 无「统一业务单号1 口径」类需求 |

## 第 3 部分 · 没查到的怎么处理

| 没查到的口径 | 本期怎么定 | 谁来确认 | 阻塞排期吗 |
|---|---|---|---|
| fin-point-mall 是否也有调积分传「业务单号1」入口、是否需同步对齐 | ⚠️ [代拍决策:产品] 本期按 jd-sep 统一，fin-point-mall 如有同类入口一并对齐（研发核实） | 研发 | 否 |
| 统一后的确切格式（是否保留 `exchangeid_` 前缀、大小写、无兑换单号场景取值） | ⚠️ [代拍决策:产品] 业务口径=统一为兑换单号、正逆向一致；格式细节由研发联调统一 | 研发 | 否 |
| 存量历史流水是否回刷 | ⚠️ [代拍决策:产品] 不回刷历史流水，仅对新产生流水生效（改口径不回刷审计明细的行业惯例；不对就改） | 产品（可事后否决） | 否 |
| 无兑换单号的旁路流水（测试发放/人工调账）是否纳入 | ⚠️ [代拍决策:产品] 不纳入，需求限定「兑换正逆向」，无兑换单号场景维持现状 | 产品（可事后否决） | 否 |
