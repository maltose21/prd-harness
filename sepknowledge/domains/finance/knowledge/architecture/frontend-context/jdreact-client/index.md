# C 端知识（jdreact-JDReactSEP · 用户侧）

> 2026-07-15 建立 · 来源：`~/jd-repos/jdreact-jsbundle-JDReactSEP/jsbundles/JDReactSEP`（React Native / JDReact）
> 归属：C 端 = jd-sep **web-client**（68 路由 / 25 controller，JD Color / JOS 开放网关）[arch:jd-sep]
> 用业务语言描述"用户看到什么、能操作什么、调哪个 functionId"，不写 RN 组件类名（核心原则 #2）。

---

## C 端定位

用户在**京东 APP 内**使用积分兑换的界面（移动端 375 宽）。三端中的"使用"环：`man 配置 → shop 商家设置 → C 端用户使用`。

## 接口契约（C 端特有）

- C 端接口走**统一网关**（`api.m.jd.com` / `api-sep.duiou.com.cn`），靠 body 里的 **functionId** 区分（不是 REST 路径）。共 43 个 functionId（清单 `/tmp/client-api/functionids.txt`，源码 `service/api.js`）。
- **成功契约**：`res.success===true && res.errorCode===1000`（不是 0！errorCode:0 触发"访问的人有点多"兜底页）。
- 敏感字段（手机号/卡密/地址）后端加密下发，前端 3DES 解密。
- 提单 `SEP_EXCHANGE_SUBMIT` 带前端签名 + 幂等 uuid。2026-12-08 源码复核：needReinForce=true，提单与商详一样生成 h5st，并保留 scval=businessType（F-C-03）。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `878bc54` `jsbundles/JDReactSEP/service/api.js:26-30`；`jsbundles/JDReactSEP/service/index.js:52-65`]

## 用户身份（2026-12-08 源码增量）

- **F-C-04**：sepCJSToken 同步写 localStorage；读取优先 localStorage，缺失回退 cookie `3AB9D23F7A4B3CSS`，再回退原 cookie；请求头之外还在表单 URL 参数补 `x-api-eid-token`。运行时网关行为未验证。[from:前端代码 jdreact-jsbundle-JDReactSEP @ `664bee5`,`f2d6644`,`4c59e8f` `jsbundles/JDReactSEP/utils/index.js:489-503`；`jsbundles/JDReactSEP/service/index.js:82-100`；`web/index.tpl.vm:338-345`]

## 渲染方法（2026-07-15 打通）

重编 web-build bundle + patch http-deceiver（node25 坑），playwright 拦 functionId mock（errorCode:1000）。详见 `../index.md` ★关键方法段。真图存 `docs/prototypes/real-client/`（9 页）。

## 页面档案导航

| 档案 | 页面 | 关联能力 | functionId 要点 |
|------|------|---------|----------------|
| `product-detail.md` | 商品详情 | 兑换下单 | SEP_ACTIVITY_WARE_DETAIL / SEP_EXCHANGE_SUBMIT / SEP_EXCHANGE_LIMIT（立即兑换15态） |
| `goods-list.md` | 商品列表 | 兑换查询 | SEP_ACTIVITY_WARE_LIST / SEP_USER_SCORE_QUERY |
| `settlement.md` | 结算页 | 兑换下单 | payType两模板分流（纯积分/混合支付），15个functionId |
| `order-list.md` | 订单列表 | 兑换查询/取消 | SEP_EXCHANGE_ORDER_LIST / SEP_EXCHANGE_CANCEL |
| `order-detail.md` | 订单详情 | 兑换查询 | SEP_EXCHANGE_DETAIL（10条件楼层，取消按ID长度分流老/新链路）|
| `logistics.md` | 物流详情 | 物流履约 | SEP_LOGISTICS_DETAIL（物流不在积分商城域，透传ERP，呼应XM-9）|
| `score-list.md` | 积分明细 | 积分台账/流水 | SEP_USER_SCORE_DETAIL_QUERY / SEP_USER_EXPIRE_SCORE_DETAIL_QUERY |
| `address-list.md` | 地址管理 | 履约 | 京东系SEP_ADDRESS_* vs 非京东系SEP_OUT_ADDRESS_* 两套 |
| `rule-info.md` | 活动规则 | 展示 | SEP_SCORE_RULE（后端富文本）|

## 跨端一致性验证亮点

- **取消分流**：C 端订单详情"取消按兑换单ID长度分流老/新链路"，与后端 `../cross-calls.md ## 1` 的"取消按兑换单ID长度==16分流"**前后端交叉一致** → 能力线贯通证据。
- **限购**：C 端商详 `SEP_EXCHANGE_LIMIT` 校验 → 后端 fin-pm `### exchangeorderlimit`，是 exchange-limit 能力的 C 端入口。

## 与后端事实的关系

页面 → web-client BFF（68 路由）→ web-soa provider。functionId → web-soa 侧 JSF provider 方法名 ⚠️[待补]（可 codegraph 在 jd-sep 核实）。跨仓见 `../cross-calls.md`。
