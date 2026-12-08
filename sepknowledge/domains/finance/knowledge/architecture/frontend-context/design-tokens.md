# 前端设计规范（design tokens）

> 2026-07-15 建立 · 来源：shop 端 `fed.shop-brand` SCSS 变量 + C 端 `jdreact-jsbundle-JDReactSEP` StyleSheet 提取
> 用途：原型生成的视觉基座，引入即"像京东积分商城真实界面"。每个值标来源，不编造。
> 本地路径：`~/jd-repos/fed.shop-brand`、`~/jd-repos/jdreact-jsbundle-JDReactSEP`

---

## 1. shop 端（商家后台）— Vue2 + Element UI

> 来源文件：`src/styles/variables/index.scss`、`element-variables.scss`、`app.scss`
> 整体观感：PC 后台管理系统，Element UI 风格，左侧导航 + 右侧内容区，最小宽度 1000px。

### 1.1 主色

| token | 值 | 用途 | 来源 |
|-------|----|----|------|
| 品牌红 | `#F0250B` | 强调/警示/主品牌色（`$baseColor`）| `variables/index.scss` |
| Element 主蓝 | `#35a7ff` | 按钮/链接/表单聚焦主色（`$--color-primary`、`$btnColor`）| `element-variables.scss` |
| 黄色 | `#F79A2B` | 提示/次要强调（`$colorYellow`）| `variables/index.scss` |
| 绿色 | `#5FAF02` | 成功/正向状态（`$colorGreen`）| `variables/index.scss` |

> ⚠️ 主色双轨：品牌层用红 `#F0250B`，交互控件（按钮/表单）用 Element 蓝 `#35a7ff`。原型按钮默认走蓝，品牌标识/警示走红。

### 1.2 中性色（灰阶）

| token | 值 | 典型用途 | 来源 |
|-------|----|--------|------|
| 主文字 | `#333333` (`$color33`) | 正文/表格内容 | variables |
| 次文字 | `#666666` (`$color66`) | 辅助说明 | variables |
| 占位/禁用 | `#999999` (`$color99`) | placeholder | variables |
| 浅边框 | `#cccccc`/`#e3e3e3` (`$colorCC`/`$borderColor`) | 分割线/边框 | variables |
| 输入框边框 | `#DCDFE6` (`$inputColor`) | 表单控件边框 | variables |
| 页面背景 | `#F0F2F5` (`$bgColor`) | 内容区大背景 | variables |
| App 背景 | `rgba(248,248,248,1)` | #app 根背景 | app.scss |
| 浅灰底 | `#f5f5f5` (`$colorF5`) | 表头/卡片浅底 | variables |

### 1.3 字号

| token | 值 | 来源 |
|-------|----|----|
| 小 | `12px` / `13px` | variables（`$fontSize12/13`）；表单 label 实际用 12px（goodsManage.scss）|
| 正文 | `14px` / `15px` | variables |
| 中标题 | `16px` / `18px` | variables |
| 大标题 | `20px` | variables；shop 顶栏标题 20px 加粗（app.scss）|
| 字体族 | 中文实际渲染 **`PingFangSC-Regular`**（body 基础，base.scss）；`#app` 声明 `"Avenir",Helvetica,Arial` 作为西文兜底 | base.scss / app.scss |

> ⚠️ 原型字体应以 `PingFangSC-Regular`（苹方）为主，Avenir 是西文兜底。早期误记为 Avenir 主字体，已按 base.scss 订正。

### 1.4 间距 / 圆角 / 关键实测值

| token | 值 | 来源 |
|-------|----|----|
| 间距梯度 | `10 / 20 / 30 / 40 / 50 px`（`$px10~50`）| variables |
| 内容区 padding | `30px`（`.goods-manage-contain` 等统一 `$px30`）| common.scss |
| 查询表单项 content 宽 | `224px` | goodsManage.scss |
| 新建按钮宽 | `120px`；下拉 min-width `150px` | goodsManage.scss |
| 表格区 margin | `10px 0 30px 0` | goodsManage.scss |
| Tab 圆角 | `4px 4px 0 0` | app.scss |
| popover 圆角 | `20px`（`.intro`）| element-variables.scss |
| App 根背景 | `rgba(248,248,248,1)` | app.scss（非 `#F0F2F5`，后者是 variables 里 `$bgColor` 备用值）|
| 顶栏 | 底 `#f5f7fa`、字 `#464c5b`、头像 40px 圆 | app.scss shop-app_header |

### 1.5 组件风格（Element UI 既定 + 项目覆盖）

- **导航**：`el-tabs` **左置**（`is-left`，border-card 去边框去阴影），tab 项圆角 `4px 4px 0 0`、左对齐。非独立侧边栏组件。
- 表单：label 右对齐、`label-width:90px`、inline 布局，label 字号 12px，控件 placeholder "请输入"/"请选择"。
- 按钮：主操作 `type="primary"`（蓝底 `#35a7ff`）；行内操作 `type="text"`（蓝字无底）；**上下架 `.btn-warning` = 纯红 `color:red`**（非橙）。
- 表格：`el-table` 居中对齐，项目覆盖表头 `.brand-shop-table-header`（表头字 `#7C8394`、底 `#F2F4F9`、字号 12px、cell padding `6px 0`、边框 `#DBDEE7`），右侧操作列 `fixed="right"`，表头字段可带 `el-tooltip` 问号。
- 分页：`el-pagination background` 右对齐，布局 `total,sizes,prev,pager,next,jumper`，页容 `[10,20,30,50]`。

---

## 2. C 端（用户侧）— React Native / JDReact

> 来源：`jsbundles/JDReactSEP/pages/*/index.js` 内 `StyleSheet.create`（30 处）。值零散、逐页面提取。
> ⚠️ C 端本地跑不起来（依赖京东私有包 @jdreact/@ares），只静态扒样式，运行时动态数据/接口返回标 ⚠️[待补]。
> 整体观感：移动端 H5/RN 页面，卡片流 + 底部操作栏。

### 2.1 已提取的真实值（商品详情 ProductDetail）

| token | 值 | 来源 |
|-------|----|----|
| 小字号 | `fontSize: 13` | ProductDetail/index.js |
| 卡片圆角 | `borderRadius: 6` | ProductDetail/index.js |
| 蒙层 | `backgroundColor: 'rgba(0,0,0,0.55)'` | ProductDetail/index.js |

> ⚠️[待补] C 端主色、完整字号梯度、间距体系需逐页面扒 StyleSheet（Phase 2）。当前仅商品详情样本。

---

## 3. 使用约定

- 原型生成时 `/prototype` skill 引入本文件作为视觉基座。
- shop 端原型 → 用 §1（PC 后台，Element 风格）。
- C 端原型 → 用 §2（移动端卡片流），未补齐的值用 §1 通用灰阶兜底并标注。
- 新增页面若发现新 token，回填本文件并标来源。
