# PRD-2026-022 draft v1 独立 Review 报告

> Reviewer：context:fork 独立判定 + 三阶段隔离（阶段1只读 v1.md+gap-evidence+代码，阶段2才读 reasoning）。
> Reviewer 无 Write 权限，本报告由主流程代为落盘（内容为 Reviewer 原文）。
> 日期：2026-09-13　｜　agentId: a10bd17bc4e8fb435

## D7-A 独立判定表（阶段1钉死，读 reasoning 之前）

| 功能点 | 独立需求类型判定 | 独立架构归属 | 独立扫出的必写因子锚点 |
|---|---|---|---|
| FP-3.1 商品模式新增「京东pin-openId」 | 决策类（配置型，商家后台建档）。核心动作=新增下拉枚举选项，给下发提供账号类型参数。非消费写类、非状态流转类。 | 配置入口=商家后台前端；下发履约=fin-point-mall + jd-sep 双链路整数透传、后端零改动。 | P8 三层下放/P9 历史空值/F-越界依赖★★★★★/伊藤自查/AUTH浅层/CN5逆向（复用现有取消透传）。P10/E9/STK=不适用。 |

## D1 事实/溯源核验（独立代码抽查）

| PRD 断言 | 独立核验 | 证据 |
|---|---|---|
| code=6 已存在 | ✅ | `PlusCooperatorAccountTypeEnum.java:42` `PIN_TO_OPENID(6,...)` |
| 接口不变/无白名单 | ✅ 强证据 | 该枚举在两后端仓从不被引用，无 getByCode 校验 |
| 无 switch/case 分支 | ✅ | 两仓对 accountType 无 switch/case |
| 整数透传 | ✅ | 新架构 Gateway:253、老架构 Service:124 |
| 扣分全程 pin | ✅ | 两处 setUserAccount(userPin)+setPin(userPin) |
| 配置页 shop 端前端硬编码缺 code=6 | ✅ | create-goods-self.vue:371-374 仅 {2,7} |
| 伊藤隔离 | ✅ | ExchangeWareTypeEnum GIFT(17) vs PLUS_COOPERATOR(29) |

D1 结论：gap-evidence 全部断言实证通过，"最偷懒解=只加前端选项"恰为正解且查透，反作弊通过。

附带发现（均既有代码状态，非本需求引入）：
- 后端读 extParam 拆箱无 null 保护，存量空值行有 NPE 隐患（先于本需求存在，加选项不改变它）。
- 前端 `:disabled="isEdit"` 商品模式编辑态锁定，存量商品无法改配新模式、只能新建。
- 下发收件方由 `queryCooperatorAppKeyByShopId(shopId)`（店铺/业务组→appKey）决定，**非账号类型**。

## D2 业务语言合规
通过。正文零泄漏类名/枚举常量/表名/HTTP码/code=6。openId/京东pin/PLUS/LOL 是业务术语，仓名作架构定位允许。

## D5 完整性
配置型该覆盖项（三层下放/历史空值/存量影响/下发失败/取消逆向/截图差异）全覆盖，无漏关键场景，残留均提醒级。

## D6 越界
无越界。openId→pin 换取已在 §0.5 明确排除，未写成商城的活。★★★★★ 边界守住。

## D7-B 对照（阶段2）
类型/架构/因子/锚点真实性全部一致，trace 更全（多列 n/a 项）、无虚标、无 CN5 越界、无跳步。

## D8 上游风险闭环
本需求判配置档、未走 /design，无 design 风险清单——本维空过。

## Finding 分级
- **严重（阻断 L1）：无。**
- **一般：无实质项。**
- **提醒（留痕，不阻断 deliver）：**
  - R-a 下发路由机制：收件异业方由 shopId→appKey（业务组）决定，非账号类型。建议点明"账号类型只告诉已由 appKey 路由到的异业方按 openId 身份开通；收件方由业务组 appKey 决定"，且"英雄联盟须已作为业务组/有 appKey 配置"是独立前提。
  - R-b 编辑锁：商品模式创建后不可改，存量商品无法改配新模式、只能新建，PRD 建议留痕。
  - R-c 存量空值：P9"存量不受影响"成立于"加选项不动存量值"，但未证明存量行该字段均非空，建议研发/harvest 侧留痕确认。
  - R-d R1 文案代拍充分，无异议。

## 质量层级判定：L2
## 总评：可进入 /deliver（Phase 3）
建议 deliver 顺带吸收 R-a（下发路由=appKey/业务组）一句澄清 + R-b 编辑锁留痕；R-c 作为研发/harvest 确认项带走。
