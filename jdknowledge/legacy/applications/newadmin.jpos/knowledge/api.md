# newadmin.jpos 接口契约（api）

> 单应用真实接口事实层。来源：arch-analysis §3/§7 + 源码核验。
> 本系统对外**唯一使用方是运营/客服人员**（经 ERP 登录访问 Web Action），不对外暴露 RPC 服务；下表 Service 为内部业务逻辑入口。

## 核心 Service 入口（newadmin.jpos 侧）

| 入口 | 职责 | 关联规则 |
|------|------|---------|
| ActivityServiceImpl | 活动/豆池全生命周期（创建/修改/追加/停止/开始/改有效期/改权限/改阈值/余额/收支/名查重/缓存） | BR-ADM-001~016, 038, 039 |
| OaServiceImpl | OA 流程中心对接（提单/撤单/流程实例入库） | BR-ADM-003/004/005 |
| JingBeanJsfServiceImpl | 京豆财务系统授权与账户修改（接口授权/改起止日/查权限） | BR-ADM-009/011/012 |
| AuthUserPrivilegeServiceImpl | RBAC（用户角色/角色权限增量 diff、权限缓存） | BR-ADM-020/021/042 |
| AuthorityInterceptor | 请求级权限网关（URI→authCode 校验、管理员放行、UIM 校验） | BR-ADM-017/018/019 |
| RiskCheckService | 风控分值校验（等级映射阈值、查分剔除、异常兜底放行） | BR-ADM-030/031/032 |
| ExpireJpeasManageRuleServiceImpl | 过期京豆规则配置（增删改、事务、操作日志） | BR-ADM-022/023/024 |
| PushManageServiceImpl | 过期推送人群策略配置（校验范围不重叠/天数一致） | BR-ADM-025/026/027 |
| ActivityRiskApprovalServiceImpl | 风控审批人/申请人绑定（去重校验、OA 带出） | BR-ADM-028/029 |
| ExchangeJpeasOrderServiceImpl | 京豆兑换订单查询 | — |
| ShoppingBeanServiceImpl | 购物送豆/客服订单查询（代理购物豆系统） | — |
| BeanIncomeExpendWarnServiceImpl | 收支预警记录分页查询 | — |
| MarketingToolServiceImpl | 营销工具/来源增删改查 | — |
| ExpiredRulesServiceImpl | 我京京豆文案配置与过期规则联动 | BR-ADM-040 |
| UserInfoServiceImpl | 定向活动 PIN 校验链（真实性/类别/风控）、用户等级查询 | BR-ADM-033/034/035 |

> 上表"关联规则"列为**概念归类**（按业务职责挂靠 Service），不等于规则的代码物理入口；规则的实际代码位置以 business-rules.md 的 file:line 为准。例如 BR-ADM-029（OA 带出风控审批人）概念归 ActivityRiskApprovalServiceImpl（审批人绑定来源），实际代码在 ActivityServiceImpl.java:1947；BR-ADM-011（改有效期同步财务）概念归 JingBeanJsfServiceImpl（财务同步调用），决策逻辑在 ActivityServiceImpl.java:2284-2296。

## 活动创建主流程调用链（以接口活动为例）

```
运营提交创建（Web Action，ERP 登录）
  → AuthorityInterceptor 权限网关（URI→authCode 校验，管理员放行）   [BR-ADM-017/018]
  → ActivityServiceImpl 创建（事务内）：
      写 activity（主表）+ activity_rules（规则表）
      + activity_cost_belong（费用归属）+ activity_concern_person（关注人）
      + 业务报备 + 收支统计初值
  → 判定 OA 流程类型：接口权限含 发放/扣除/强扣/回滚 任一 → 正常流程；
      纯查询类 → 市场部总监流程                                   [BR-ADM-003]
  → OaServiceImpl.postData 提交 OA：
      按 status 选表单模板（1新增/2修改/3追加/4改权限/6改阈值/7改预警阈值）
      → 提交流程中心；返回无 <ProcessDefinition> 视为失败抛异常        [BR-ADM-005]
      → 成功：流程实例 ID 入库（activity_process_instance_id）
  → 活动置"审批中"，刷规则缓存
```

## 活动修改主流程（先撤旧再提新）

```
运营提交修改 → ActivityServiceImpl 改 activity/activity_rules
  → OaServiceImpl：先查活动→OA 流程实例 ID
      → 调流程中心 cancelProcessWithSysCode 撤旧流程
      → 返回不含 "true" 即视为撤销失败，抛异常回滚              [BR-ADM-004]
  → 撤旧成功后提交新流程（同创建的 submit 逻辑）
```

## 接口权限变更主流程（双通道授权）

```
运营改接口权限 → ActivityServiceImpl:
  → 自动追加两个默认权限码：8(bill查询)、10(businessId明细查询)     [BR-ADM-007]
  → 更新本地权限串（activity_rules.permission）
  → 调京豆财务授权：按开关 authUpdateIsStop.isStop 切通道           [BR-ADM-008]
      isStop=true  → JingBeanJsfServiceImpl.authUpdate（财务 JSF）
      isStop=false → JingBeanHttpService.authUpdate（财务 HTTP 备用通道）
  → 财务授权响应码非 SUCCESS 即抛异常（不吞）                       [BR-ADM-009]
```

## 改活动有效期 + 财务同步主流程

```
运营改起止时间 → ActivityServiceImpl:2282-2296:
  → 更新 activity/activity_rules 有效期 + 写日志
  → 仅当豆池编号>0 才调财务 modifyBusinessAccounts 同步起止日       [BR-ADM-011]
  → 财务响应码非 "0000" → 同步失败抛异常回滚                        [BR-ADM-012]
```

## 定向活动建池 PIN 校验链

```
导入 PIN 名单（JSS/JFS 文件） → UserInfoServiceImpl:
  → 验 PIN 真实性（用户中心）
  → 验用户类别（userErpType=90 须 level=90）
  → 风控等级=10(POP供应商)/6(新风控值) → 直接放行不调风控            [BR-ADM-033]
  → 其余等级 → RiskCheckService：本地等级映射风控阈值，
      用户实测分>阈值 → 剔除；映射不到(null)/调用异常 → 兜底放行     [BR-ADM-030/031/032]
```

**活动创建核心入参**：活动类型 + 活动名称 + 豆池信息（编号/营销标记/有效期）+ 接口权限项 + 风控等级 + 费用归属（部门+分摊比例）+ 关注人/申请人 ERP + 申请人。
**活动创建核心出参**：创建结果 + 活动 ID + OA 提单结果（流程实例标识）。
**余额/收支查询核心入参**：活动 ID + 日期/日期区间。
**余额/收支查询核心出参**：豆池实时余额、当日发放（营销豆/普通豆）、当日收入、区间发放/收入汇总。

## 跨系统接口

接收（作为被调方）：
| 调用方 | 入口 | 场景 | 来源 |
|--------|------|------|------|
| 运营/客服人员 | Web Action（Spring MVC，经 AuthorityInterceptor） | 唯一外部使用方，HTTP/MVC 访问全部运营能力 | arch-analysis §7 |

发起（作为调用方）：
| 调用方(newadmin.jpos) | 被调方 | 方式 | 场景 | 来源 |
|----------------------|--------|------|------|------|
| OaServiceImpl | OA 流程中心 ProcessCenterAuthService | JSF | 活动创建/修改/追加/改权限/改阈值/改预警阈值 提审；修改先撤旧流程 | OaServiceImpl.java:116/126 |
| JingBeanJsfServiceImpl | 京豆财务系统 JingbeanService | JSF | 接口权限授权、改账户起止日、查权限 | JingBeanJsfServiceImpl.java:24-122 |
| ActivityServiceImpl | 京豆财务系统（HTTP 通道） JingBeanHttpService | HTTP | 接口权限授权 HTTP 备用通道（isStop=false） | ActivityServiceImpl.java:988-989 |
| ActivityServiceImpl | 京豆核心 ActivityQueryFacade / JingBeanJsfExtension | JSF | 审核状态更新、豆池余额、活动名查重 | ActivityServiceImpl.java:1186/2408 |
| RiskCheckService | 风控服务 RiskQueryService(V2) | JSF | 定向活动建池 PIN 风控分值校验(queryScore) | RiskCheckService.java:94 |
| ActivityServiceImpl | ERP 系统 ErpService | HTTP | 用户部门/组织架构查询（费用归属部门名展示） | ActivityServiceImpl.java:1804-1820 |
| AuthorityInterceptor | HRM/UIM 权限 HrmPrivilegeHelper | SDK | 申请人/关注人 UIM 权限校验 | AuthorityInterceptor.java:95-96 |
| UserInfoServiceImpl | 用户中心 UserInfoExportService | SDK | PIN 真实性校验、用户等级查询 | UserInfoServiceImpl.java:141 |
| ShoppingBeanServiceImpl | 购物豆系统 ShoppingBeans*Service | JSF | 手动领取订单/SKU/日报/订单送豆查询（纯代理） | ShoppingBeanServiceImpl.java:13-92 |
| 多处 | JIMDB/Redis | SDK | 规则缓存、当日/历史收支统计、权限缓存、过期规则缓存、防重 token | ActivityServiceImpl.java:1230-1241；AuthorityInterceptor.java:78 |
| 多处 | JFS/JSS | SDK | 活动文件/Excel（定向 PIN 名单）存储 | JfsRpcServiceImpl / JssServiceImpl |
| 多处 | DUCC 配置中心 | SDK | 站点配置、推送人群标签、营销开关等动态配置 | PushManageServiceImpl.java:232 |

> 与下游京豆核心/财务的关系：本仓是**配置下发方**（授权、改起止日、提审批），不参与实际记账。余额/收支均为只读取数（实时取核心 + 读 JIMDB 聚合缓存）。
