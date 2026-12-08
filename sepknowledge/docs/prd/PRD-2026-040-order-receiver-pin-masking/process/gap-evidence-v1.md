# gap 证据链 v1（raw codegraph 证据，不进 extract/draft 正文）

> 代码事实以 `~/jd-repos/<repo>` 的 `origin/release` 分支为准。前端 fed.shop-brand 仅 master 分支（无 release），按 master 取证。

## 架构定位证据

- 需求落在 **shop 端（商家后台）**，不是 man 端（运营后台）。
  - 前端页面 `fed.shop-brand/src/views/sepExchangeManage/exchangeManage/index.vue`：el-tabs 两个 tab——`label="订单管理" name="baseOrder"` → `BaseOrder` 组件；`label="兑换优惠价订单" name="mixedOrder"`（`businessInfo.menuList.includes('dp-order')` 时显示）→ `MixedOrder` 组件。
  - 菜单名常量：`jd-sep-domain/.../domain/constant/Constants.java:310` `PAY_AND_SCORE_ACTIVITY_MENU_NAME = "dp-activity"`；`:315` `PAY_AND_SCORE_EXCHANGE_MENU_NAME = "dp-order"`。
  - 后端：`jd-sep-web-shop/.../controller/gw/ExchangeController.java` `@RequestMapping("/api/exchange")`——shop 端兑换/订单接口。
  - 对照：man 端 `jd-sep-web-man/.../ExchangeCenterController.java` 的 `searchList` 已**功能下线**（方法体整段注释，注释明言"此man端订单列表功能本身没有人使用，故直接功能下线"），与本需求无关。

## GE-1-1 列表 pin 展示现状（订单管理 tab + 兑换优惠价订单 tab）

- 前端 `fed.shop-brand/src/views/sepExchangeManage/components/BaseOrder/index.vue:306-310`：
  ```
  <el-table-column label="用户ID" align="center">
    <template slot-scope="scope">{{ scope.row.userPin | encryptUserPin }}</template>
  </el-table-column>
  ```
- 前端 `fed.shop-brand/src/views/sepExchangeManage/components/MixedOrder/index.vue:188-192`：同结构，`userPin | encryptUserPin`。
- 过滤器 `fed.shop-brand/src/filters/index.js:4-8`：
  ```js
  export function encryptUserPin(value) {
    if (!value) return
    return '****' + value.slice(-2)
  }
  ```
- 结论：列表"用户ID"列现状是**脱敏显示（`****`+后2位）**，不是明文，也不是完全隐藏。

## GE-1-2 详情页 pin 展示现状

- 兑换优惠价订单详情 `fed.shop-brand/src/views/sepDiscountedPrice/orderDetail/index.vue:79-82`：
  ```
  <span>用户ID：</span>
  <p>{{ exchangeInfo.userPin | encryptUserPin }}</p>
  ```
  → userPin 脱敏显示，**无小眼睛**。
- 普通订单详情 `fed.shop-brand/src/views/sepExchangeManage/exchangeDetail/index.vue:84-86`：同样 `userPin | encryptUserPin`，无小眼睛。
- 详情接口后端 `jd-sep-web-shop/.../ExchangeController.java:78-92`：`/detail/{id}/{businessType}` → `sepShopExchangeService.queryExchangeDetail`。

## GE-1-3 详情页"小眼睛"现成机制（联系方式/地址已有，可参照）

- 兑换优惠价订单详情 `orderDetail/index.vue` 的"发货信息"块：
  - `联系方式` 与 `地址` 字段旁各有一组 svg 小眼睛图标（`el-icon-view none-btn`），`v-if="!hardenPlain"` 显示"睁眼"、`v-else` 显示"闭眼"，`@click="showData"`。
  - `showData()`：`this.hardenPlain = !this.hardenPlain; this.getExchangeDetailInfo()`。
  - `getExchangeDetailInfo()` 调 `getExchangeDetail(id, businessType, hardenPlain)`。
- 前端 api `fed.shop-brand/src/api/index.js:217-223`：
  ```js
  export const getExchangeDetail = (id, businessType, hardenPlain) => {
    const headers = { 'datasec-harden-plain': hardenPlain || false }
    return http.get(`exchange/detail/${id}/${businessType}`, { headers })
  }
  ```
- 结论：`datasec-harden-plain` 是**数据安全网关**的明文/脱敏切换 header（`datasec-harden-plain` 仅出现在前端，jd-sep 后端代码无此字样，说明脱敏发生在网关层而非应用代码）。现状该机制已用于"联系方式/地址"的明文切换，但**未用于"用户ID/pin"**。

## GE-1-4 导出现状与"兑换中"状态

- 前端导出（订单管理 tab）`BaseOrder/index.vue`：
  - `downloadDetailFile()`：先 `checkDownloadExchange(params)`（params = searchForm + `pageSize:5000, page:1`），通过后 `downLoadByUrl(exchange/downloadDetailFile?id=...&status=...&userPin=...&...&businessType=...)`，**status 直接取自搜索表单**（可空=全部）。
  - 兑换优惠价订单 tab `MixedOrder/index.vue` 的 `downloadDetailFile()` 同样逻辑，另带 `payAndScore: true`。
- 后端导出限制 `jd-sep-web-shop/.../service/exchangeFile/impl/DownloadExchangeListServiceImpl.java`：
  - `checkDownloadLimit`（:299）：`param.setPage(1); param.setPageSize(1)` 后查 `sepShopExchangeService.queryExchangeList(protocol, param)`，仅校验 10 分钟间隔 key（`lifeCacheNoExceptionUtil.exists(key)`），**不校验订单状态**。
  - `exportFile`（:70）：按 `ExchangeQueryListParam param`（含 status，可空）查询并导出。
- 结论：现状导出**没有"只能导出兑换中"的限制**，导出范围=当前筛选条件（status 可空=全部状态）。

## GE-1-5 兑换单状态枚举（"兑换中"取值）

- `jd-sep-domain/.../domain/enums/ProduceStatusEnum.java`：
  - `WAIT_PRODUCE(1, "兑换中", "兑换中")` ← 兑换中 = status=1
  - `PRODUCE_SUCCESS(2, "兑换成功")` / `PRODUCE_FAILED(3, "兑换失败")` / `HAS_ROLL_BACK(4, "兑换失败,库存已回滚")` / `CANNEL_PROCESSING(5, "取消中")` / `HAS_CANNEL(6, "已取消")` / `WAIT_PAY(7, "待支付")` / `WRITE_OFF_EXPIRE(8, "兑换完成-核销过期")` / `SHIPPED(9, "已发货")`
- 结论："兑换中" = status=1（WAIT_PRODUCE）。

## GE-1-6 导出 Excel 字段（确认导出是否含 pin）

- `jd-sep-web-shop/.../util/WriteExcelUtil.java` 的 `getExchangeHeadList`（:337-365 附近）：表头含"订单编号 / 收货手机号 / 收货地址 / 姓名 / 订单状态"等，另有"收件人姓名 / 收件人电话 / 详细地址"（另一导出场景）。
- 结论：导出 Excel **不含"用户ID/pin"字段**，只含收货人信息。需求 4 的"导出限制"是**限制导出范围（只能兑换中）**，不是"导出文件里隐藏 pin"。

## 需求成立性四问取证（Step 0.5）

| # | 问 | 取证结论 |
|---|----|---------|
| 1 | 该能力是否已有现成接口（含其他端在用） | 列表 `/exchange/list`、详情 `/exchange/detail`、导出 `/exchange/checkDownloadExchange` + `/exchange/downloadDetailFile` 均现成在用；详情明文/脱敏切换机制（datasec header）已在"联系方式/地址"字段运行 |
| 2 | 调用方能否直连不经本方 | 调用方就是 shop 端页面自身（商家后台），页面与接口均归 jd-sep shop 端，不存在"别人直连绕过本方" |
| 3 | 零引用是否等于必须新接 | 不适用——这些能力已在用，不是零引用 |
| 4 | 页面侧归谁 | 页面归 shop 端（fed.shop-brand，jd-sep 商家后台部署单元），归本方 |

> 结论：需求成立，本方（jd-sep shop 端）负责，非"本方不做"。
