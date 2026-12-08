# 积分商城 shop 端防呆盘点 · 缺口总台账

> 2026-07-22 建立 · 来源：8 个并行扫描 agent 全覆盖 114 个 vue 文件（`~/jd-repos/fed.shop-brand/src/views/`，master 分支）
> 用途：所有后续产出（三段式报告、改进原型、防呆规范）的唯一数据源。每条缺口坐实到 `文件:行号`。
> 口径：全口径（输入填错 + 误操作 + 误提交）。纯展示页无写操作 = 无缺口，不计入。

---

## 缺口总数

**🔴 高危 40 · 🟡 中危 43 · 🟢 达标处若干（作改进标杆）**

| 模块 | 高危 | 中危 | 备注 |
|------|-----|-----|------|
| 活动管理(新版 event) | 11 | 9 | 重灾区，建品/建活动全链路裸输入 + 3 处代码级空转 |
| 兑换优惠价 | 7 | 4 | 钱/积分/库存/返利全裸输入；MoneySetDialog 折扣是全仓唯一标杆 |
| 积分系统管理 | 6 | 6 | 资损字段裸输入；拉黑防护方向做反；发放/扣除不回显 |
| 商品+订单 | 5 | 5 | 库存/单价裸输入；min/max 当字符长度 |
| 积分管理(私有+联盟) | 4 | 6 | 计价/返利/预算裸输入；确认弹窗不回显数值 |
| 活动管理(旧版) | 4 | 9 | 库存超卖；min/max 当字符长度；删补库存任务无确认 |
| 账号+数据+装修 | 1 | 5 | 更换主账号无确认；手机/邮箱排除在 rules 外 |
| 购物返积分+营销+门店 | 2 | 4 | 返积分比例走 Excel 前端零校验；删名单批量不可逆无确认 |

---

## 五类系统性模式（40 高危全部归入其一）

- **P1 数值裸输入无上限** — 数字字段用裸 `<el-input>`，无 min/max、无 precision、无步进控件。想设 1 填成 100/天文数字/负数/小数全部放行。**最普遍，占高危约 2/3。**
- **P2 min/max 被当字符长度** — Element `el-form` rule 里不带 `type:'number'` 的 `min/max` 校验的是字符串位数，不是数值范围。写 `min:1,max:8` 看着像"1到8"，实则"1到8位字符"= 可填 99999999。**开发和 code review 都会被骗过，比 P1 更隐蔽。**
- **P3 确认弹窗不回显数值** — 改积分计价/发放/扣除有二次确认，但文案只说"是否确认"，不显示"改成多少/发多少/给谁"。用户没机会在确认时发现填错，二次确认形同虚设。
- **P4 危险操作无确认 / 方向做反** — 加黑冻权限（危害大）无确认，移出黑名单（危害小）反而有确认；删补库存任务、删名单批量不可逆均无二次确认。
- **P5 校验写了但空转** — `prop` 拼成 `porp`、校验器定义了没挂进 rules、净化函数写错变量。开发本想防呆，代码 bug 让它空转。

## 三处达标标杆（改进直接照抄，不用另设计）

- `sepActivityManage/components/StockTaskSetting.vue:254-263` 补库存数量 `promotionNum`：`el-input-number :min=1 :max=99999999 :precision=0 :step=1 :controls=false` + required。**数值字段范式。**
- `sepActivityManage/components/GoodTable.vue:157-166` 权重 `weightNum`：`el-input-number :min=0 :max=999999 :precision=0`。
- `sepDiscountedPrice/components/MoneySetDialog/index.vue:37-47` 折扣 `discount`：`el-input-number :min=0 :max=9.99 :precision=2`。**带小数的数值范式。**

---

## 高危缺口逐条台账（G01–G40，按模块聚合）

### 活动管理(新版 event) — sepActivity/

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G01 | createStepOne 建活动一步 | 订单总金额 totalAmount | P1 | 裸 input，金额无 type/正则/precision/负数校验，仅判空 | createStepOne.vue:240-244 |
| G02 | createStepOne | 订单笔数 count | P1 | 裸 input，无任何数值约束，仅判空 | createStepOne.vue:232-236 |
| G03 | goodItem 建品卡片 | 支付金额 payAmountStr | P1 | 裸 input，积分+人民币场景量级/小数极易错，仅判空 | goodItem.vue:90-98 |
| G04 | goodItem | 划线价 linePrice | P1 | 裸 input，"积分"单位时无任何数值约束 | goodItem.vue:109-114 |
| G05 | goodItem | 活动商品库存 stock | P2 | rules `min:1/max:8` 是字符长度非可用库存；页面"最大可设 stock-preStock"仅文案不校验，超卖 | goodItem.vue:253-266 |
| G06 | goodItem | 兑换积分 exchangeScore | P1 | 仅拦小数+提交查<0，无长度/上限，可填超大积分 | goodItem.vue:80-89 |
| G07 | editDialog 编辑商品 | 库存 stock | P1+P2 | 连 type=number 都没有的纯裸 input，比 goodItem 更弱 | editDialog.vue:275-284 |
| G08 | editDialog | 支付金额 payAmountStr | P1 | 裸 input，金额无量级/精度/负数防护 | editDialog.vue:75-83 |
| G09 | editDialog | 划线价 linePrice | P1 | 裸 input | editDialog.vue:99-103 |
| G10 | subGoodTable 门店库存 | 门店库存 count | P5 | changeCount 净化写错变量（写进无用 this.count），model 从未被清洗 | subGoodTable.vue:300-302 |
| G11 | subGoodTable | 门店库存 count 上限 | P2 | 页面显示 availableStock 但 comfirmAdd 仅判空，可超可用库存分配 | subGoodTable.vue:90-105 |

### 兑换优惠价 — sepDiscountedPrice/

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G12 | DPGood 商品表格 | 活动库存 stock | P1 | 裸 input+整数过滤，无 max，可填天文数字 | DPGood/index.vue:141-147 |
| G13 | DPGood | 兑换消耗积分 score | P1 | 裸 input，无 max | DPGood/index.vue:158-164 |
| G14 | DPGood | 兑换金额 payAmount | P1 | 无 max；SKU 超京东价只 error 不重置输入值，仅 ≤50% 软提示 | DPGood/index.vue:178-185,481-484 |
| G15 | AddStock 补库存弹窗 | 新增库存 count | P1+P4 | 裸 input 无 max，允许 2 位小数提交时 parseInt 静默截断；无二次确认、无当前库存参照 | AddStock/index.vue:12-19,99-101 |
| G16 | BatchSetRebateDialog | 承担返利金额 rebateAmount | P1 | 裸 input，返利金额无上下限 | BatchSetRebateDialog/index.vue:36-42 |
| G17 | MoneySetDialog | 批量兑换积分 score | P1 | 裸 input 无 max，一次写入所有选中商品 | MoneySetDialog/index.vue:21-26 |
| G18 | createActivity | 兑换数量限制 limitCount | P1 | 裸 number 无 min/max，规则仅 required | createActivity/index.vue:84-92,306 |

### 积分系统管理 — sepIntegralSystemManage/

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G19 | integrationInfo 积分配置 | 兑换比例 valuationMoney/Score | P1+P4 | 裸 input 无 rules 无 $confirm，可空值直接"立即生效"，核心资金参数 | integrationInfo.vue:83-100,185-192 |
| G20 | blackListManage | pin上传批量拉黑 | P4 | batchAddBlacklist 冻结用户权限，零二次确认 | blackListManage/index.vue:274-296 |
| G21 | channelEdit 积分计划 | 总发放积分数 totalGrantScore | P1 | 裸数值 riskFormRules 无此项，量级填错=超发 | channelEdit.vue:602-608 |
| G22 | channelEdit | 总预算 totalBudget | P1 | 裸数值无上限无校验 | channelEdit.vue:615-621 |
| G23 | channelEdit | 日发放积分数 dayGrantScore | P1 | 裸数值无上限无校验 | channelEdit.vue:628-634 |
| G24 | distributionModal 发放/扣除 | 积分数值 changeScoreNum | P1+P3 | maxLength=9 仅字符数，单次可发/扣 9.99 亿；两步确认不回显金额/pin/条数 | distributionModal.vue:113-119,146-148 |

### 商品+订单 — sepGoodManage/ sepExchangeManage/

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G25 | create-goods-self 自定义商品 | 商品单价 price | P1+P2 | 裸 number，required=false 无 validator，可填负数/0/小数/8位大数 | create-goods-self.vue:129-134,330-338 |
| G26 | create-goods-self | 商品库存 stock | P1+P2 | 裸 number 无 max/precision，新建 preStock=0 时 validateStock 失效，可填 0/负/小数/99999999 | create-goods-self.vue:147-153,251-260 |
| G27 | create-goods-real 京东商品 | 商品库存 stock | P1+P2 | 裸 number 无 max/precision，长度上限 8 位可达 99999999，可填小数 | create-goods-real.vue:92-98,199-208 |
| G28 | edit-address-dialog | 收货手机号 userPhone | P1 | 无格式 validator 无正则过滤，仅 maxlength=20，可填字母/非法号 | edit-address-dialog.vue:25-31 |
| G29 | (系统性) 商品/订单全模块 | 库存/单价/京豆数 | P2 | 无一用 el-input-number，无一设 precision，min/max 全是字符长度 | 见 G25-G27 |

### 积分管理(私有+联盟) — sepIntegralManage/

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G30 | integrationCreateOrEdit | 兑换比例 valuationMoney/Score | P1+P3 | 裸 input 无上限无量级校验，confirm 不回显数值，积分计价资损 | integrationCreateOrEdit.vue:45-52,296 |
| G31 | channelAddOrEdit 渠道 | 消费返利 amount+giveOutNum | P1+P3 | 无上限无量级校验，confirm 不回显，返利资金失控 | channelAddOrEdit.vue:138,144 |
| G32 | channelAddOrEdit | 总预算 totalBudget | P1 | 裸 input，零校验无过滤无 min-max | channelAddOrEdit.vue:485-490 |
| G33 | channelAddOrEdit | 用户单次领取值 userSingleReceiveLimit | P1 | 仅 required，无数值/范围校验 | channelAddOrEdit.vue:589-594 |

### 活动管理(旧版) — sepActivityManage/

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G34 | activityShopManage 选品 | 活动商品库存 stock | P1+P2 | 裸 number 无过滤，max:8 是位数，从不校验 stock≤availableStock，超卖/负/小数/科学计数全放行 | activityShopManage/index.vue:663-667,849-857 |
| G35 | activityShopManage | 数值 rules 集体误用 | P2 | stock/exchangeScore/limitCount 的 min1max8 全是位数非数值范围 | activityShopManage/index.vue:849-885 |
| G36 | activityModify 建活动 | 活动限购数量 activityLimitCount | P1 | 裸 input，type2/3 时无 required 无 min/max，空值/天文数字可提交 | activityModify/index.vue:167-173,1717-1723 |
| G37 | StockTaskSetting 补库存任务 | 删除任务 | P4 | taskDelete 直接调接口删除，无二次确认，误点即删 | StockTaskSetting.vue:70-89,193-200 |

### 账号+装修 / 购物返积分

| ID | 页面/组件 | 字段/操作 | 模式 | 缺口 | 位置 |
|----|----------|----------|------|------|------|
| G38 | merchantManage 商家管理 | 更换主账号 | P4 | comfirmChangeAccount 点确定即执行，无风险提示，未选账号也可提交 | merchantManage/index.vue:451,680-702 |
| G39 | 购物返积分 ActionDialog | 返积分比例（Excel上传） | P1 | 比例全走 Excel 上传，前端零数值输入零校验，比例填错量级前端拦不住 | ActionDialog/index.vue:40-65,187-197 |
| G40 | 购物返积分 ActionDialog | 删除名单批量不可逆 | P4 | handleOk 直接调 delWareList，无二次确认、不显影响行数 | ActionDialog/index.vue:163-186 |

---

## 中危缺口（43 个，按模式批量归类，不逐条配原型）

- **P1 裸输入无上限（中危变种）**：活动新版 limitCount 可为 0/门槛 value 无上限；积分管理 totalGrantScore/dayGrantScore placeholder 谎报约束、giveOutNum 无 maxLength；兑换优惠价 reduceMoney 无 max；商品 perWareNumber 可输小数被静默截断；活动旧版 exchangeScore/limitCount 负数仅提交时拦、等级积分无 precision、划线价可负 checkPrice 被注释、addedStock 无 rules。
- **P3 确认不回显**：发放/扣除文案不回显；批量移除黑名单不显影响行数/pin。
- **P4 批量不显影响行数**：活动新版下发子店/门店不显数量；兑换优惠价批量删除/批量设价/批量返利不显 N 行；活动列表终止子活动确认无影响面；清零库存 popconfirm 不显当前库存。
- **P5 校验空转**：goodItem/editDialog 的 checkCount/checkPrice 死代码；editDialog exchangeScore prop 拼成 porp。
- **格式校验缺失**：账号编辑手机号/邮箱排除在 el-form rules 外仅提交时 JS 兜底、无即时反馈；商户名称无校验空名可存；收银台启停无二次确认；店铺模板"生效"无二次确认；门店电话/userPin 无格式校验。
- **时间窗**：活动新版延期无 start<end 显式兜底全靠 picker；每日可兑时间段不校验⊆活动可兑窗；补库存任务时间无过去时间禁用、无落在活动窗内校验。

---

## 排除项（避免建议修改无效目标）

- **纯展示页无缺口**：数据中心 12 页（概况/活动/商品/订单/留存/明细/排行）、积分记录、渠道分析、积分概览、用户记录抽屉——只读+导出，无写操作。
- **死代码/未挂载（不修）**：integralCreate.vue、integrationInfo.vue（积分管理模块副本，未 import）、leagueManageAction.vue（空桩）、PayConfig.vue（注释未挂载）、rateManage.vue（未引用）、DPZYGood/DPZYChooseDialog（旧自营版死代码）、channelManage 手动发放死弹窗。
- **iframe 内嵌（责任不在本仓）**：营销中心 sepMarket、青绿积分 sepQinglv、热门商品 hotGoodManage。
- **scoreEmpty 澄清**：不是"积分清零"，是营销引导空态页，无清零功能（纠正了扫描前的臆测）。
