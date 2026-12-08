# PRD-2026-022 原型说明

> PLUS 生活服务包 · 异业兑换新增商品模式「京东pin-openId」
> 渲染路径：**A 真实渲染**（起 fed.shop-brand dev server + playwright 截图）
> 日期：2026-09-13

## 产物清单（每张 png 均有同名 html 存证）

| 帧 | 文件 | 内容 | 对应 7 必需帧 |
|----|------|------|--------------|
| 帧1 | frame-01-form.png/.html | 「新增PLUS异业」表单全貌（真实入口页）| 入口发起帧 |
| 帧2 | frame-02-dropdown.png/.html | 商品模式下拉展开，3 项：京东pin-京东pin / 京东pin-手机号 / **京东pin-openId**（新增）| 填写/选择帧 |
| 帧3 | frame-03-selected.png/.html | 选中「京东pin-openId」后商品模式框回显 | 结果/回显帧 |

## 真实性说明

- **真实渲染**：页面基于 `~/jd-repos/fed.shop-brand` 真实前端仓 dev server 渲染（路由 `/createCustomGoods?exchangeWareType=29`），表单字段/组件/样式/左侧菜单均为真实 Element UI 渲染，非手写。html 存证含真实 `el-form`/`el-select`/`el-upload` 组件（可 grep）。
- **新增选项来源**：「京东pin-openId」为本需求新增项。真实前端源码 `plusCooperatorSkuTypeOptions` 当前 2 项（京东pin-京东pin=2 / 京东pin-手机号=7），本原型通过页面注入追加 `{label:'京东pin-openId', value:6}`（对应后端已存在的枚举 code=6），模拟新增后的效果。
- **单条限制**：本页为写操作类（新增商品），但属"表单配置"非"批量/状态流转"，核心交互=选项选择，无删除/撤销二次确认、无批量成功N失败M、无状态机——故不强出二次确认帧/异常态帧（真实组件此配置项仅必填校验）。
- **⚠️ 已知非真实点**：
  - 标题「新增PLUS异业」经注入修正（真实渲染因 metaData 接口未 mock 显示"新增undefined"，注入替换为真实标题）。
  - 左侧菜单少「积分首页/用户记录」两项（权限接口失败所致），不影响本需求配置项展示。
  - 表单数据为空态（未填），本需求关注点是"商品模式下拉多一个选项"，空态足以呈现。

## 交付引用

deliver §3A 交互与页面章节引用 frame-01/02/03，重点是帧2的下拉三项 + 帧3的选中回显。
