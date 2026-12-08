# 横切派生视图 · 调用链路（薄指针）

> ⚠️ 本文件**不是真相源**。积分商城的完整调用链视图已在 `domains/finance/knowledge/architecture/cross-calls.md`（13 节，file:line 级验证）。
> 按奥卡姆原则不重复造，本文件只做**快速定位指针**，回溯到 cross-calls 对应节。
> `/sync-core` 更新 code-context 后，若调用关系变化，改的是 cross-calls.md，本指针表随之核对。

## 调用链速查 → cross-calls.md 定位

| 想查的链路问题 | cross-calls.md 节 | 一句话 |
|---------------|:-----------------:|--------|
| 兑换老链路（jd-sep 自处理）vs 新链路（转发 fin-pm）怎么分流 | §1 | 入口都是 jd-sep web-soa，提交按双判断链(businessType/activityWareId)、取消按兑换单ID长度16分流 |
| jd-sep → fin-pm 兑换单写命令 + 反向查询 | §2 | 兑换单权威源正由老架构向新架构迁移 |
| fin-pm 怎么拿 jd-sep 商品/活动/库存数据 | §3 | 共享 DB 直读 + binlog MQ 同步 + 少量 JSF 三路并存 |
| jd-sep ↔ sep-score 积分发放/风控双向 | §4 | sep-score 不存余额，标准租户扣减反向落回 jd-sep |
| 防腐层 adapter 积分操作统一契约 | §5 | 按 supplier 策略路由到京豆/中台/CRM/万家/商羚 |
| 通兑平台跨事业群清算 + 兑鸥接入 | §6 | 甲方↔乙方按汇率换分，积分池出资，无 MQ |
| 各系统 → 京豆余额（门面 jifen-soa + 账本 jingbean-core 分层）| §7 | **仅京豆计价租户**经门面落账本；非京豆租户落各自会员积分系统 |
| ERP 6 类 MQ → jd-sep 与 fin-pm 并行监听 | §8 | 两系统各自监听同组 topic，互不代理 |
| 外部入口 → jd-sep 7 部署单元 | §9 | web-soa 核心枢纽，shop/client 作 BFF 回调 soa |
| 共享/外部依赖（JSF/Redis/ES/MQ/京豆/支付）| §10 | — |
| 京豆/积分生态 23 仓内部关系 | §11 | 账本周边 + 返豆来源，对积分商城多为间接 |
| 路由总数（770）| §12 | web-man 369 + web-shop 293 + ... = 770 |
| 待补/未代码验证 | §13 | sep-account/sep7f 等卫星仓 + 迁移半态项 |

> 详情、溯源、修正历史全在 cross-calls.md。本表只解决"我该翻哪一节"。
