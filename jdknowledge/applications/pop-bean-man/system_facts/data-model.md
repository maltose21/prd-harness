# pop-bean-man data-model

> 业务语义摘录，不写建表 DDL。

## 关键数据对象

- BeanAccessApplicationDO：接口接入申请。
- BeanOperateRecordDO/BeanSendDetailDO：后台可查的操作和发放明细。
- BeanLockSrcType：渠道/来源配置。

## 状态/枚举

- [E001]BeanApiLockType：接口锁定类型 (last_verified:2026-11-02)。
- [E002]BeanLockSrcType/[E003]BeanSrcType：渠道与来源类型 (last_verified:2026-11-02)。
- [E004]BeanLogType：后台操作日志类型 (last_verified:2026-11-02)。

## [TRD-批次4-pop-bean-man]

- TRD-2025-其他-pop切ducc数据事实：管理端配置页面需要展示DUCC namespace/resource与dbconfig对照，不把配置值写死在页面。
- TRD-2025-其他-pop大表治理数据事实：计划、流水、ES统计和DB统计是不同数据视角，管理端筛选条件需保持一致。
- TRD-2025-其他-pop监控治理数据事实：MQ、限流、接口应用和操作记录对应管理端独立菜单/控制器。
- TRD-2026-H2-14数据事实：用户中心下线不新增POP管理端实体，主要是依赖清单和治理状态信息。
- TRD-批次4数据事实：管理端系统事实不写核心资金表结构，资金表以pop-bean核心事实为准。
