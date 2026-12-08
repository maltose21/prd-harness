# PRD-2026-003 会话交接（活动商品追加库存任务批量设置）

> 生成：2026-07-21。原会话因多次中断，新开会话继承本文件即可续做。
> 需求一句话：活动商品"追加库存任务"从手动逐个建 → 批量设置（选日期范围×每日时刻×多商品×每日追加量），降人力。

## 一、当前进度：PRD + 原型基本完成，待 PM 终审

| 阶段 | 状态 | 产物 |
|------|------|------|
| extract 提取（3轮收敛）| ✅ | `docs/prd/PRD-2026-003/extract/v1,v2,v3.md` + `answers.md` |
| draft PRD（v1→v2，含代码仲裁纠错）| ✅ | `draft/v1.md v1.reasoning.md v2.md v2.reasoning.md` + `review-report-v1,v2.md` |
| deliver 交付版 | ✅ | `deliver/final.md`（已嵌 6 张真实渲染截图 §3A）|
| 原型（真实渲染）| ✅ | `docs/prototypes/PRD-2026-003/real-0[1-6]-*.png` + 手写版 `batch-stock-task.html`（旧，已被真图取代）|

## 二、需求最终形态（PM 三轮决策已定）

三个功能点：
1. **批量创建**：日期范围×每日时刻×多商品×每日追加量 → 展开 N 条任务。规则：跳过失败项(P2)、截断活动窗交集(P3)、最早次日生效(N2)、限单次展开≤2000条(N3)。
2. **批次管理（查看+撤销）**：撤销=作废任务、**不回滚库存**(N1)。
3. **任务执行日志**（PM 加）：看每条任务实际执行结果+实际补入量。

**执行侧削峰/漏执行本期不改**(N4)，仅标已知风险+建议监控告警。

## 三、关键代码事实（jd-sep origin/release，已实锤，PRD 依据）

功能整体在 **jd-sep 老架构**（非 fin-point-mall，纠正了旧 PRD-2026-002 的架构误判）：
- 表 `se_activity_supplement_record`；创建入口 `jd-sep-web-shop ActivityWareController /inventory/job/addJob`（现单条）；XXL-JOB 定时扫描执行。
- **两处经三方 agent 仲裁纠正的硬伤**（初版调研读错、Reviewer 对）：
  1. 现状"防重"是 60s 防连点令牌，**不防(商品×时刻)重复** → PRD 写"需新增去重"。
  2. 数量**有截断**：创建侧 0<N≤99999999，执行侧 `buildIsStock` 按可用量 `min(N,可用)` 截断+零库存拦截 → PRD 写"实际补入=min(设定,可用)"。
- 执行侧"精确匹配到期分钟+串行无限流+错过不补捞" = 漏执行风险，批量会放大。
- 青绿店铺/父子活动/业务组差异等校验**只在"立即加库存"兄弟入口、不在本定时任务路径** → PRD 标"需研发确认对齐"，勿当现状已拦。

## 四、原型真实渲染方法（关键，避免重踩坑）

**白屏根因（花了8轮才定位，务必记住）**：`fed.shop-brand` 的 `vue.config.js` 里 `publicPath: '/sep/'`，所以正确访问 URL 是 `http://localhost:8099/sep/#/activity`，**根路径 `/` 访问会白屏**（chunk 挂在 /sep/ 下加载不到）。

跑真实渲染的完整步骤：
1. `cd ~/jd-repos/fed.shop-brand`，改 `vue.config.js`：`devServer.host:'0.0.0.0'`、`https:false`、`port:8099`，加 `lintOnSave:false`（否则 prettier 警告当编译错误阻断）。
2. 起服务：`node node_modules/@vue/cli-service/bin/vue-cli-service.js serve --host 0.0.0.0`（默认 node v25 可用）。`lsof -iTCP:8099 -sTCP:LISTEN` 确认真 listen。
3. playwright（`~/.npm-global`）截图：**URL 必须带 `/sep/`**；拦截 XHR/fetch 返回 `{errCode:0,success:true,data}`，静态资源放行；mock `allBusTypesByUser`→`{businessTypesMap:{99:'京东健康'}}`、`loadMetadata`→枚举、`listUnFinishActivityWare`→`{totalCount,activityWares}`、`inventoryJobList`→`{isStock,inventoryJobResults,totalCount}`。
4. 用 JS `evaluate` 点按钮绕过弹窗遮挡（playwright click 会被 el-dialog__wrapper 拦）。
5. 批量控件是**改真实 `GoodTable.vue` 源码**（加批量按钮+批量弹窗），热更新后截图，**截完 `git checkout` 还原**（已还原）。
6. 组件位置：`src/views/sepActivityManage/components/GoodTable.vue`（活动商品表格）+ `StockTaskSetting.vue`（设置库存任务弹窗）。

截图脚本残留在 `/tmp/flow5.cjs`（批量入口+弹窗）、`/tmp/flow4.cjs`(现状4图)，可复用。

## 五、待办（新会话可继续）

1. **PM 终审 deliver/final.md** —— 尤其 §3A 图文、§6 待产研的执行侧风险、§7 的 12 条待确认。
2. **两个范围决策待 PM 拍**（Reviewer 提出，不阻塞）：①执行日志(3.3)独立页 vs 并入批次列表；②执行日志若需研发补记"实际补入量"则触底层、可能单独走 /design。
3. 终版确认后 **`/harvest` 采集知识**：①"追加库存任务"能力此前未在 ware-stock 模块知识记录；②"现状防重仅60s防连点"+"执行侧精确匹配不补捞"两个存量坑入 common-risks。
4. 原型交互如需调整：真图重截走第四节方法；手写版 HTML 已过时勿用。

## 六、PM 协作要点（本轮学到）

- **UX 决策自己拍，别做成选择题问 PM**（已存记忆 feedback-ux-decisions-not-questions）：页面组织/布局/交互细节是产品设计该扛的，按"体验+功能"定；入口挂哪先查现状代码顺着做。
- PM 要"基于真实页面改"，手抄样式不行 —— 必须走真实渲染。
