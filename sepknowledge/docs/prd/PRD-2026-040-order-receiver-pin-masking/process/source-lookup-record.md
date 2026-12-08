# 口径来源与查找记录 — 订单列表收件人 pin 隐藏与导出限制

- prd_id：PRD-2026-040-order-receiver-pin-masking
- 填写人/轮次：主流程（Zero）/ 第 1 轮
- knowledge-loader 新鲜度告警已读：是；TTL到期/过期/stale 源：无命中（本次关键代码事实均走 `~/jd-repos/<repo>` + `origin/release` 实时取证，未依赖过期 code-context 摘要）

> ⚠️ 环境声明：本 PRD 在 Zero 客户端（非 Codex/Claude Code 插件环境）产出，`common/hooks/` 的 PreToolUse/PostToolUse 硬闸（validate-source-lookup.sh / validate-prd-write.sh / record_read.py）**不会自动触发**。按 extract.md Step 0 方案②如实声明：9 项硬闸（来源清单、技术术语、来源标注、半成品占位、§3A 等）靠手工逐条核验，读取账本 `.prd-runtime/read-ledger.jsonl` 为空。下方「在哪查的」路径均为本轮实际 Read/Grep 过的真实路径与行号。

## 第 0 部分 · 需求成立性四问（强制，先于一切）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 成立性1 该能力是否已有现成接口（必须含其他端在用的） | `~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/components/BaseOrder/index.vue` + `~/jd-repos/jd-sep` 的 `jd-sep-web-shop/.../controller/gw/ExchangeController.java`（origin/release） | 查到 | 列表 /exchange/list、详情 /exchange/detail、导出 /exchange/checkDownloadExchange + /exchange/downloadDetailFile 均现成在用；详情敏感字段明文切换机制已在「联系方式/地址」字段运行 |
| 成立性2 调用方能否直接调而不经本方 | `~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/exchangeManage/index.vue` 两 tab 结构 + `ExchangeController.java` 归属 | 查到 | 调用方即 shop 端页面自身，页面与接口同归 jd-sep shop 端，不存在第三方绕过本方 |
| 成立性3 「本方代码零引用」是否等于「必须新接」 | 同上，能力均在用 | 查到 | 不适用——列表/详情/导出能力均在用，非零引用，不构成「必须新接」 |
| 成立性4 页面侧归谁 | `~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/exchangeManage/index.vue` | 查到 | 页面归本方（shop 端 fed.shop-brand，jd-sep 商家后台部署单元） |

## 第 1 部分 · 查找记录（查了什么，查到没有）

| 要确定的口径 | 在哪查的 | 查到了吗 | 结果 |
|---|---|---|---|
| 「收件人 pin」对应的列表字段 | `~/jd-repos/fed.shop-brand/src/views/sepExchangeManage/components/BaseOrder/index.vue:306` + `MixedOrder/index.vue:188` | 查到 | 即列表「用户ID」列（`userPin`），现状用 `encryptUserPin` 过滤器脱敏显示 `****`+后2位 |
| 脱敏过滤器逻辑 | `~/jd-repos/fed.shop-brand/src/filters/index.js:4` | 查到 | 原话 `return '****' + value.slice(-2)`（`****`+pin 后 2 位） |
| 详情页 pin 展示现状 | `~/jd-repos/fed.shop-brand/src/views/sepDiscountedPrice/orderDetail/index.vue:81` + `sepExchangeManage/exchangeDetail/index.vue:85` | 查到 | 详情「用户ID」均 `userPin \| encryptUserPin` 脱敏，无小眼睛 |
| 详情页「小眼睛」现成机制 | `~/jd-repos/fed.shop-brand/src/views/sepDiscountedPrice/orderDetail/index.vue`（发货信息块）+ `src/api/index.js:217` | 查到 | 联系方式/地址已有小眼睛，通过 `datasec-harden-plain` header 控制明文/脱敏，`showData()` 切换；此机制未用于 pin |
| 导出前校验与导出实现（现状限制） | `~/jd-repos/jd-sep` 的 `jd-sep-web-shop/.../service/exchangeFile/impl/DownloadExchangeListServiceImpl.java`（origin/release） | 查到 | `checkDownloadLimit` 仅校验 10 分钟间隔 key，不校验订单状态；`exportFile` 按 param（status 可空）查询导出 |
| 「兑换中」的状态取值 | `~/jd-repos/jd-sep` 的 `jd-sep-domain/.../domain/enums/ProduceStatusEnum.java`（origin/release） | 查到 | `WAIT_PRODUCE(1, "兑换中")`，兑换中 = status=1 |
| 导出 Excel 是否含 pin | `~/jd-repos/jd-sep` 的 `jd-sep-web-shop/.../util/WriteExcelUtil.java` | 查到 | 导出表头含「订单编号/收货手机号/收货地址/姓名/订单状态」，不含「用户ID/pin」 |
| 架构归属（shop 端 vs man 端） | `~/jd-repos/jd-sep` 的 `jd-sep-web-man/.../ExchangeCenterController.java`（origin/release）+ `Constants.java:310` | 查到 | 需求落 shop 端；man 端订单列表 searchList 已功能下线（方法体注释）；「兑换优惠价订单」菜单名常量 `dp-order` |

## 第 2 部分 · 比对记录（有先例的，和先例差在哪）

| 本次方案 | 对标的先例 | 一致还是不同 | 不同的理由 |
|---|---|---|---|
| R3 详情 pin 加小眼睛看明文 | 现状详情页「联系方式/地址」已有小眼睛（datasec 明文切换机制） | 一致 | 沿用同一机制，仅把作用字段从联系方式/地址扩展到 pin |
| R4 导出仅限兑换中 | 无同类历史 PRD 先例（Grep `docs/prd/*/deliver/final.md` 关键词「导出/下载单/导出限制」，仅 PRD-2026-032 出现「不做批量导入导出」非本类） | — | 首次；现状导出无状态限制，本期收紧 |

## 第 3 部分 · 没查到的怎么处理

| 没查到的口径 | 本期怎么定 | 谁来确认 | 阻塞排期吗 |
|---|---|---|---|
| 「隐藏」的具体形态（移除列 vs 脱敏） | PM 已澄清：脱敏展示后两位（保留列），为保证搜索结果 | PM | 否 |
| 搜索表单「用户ID」输入框是否一并处理 | PM 已澄清：搜索还要支持，保留 | PM | 否 |
| 详情 pin 默认脱敏粒度 | PM 已澄清：详情脱敏处理是对的，脱敏后两位 + 小眼睛看真实 | PM | 否 |
| 导出限制是否连带改兑换优惠价订单 tab | 仅订单管理 tab（PM 未要求扩到兑换优惠价订单 tab） | PM | 否 |
| 导出的「仅兑换中」过滤 | PM 已澄清：后端真实过滤，不只改弹窗文案；空结果时提示而非生成空文件 | PM | 否 |
| 详情 pin 小眼睛的实现机制（datasec 网关 vs 前端脱敏切换） | [研发] 非阻塞，产品只约束「默认脱敏 + 点击看真实」，实现由研发定 | 研发 | 否 |
