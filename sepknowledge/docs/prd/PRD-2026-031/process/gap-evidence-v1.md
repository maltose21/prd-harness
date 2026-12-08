# 回跳改造证据与判定

核验日期：2026-11-12。主流程执行只读 Git 取证；独立取证任务先查工作副本和 codegraph。没有修改源码、分支、配置或知识库。下列 ref 是本机已有远端跟踪引用，未执行 fetch，也不代表已核实线上部署。

## 1. 版本与证据边界

| 仓库绝对路径 | 实际读取 ref | commit | commit 日期 | 证据边界 |
|---|---|---|---|---|
| /Users/cuizhaoming1/jd-repos/jd-sep | origin/release | 4841d4baa1f0f922e9c6794b989af4e13a5d395f | 2026-10-28 | 已从该 release 快照核验字段和查询映射；不推断线上已部署 |
| /Users/cuizhaoming1/jd-repos/fin-point-mall | origin/release | d0e737787f8c1833053946e21ae08db188eb62f2 | 2026-10-14 | 已从该 release 快照核验新链路详情字段；不推断线上已部署 |
| /Users/cuizhaoming1/jd-repos/jdreact-jsbundle-JDReactSEP | origin/master | f2d664472fb8922b2368eb71866ca54cda943134 | 2026-07-31 | 原始导出快照使用此 ref；不能代表当前线上部署，origin/release 不存在 |
| /Users/cuizhaoming1/jd-repos/jdreact-jsbundle-JDReactSEP | HEAD（本地 master） | f2d93892033e00a359c2bce8c2b18ee04f1536a2 | 2026-06-30 | 独立初查的工作副本基线；成功回跳关键文件与 origin/master 比较无差异，两 ref 不混写为同一 commit |

工具隔离说明：独立取证 Agent 的 Git 访问受其工作树运行限制，不是用户拒绝或仓库权限不足；主流程在自身非隔离工作目录按现有权限执行上述只读命令，未改变隔离或权限配置。

## 2. GE-1：三个业务字段存在于本次兑换详情

### 老链路与对 C 端返回

- `jd-sep-web-client/src/main/java/com/jd/sep/client/domain/dto/response/ExchangeOrderDto.java:14,30,84`：exchangeId（兑换订单 ID）、exchangeTime（注释为“兑换下单时间”）、businessOrderId（业务订单 ID）。
- `jd-sep-web-client/src/main/java/com/jd/sep/client/service/impl/OutSepServiceImpl.java:272-285,308-313`：按本次 exchangeId、businessType 和 userPin 查询；取得该记录后复制给 C 端。查询失败或记录为空返回 null，不能据此保证所有字段永不为空。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/utilService/ApiHandlerUtilService.java:72-77`：exchangeId 取记录 ID，exchangeTime 取 created。

### 新链路与旧入口转换

- `fin-pointmall-app/src/main/java/com/jd/fin/pointmall/app/exchange/api/impl/ExchangeOrderQueryApiImpl.java:450-452,500-502`：详情返回 exchangeId、oldExchangeId、exchangeTime=created、businessOrderId=source.getBusinessOrderId()。
- `jd-sep-web-soa/src/main/java/com/jd/sep/soa/api/handler/api/QueryExchangeDetailHandler.java:266-269,295-297`：对 C 端沿用 oldExchangeId；业务订单号和兑换时间从同笔新链路详情转出。

结论：三个参数应来自本次成功兑换的同一条记录。回跳 orderId 使用业务订单 ID；exchangeId 使用 C 端本次兑换单 ID，不拿新链路内部 ID 替换，也不能假定两个 ID 必须不同。exchangeTime 使用兑换记录的下单时间，不用浏览器跳转时刻。

## 3. GE-2：提单返回不直接包含全部三字段

- 老仓 `jd-sep-api/src/main/java/com/jd/sep/api/result/ExchangeWareResult.java:12-15` 有兑换成功编号 exchangeId；全文没有 exchangeTime 或 businessOrderId。
- 新仓 `fin-pointmall-client/fin-pointmall-api/src/main/java/com/jd/fin/pointmall/client/exchange/dto/ExchangeApiResult.java:7-10` 同样有 exchangeId；全文没有 exchangeTime 或 businessOrderId。

因此不能写“直接从提单结果读取三个参数”。最小候选是取得本次兑换详情；不因此新增订单模型或另建服务。

## 4. GE-3：前端旧快照的成功回跳衔接

文件：`jsbundles/JDReactSEP/pages/Settlement/ErpSettlement.js`，仅为上表 master 快照。

- `975-986`：本次提单取得 exchangeId，零元单成功后查询业务订单号再跳 PLUS 成功页。
- `1000-1013`：非零元单走收银台，不是提单成功即可进入兑换完成页。本期不提前替代支付流程。
- `1180-1187`：getOrderId 以本次 exchangeId 和商品 businessType 查询详情，并返回 businessOrderId。
- `1191-1215`：5901 返回京豆商城；其他对应分支使用固定 PLUS 地址并拼 exchangeScore、linePrice、categoryId、provinceId、cityId，以及可用的 orderId。该方法本身没有 sourceCode=zszicon 过滤。
- 独立取证在结算目录未发现消费 returnUrl 的逻辑；不能把商详 rn_returnUrl 或支付 payReturnUrl 当成本期能力。主流程只核验了关键片段，未把这一负向检索声明升级为全部线上版本事实。

衔接要求是新增 PLUS 提供 returnUrl 时使用新回跳方式；未提供时不改原分支。现有 URL 示例中的 businessType/activityId/skuId/sourceCode 是示例，不能由此新增活动、商品或来源硬过滤。

## 5. GE-4：时间格式和字段缺失的真实不确定性

exchangeTime 的业务含义已核实，但后端 Date、前端显示格式与 PLUS URL 接收格式不是同一件事。Mock 的毫秒值也不是真实新契约证据。PLUS 与积分商城研发须在联调前确定 exchangeTime 的 URL 传参格式，并使用一笔真实成功兑换对账。

详情返回可能为空；已有业务订单号也有可空分支。不能用空串、当前时间、undefined 或兑换单 ID 伪造完整回跳信息。改造需保持兑换结果真实性，成功后的信息获取或打开页面失败不能触发再次提单。

对独立取证报告的核对纠正：报告称“getOrderId Promise 拒绝会进入外层提单 catch”证据不足。主流程片段显示 `984-986` 的嵌套 Promise 没有 return/await，不能据此断言拒绝传播到 `1041` 的外层 catch。只保留已证实的“成功后的详情读取依赖可能失败/字段可能缺失”，不把误判当现有线上 bug。

BRD 所述 PLUS 查询 SKU 缓存的具体层级未核实，本期不宣称已证明任何取详情方案完全绕过该缓存，也不扩大为缓存治理需求。

## 6. gap 档与范围

| 需求目标 | 档位 | 依据 | 后续 |
|---|---|---|---|
| 接收 PLUS 回跳地址，成功后保留原参数并追加本次三字段 | 配置/展示（字段级回跳改造） | BRD + GE-1/2/3；三字段已有详情能力，没有证据需要新数据模型或新服务 | 不走底层 design；写产品规则与联调依赖 |
| 原有提单、积分扣减、库存、权益发放 | 本方复用，不重新设计 | 用户本期改动仅成功回跳；已有系统职责 | 不扩写消费写/库存/发券功能 |
| PLUS 商品信息与复购券展示 | 外部依赖 | BRD；用户要求积分商城 PRD | 不设计 PLUS 内部展示和下发逻辑 |

本期无本方新增 UI，prototype 不触发。只改 PLUS 成功回跳、保持提单链路不变，影响面不触及伊藤库存预占/归还；这是本期范围分析，不是运行时库存回归结果。

独立 gap 对抗初始调用：`call_jIJl0IeR0sSHqrpoF2bdCv9Q`（Agent `a436e9c8c551c7509`）。源码版本补证由主流程独立完成，清单仍需按 sep-extract-reviewer 再核验。
