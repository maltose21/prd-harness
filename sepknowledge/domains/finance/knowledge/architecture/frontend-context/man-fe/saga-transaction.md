# man 端 · 积压Saga事务查询（SagaTransaction）页面信息架构

> 新建：2026-12-08；本文件是本次同步**新建页面档案**，不是对既有页面的更新。
> 来源：sep-man-fe origin/release `c8f44d6fa218` 静态源码；master 未变，仍为 `2c817e3ca155`。
> 归属：man 端 = jd-sep **web-man**（直连，不经 BFF；接口前缀 `/api`）[arch:jd-sep]
> 证据状态：仅源码事实；未真实渲染、未生成截图、未调用运行时接口。新页无旧截图，首版真实渲染图⚠️[待补]。

## 页面定位与菜单（F-MAN-01）

- 系统管理新增 `/system/sagaTransaction`「积压Saga事务查询」页面。[from:前端代码 sep-man-fe origin/release @ `4ed9596`,`c34875b` `src/router.tsx:415-423`]
- 列表服务接 `/exchangeOrder/recovery/transactions/page`；单条处理接 `/transaction?txId=...`。[from:前端代码 sep-man-fe origin/release @ `c34875b` `src/services/sagaTransaction.ts:64-75`]

## 查询区、表格与操作（F-MAN-02）

> 综合证据：[from:前端代码 sep-man-fe origin/release @ `c34875b`,`59a1f6a` `src/pages/System/sagaTransaction/index.tsx:78-150,157-235,250-296`]

### 查询区

- 支持兑换单、事务类型、积压时长筛选；事务类型筛选项包含取消兑换、提交兑换、库存同步三种。[from:前端代码 sep-man-fe origin/release @ `c34875b`,`59a1f6a` `src/pages/System/sagaTransaction/index.tsx:78-150`；`src/services/sagaTransaction.ts:47-50`]

### 表格与分页

- 展示事务、兑换单、状态、模式、分片、时间、重试次数。[from:前端代码 sep-man-fe origin/release @ `c34875b`,`59a1f6a` `src/pages/System/sagaTransaction/index.tsx:157-235`]
- 使用游标翻页，仅提供下一页，不提供上一页或跳页。[from:前端代码 sep-man-fe origin/release @ `c34875b`,`59a1f6a` `src/pages/System/sagaTransaction/index.tsx:157-235`]

### 单条处理

- 单条「处理」需二次确认，完成后刷新列表。[from:前端代码 sep-man-fe origin/release @ `c34875b`,`59a1f6a` `src/pages/System/sagaTransaction/index.tsx:250-296`]

## 后端覆盖边界与待裁决

- 前端有三种事务类型筛选不等于三种都可恢复。fin-point-mall 当前只实现 cancel_exchange 的恢复处理器，且仅取消中、CancelRightsAction、JD_PAY_COUPON(28) 的组合会把订单直接改为兑换成功、Saga 改成功终态；其他类型/节点/商品跳过。[from:代码 fin-point-mall @ `bd614efd2`,`070572277` `JdPayCouponWareTypeRecoveryStrategy.java:51-84`]
- 取消中转成功的适用前提、是否必须核验权益未取消，以及提交/库存同步仅可查询是本期范围还是待补能力，均登记 `_meta/conflicts.md` PM-01，未裁决。
- 页面操作存在不代表 DongJob、DUCC、线上调度或权限配置已生效；本轮未读取这些外部配置。

## 后端能力关联

| 页面操作 | 接口 | 说明 |
|---------|------|------|
| 查询积压事务 | `/exchangeOrder/recovery/transactions/page` | 游标查询；实际数据与运行时权限未验证 |
| 单条处理 | `/transaction?txId=...` | 二次确认后处理并刷新；后端覆盖范围受 PM-01 约束 |
