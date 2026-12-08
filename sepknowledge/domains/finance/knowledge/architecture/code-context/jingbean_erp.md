# jingbean_erp 代码知识索引（京豆豆池 ERP · 业务账户/豆池数据契约）

> 新建：2026-12-08；本文件是本次 sync-core **新建档案**，不是对既有 code-context 条目的更新。
> 本地路径：`~/jd-repos/jingbean_erp`；基线：origin/master = origin/release = `518a08920bef`（旧基线 `824a3f772db6`）。
> 系统归属标记：[arch:jingbean_erp]（京豆豆池 ERP）。本档仅登记本次已核验代码事实，不从 manifest 或仓库名推断部署、组织归属或线上生效状态。

## 一句话定位

本仓向 jifen-soa、newadmin.jpos、newsoa.jpos 等提供京豆业务账户/豆池相关契约与数据写入能力；本次代码增量可确认 `businessaccounts` 的一到三级部门串 ErpDept 已进入创建/修改链路。除下述事实外，本仓完整能力面仍待后续按 release 双基线展开。[from:代码 jingbean_erp @ `518a08920bef`]

## 2026-12-08 sync-core 增量（824a3f772db6→518a08920bef）

### B-ERP-01 · 豆池数据模型与 ErpDept 写链路

- `ModifyBusinessAccountsReq` 新增 erpDept；创建 businessaccounts 时插入 ErpDept，修改时按非空更新，service 全链路透传。[from:代码 jingbean_erp @ `d59bed7`,`c9294fa`,`518a089` `jingbeanErp-export/src/main/java/com/jd/jingbeanErp/export/vo/ModifyBusinessAccountsReq.java:64-68,149-154`；`jingBeanErp-service/src/main/java/com/jd/jingBeanErp/service/impl/JingbeanManagerServiceImpl.java:432-440`；`jingBeanErp-dao/src/main/resources/sqlmap/mysql/BusinessAccount.xml:174-178,232-234`]
- 上游对应关系：jifen-soa 创建豆池时构造并按 50 字规则降级 ErpDept，见 `jifen-soa.md` B-JF-04；newadmin 修改活动申请人时同步主池及营销豆关联副池，见下条。[from:代码 jifen-soa @ `badbb407`,`34af6368` `jifen-soa-service/src/main/java/com/jd/jpos/service/common/jingbean/jsf/impl/JingBeanPoolJsfRPCImpl.java:48,120-145,225-254`]

### B-NA-10 · newadmin 活动负责人同步的下游契约指针

- newadmin 将申请人、一二级部门及 ErpDept 同步到主池与营销豆关联副池；ErpDept 按三级拼接、50 字降级，任一财务池更新失败触发重试拉平。本档只登记其落到 jingbean_erp 契约的对应关系，上游完整规则见 `newadmin.jpos.md` B-NA-10。[from:代码 newadmin.jpos @ `31f1b6f1`,`6efcde7e` `jpos-admin-service/src/main/java/com/jd/jpos/service/admin/activity/impl/ActivityServiceImpl.java:907-997,1024-1041`]

## 边界与待补

- ⚠️[待补] 本档未对 jingbean_erp 全仓重新建档式扫描；部署单元、完整数据模型、线上 JSF 注册与实际权限均未核验。
- ⚠️[待补] 静态代码中的 ErpDept 创建/修改链路不证明线上版本、DUCC、调度或权限已生效。
- 下游豆池延期审批执行见 `newsoa.jpos.md` B-NS-04；该指针只说明调用关系，不扩展本仓未核验实现。
