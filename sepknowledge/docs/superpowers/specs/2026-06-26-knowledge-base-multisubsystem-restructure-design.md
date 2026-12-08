# 知识库多子系统架构补全 — 设计文档

> 状态：待 PM 评审
> 日期：2026-06-26
> 来源：4 个本地仓库（jd-sep / point-shop-sep / point-shop-sep-score / fin-point-mall）的 agent-team 深度代码分析 + 主体源码交叉验证
> 触发：PM 提供部门架构清单（13 个子系统），要求知识库完整、准确符合部门架构

---

## 1. 问题陈述

部门架构清单显示「积分权益兑换平台(jdsep)」由约 13 个独立部署子系统构成，但当前知识库仅建模为 **2 个系统**（jd-sep 老架构 + fin-point-mall 新架构）。这是核心不准确：

- `core/system-overview.md`、`core/architecture/*` 把 jd-sep 当成「一个老架构系统」
- 实际 jd-sep 是 **22 模块 Maven monorepo，产出 7 个独立部署 WAR**，每个对应清单里的一个子系统
- 另有 **2 个独立 monorepo 仓库**（point-shop/sep、point-shop/sep-score）完全未被知识库记录
- 真正的积分余额权威源 **积分中台/JingBean** 从未在知识库出现

## 2. 已验证的真实架构（全部 [from:代码] 交叉核实）

### 2.1 系统全景：6 个代码可验证系统 + 5 个外部权威系统

| 系统 | 仓库 | 代际/定位 | 验证状态 |
|------|------|----------|---------|
| **jd-sep** | app/jd-sep | 老架构 monorepo，7 部署WAR，全功能 | ✅ 已克隆+索引 |
| **fin-point-mall** | finance-asset-group/fin-point-mall | 新架构 DDD，兑换能力 | ✅ 已克隆+索引 |
| **point-shop/sep** | point-shop/sep | 通兑平台 + 防腐层adapter + 兑鸥web | ✅ 已克隆+索引（新发现）|
| **point-shop/sep-score** | point-shop/sep-score | 积分发放/渠道/风控 SaaS中台 | ✅ 已克隆+索引（新发现）|
| **积分中台/JingBean** | com.jd.jpos.jingbean（外部） | **积分余额真正权威源** | ⚠️ 外部，仅JSF接口可见 |
| sep-account（孟菲斯mini-user）| 待PM给URL | SaaS租户账户（非积分）| ❌ 未克隆 |

清单中其余名称（sepman/sepmq/sepsoa/sepworker/Client/Shop）= **jd-sep monorepo 的部署单元名**，非独立仓库。

### 2.2 jd-sep 的 7 个部署单元（权威源：`ApplicationNameEnum.java`，已读取确认）

双部署模型：每个 WAR 同时部署到 JD 内部域 + 兑鸥商业SaaS域（duiou.com.cn）。

| 部署单元 | 清单子系统 | 角色 | 路由数 | 关键事实 |
|---------|-----------|------|-------|---------|
| jd-sep-web-soa | 积分商城-Soa | **核心后端/枢纽** | 22(回调) | 67个JSF provider + PaaS兑换引擎；shop/client 都JSF调它 |
| jd-sep-web-man | 积分商城-man(sepman) | 运营后台 | 369 | ERP水印+SSO；68 controller；PaaS租户管理 |
| jd-sep-web-shop | 积分商城-Shop(login4shop) | 商家后台BFF | 293 | **login4shop=本WAR部署名**；157个JSF consumer→soa；不含业务逻辑 |
| jd-sep-web-client | 积分商城-Client | C端API BFF | 68 | JD Color/JOS 网关；47 consumer→soa |
| jd-sep-web-mq | 积分商城-Mq(sepmq) | MQ消费 | 4 | ~37 JMQ监听（ERP订单生命周期/binlog缓存同步）|
| jd-sep-web-worker | 积分商城-Worker(sepworker) | 定时任务 | 9 | XXL-Job；76 handler（29异步任务+47定时）；确认t.sep.jd.com/task/list |
| jd-sep-web-jsf | 积分商城-JSF泛化调用 | 泛化JSF网关 | 5 | Spring Boot；JsfGenericService 动态代理任意后端JSF |

清单「DC/JSF泛化调用(sep-stat-service)」需拆分：**JSF泛化调用=web-jsf**（WAR），**DC/统计=外部 sep-dc-api 服务**（worker写、shop/man读）。`sep-stat-service` 名称在 jd-sep 仓库 0 次出现。

### 2.3 point-shop/sep（新发现 monorepo，6模块3部署app）

- **sep-score-market-soa（通兑平台）**：跨事业群积分清算/通兑引擎。甲方(集团)↔乙方(事业群)按汇率换分，积分池(ScorePool)出资，风控门控，debit-then-credit补偿语义。自有 `se_score_*` 表。
- **sep-external-adapter（防腐层adapter）**：积分操作统一契约façade，背后用 supplier 策略路由到 京东积分中台/京豆、各业务线HTTP/JSF、CRM、万家、商羚identity。无状态。
- **sep-export-web（兑鸥接入）**：对外HTTP兑换提交入口，转发到通兑SOA。
- 多租户=DUCC配置+alias路由（兑鸥/伊藤/青绿/商业版/统一版），非代码级PaaS。无MQ。

### 2.4 point-shop/sep-score（新发现 monorepo，11模块，含PaaS层）

- **定位**：积分发放/消费的「规则·渠道·风控·冻结编排·流水镜像」SaaS中台，架在 jd-sep 原子积分操作之上。
- **关键**：本系统**不存余额**（se_score_user 无余额字段）。标准租户(京兑)的发放/扣减最终**反向调用 jd-sep** 的 `SepShopScoreOperateService.incomeScore/consumeScore`。
- 自有：积分渠道(se_score_channel + JSF适配)、积分计划、风控子系统(se_risk_*)、黑名单、冻结、流水镜像(se_score_change)+ES。
- PaaS=JD Matrix 泛PaaS SPI（horz标准版京兑 / vert伊藤覆盖黑名单Ext）。

### 2.5 跨系统调用拓扑（核心修正）

**兑换主链路（两条，按 activityWareId 灰度白名单分流）**：
- Path A 老链路：用户→jd-sep web-soa `ExchangeWareHandler`→自处理→积分中台 `JingBeanJsfFacade.consumeBeans`
- Path B 新链路：jd-sep `rewardNewFinPointMall()`→JSF `exchangeOrderCommandApi.submitExchange`→fin-point-mall→`PointGatewayImpl.deductPoint`→积分中台 `JingBeanJsfFacade` **直连**

**权威源方向**：
- 兑换单：jd-sep → fin-point-mall 迁移中（灰度白名单）
- 积分余额：**积分中台/JingBean（外部，稳定，所有系统最终落到这）**
- 商品/活动/库存：jd-sep（master表+binlog同步给fin-pm）
- 通兑：point-shop/sep（sep-score-market-soa）
- 积分渠道：**两层并存**（jd-sep有scoreChannel/Jsf/Http+风控+man后台；sep-score有自己的se_score_channel SaaS发放规则）— 非「迁移」关系
- fin-point-mall ↔ jd-sep：**共享DB（infra/sep sepmapper直读jd-sep表）+ binlog MQ（sep_data_sync/sep_es_sync）**

## 3. 落库决策（已 PM 确认）

1. **清单数据落 core**：core/architecture 下建 subsystem-registry，部署/组织事实标新溯源 `[from:部门架构清单]`，与 `[from:代码]` 并存。core 仍是真相源，但区分「代码事实」与「部署事实」两种置信度。
2. **7个卫星仓库**：尝试 clone 做完整代码分析（已完成可达的；4个待PM给URL）。
3. **执行方式**：Workflow 编排（多agent并行分析→主体改写→独立review agent审查）。

## 4. 知识库改写方案

> ⚠️ **路径已更新**：仓库在本任务进行中迁移到部门五层架构（commit 32a22e3）。下方全部为五层结构下的真实路径。旧 `knowledge/core/*` 已不存在。
> 系统归属约定：用文件内行内标注 `[arch:jd-sep|fin-point-mall|point-shop-sep|point-shop-sep-score|jingbean|both|multi]`，**不按系统建目录**。需扩展现有 `[arch:...]` 取值表以容纳新系统。
> 仓库克隆位置：项目内 `.repos/`（gitignored）为约定位置；卫星仓库 clone 到此并补 codegraph 索引。

### 4.1 新增源标签（common/rules/knowledge-format.local.md）
- `[from:部门架构清单]` — 组织/部署事实（域名、仓库地址、鉴权、JONE部署名），PM清单权威
- `[from:代码]` — 代码可验证事实（保持现状）
- 二者可在同一文件并存，每条注明
- `_meta/source-registry.yaml` 同步登记新标签

### 4.2 domains/finance/knowledge/architecture/ 重构（系统拓扑集中层）
| 文件 | 动作 | 内容 |
|------|------|------|
| `subsystem-registry.md` | **新建** | 13子系统注册表：名称/仓库/部署域名/鉴权/对应代码单元/溯源 |
| `overview.md` | 重写 | 6系统全景（不再是2系统）；jd-sep=7部署单元；加积分中台外部权威源；修正"用户→fin-pm→jd-sep"错误流向 |
| `capability-map.md` | 重写 | 能力→部署单元粒度（soa/man/shop/client/mq/worker）；修正积分渠道双层 |
| `cross-calls.md` | 重写 | 全量拓扑：4仓库×外部；兑换两链路；JingBean余额权威；通兑/adapter/sep-score边界 |
| `migration-status.md` | 更新 | 兑换单jd-sep→fin-pm灰度；补通兑/积分中台 |
| `code-context/index.md` | 更新 | 4仓库（+卫星）本地路径(.repos/)+索引状态+release基线 |
| `code-context/point-shop-sep.md` | **新建** | 通兑+adapter+兑鸥web 代码摘要 |
| `code-context/point-shop-sep-score.md` | **新建** | 积分发放SaaS中台 代码摘要 |

### 4.3 domains/finance/knowledge/ 域事实层
| 文件 | 动作 |
|------|------|
| `system-overview.md` | 重写系统全景表+模块地图（6系统）|
| `glossary.md` | 新增「积分中台/JingBean」「通兑」「防腐层adapter」「部署单元vs仓库」「BFF」「事业群甲方乙方」词条 |
| `cross-module-rules.md` | 校正 XM 规则中的系统边界（退款/积分中台/通兑）|

### 4.4 applications/*/knowledge/ 单模块事实层（扩展 [arch:] 取值）
| 文件 | 动作 |
|------|------|
| `exchange/{responsibilities,business-rules,common-risks}.md` | 校正：两兑换链路、积分中台扣减真相、9/27权益处理器、强制成功不变式、共享DB |
| `point-pay/{responsibilities,business-rules,common-risks}.md` | 重写：积分余额=积分中台；jd-sep多后端Supplier/sep-score规则中台/通兑 各自层次；冻结=外部；积分渠道双层 |
| `ware-stock/{responsibilities,business-rules,common-risks}.md` | 校正：jd-sep库存master双缓存引擎；fin-pm缓存预占+分片；共享DB只读；盈余归还 |

### 4.5 顶层与组件
- `CLAUDE.md` 系统定位表：2系统→6系统+部署单元说明（注意：CLAUDE.md 在迁移后已更新过，需基于当前版本改）
- `asset-index.yaml`：application pack 的 `system:` 字段补 point-shop-sep / point-shop-sep-score（如纳入）
- `domains/finance/agents/architecture-mapper.md`：更新其系统映射知识（含"老架构"表述）

## 5. 执行编排（Workflow）

**Phase A 改写**（按文件分组并行，worktree隔离避免冲突）：
- A1 subsystem-registry（新建，最高优先级，其他文件引用它）
- A2 architecture/* 4文件
- A3 core模块文件 + 2个新仓库index
- A4 顶层（index/CLAUDE/glossary）

**Phase B 独立审查**（review agent，全新上下文，不看改写agent推理）：
- 每个改写文件 → 独立 review agent 对照源码逐条验证 claim
- 检查项：①每条事实有溯源 ②代码claim能grep到 ③无残留「2系统」旧表述 ④文件间一致（registry↔overview↔capability-map↔cross-calls）⑤无类名/接口名泄漏到业务正文（项目硬规则）
- 不通过→回 Phase A 修

**Phase C 收尾**：evolution-log 记录本次重构；neat-freak 同步 memory。

## 6. 待确认/未验证项（不编造，明确标注）

- 4个卫星仓库（sep-account/sep-stat-service/sep7f/login4shop静态前端）待PM给URL → 暂以「记录型+jd-sep侧引用反推」建档并标 `⚠️未代码验证`
- `TaskDispatcherProviderService` provider（通兑消费，4仓库内未找到）
- `save_plan_user_score` MQ生产者
- beta-m-sep.jd.com（清单）vs api-fsep.jd.local（代码）映射关系
- 两个 point-shop 仓库仅 master 无 release 分支（与 jd-sep/fin-pm 不同）

## 7. 成功标准

- [ ] 13个清单子系统全部在 subsystem-registry 可查，每个有溯源
- [ ] jd-sep 7部署单元各自职责/路由/依赖准确
- [ ] 2个新仓库完整建档（定位/域模型/JSF契约/调用拓扑）
- [ ] 积分中台余额权威源、兑换两链路在 cross-calls 准确呈现
- [ ] 积分渠道双层关系修正（非迁移）
- [ ] 所有改写文件通过独立 review agent 源码核实
- [ ] 无「积分商城=2系统」残留表述
- [ ] 业务正文无类名/接口名泄漏（项目硬规则）
