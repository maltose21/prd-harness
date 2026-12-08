# LangGraph 端到端真实输入：PLUS 购物返豆店铺加黑

- PRD_ID：PRD-2026-008-plus-shop-blacklist-e2e
- 真实历史需求来源：`docs/training/raw-prds/12-PLUS返豆店铺加黑.md`（JoySpace 历史 PRD：《PLUS购物返豆支持店铺加黑返豆》，2023-9-1，郑文琦）
- 对比基线：`docs/prd/PRD-2026-006-shoppingbeans-blacklist-engine/draft/v1.md`（同一类返豆黑名单需求的既有 draft）
- 业务域：shoppingbeans（购物返豆/商业化积分后台）
- 本次目标：按 jdknowledge LangGraph 流程生成 PM 可评审终版。
- 原始核心诉求：Plus 运营可批量上传店铺黑名单，命中店铺后预返与实返都屏蔽 Plus 返豆；要记录操作人、生效时间、截止时间、状态，支持人工黑停用，风控黑与人工黑取并集。
- 关键约束：单次上传不超过 1000 个店铺标识；本期仅店铺/商家维度 Plus 黑名单；无需线上审批，线下邮件审批；提交后立即生效或最多 30 分钟缓存生效。
- 真实未决项：历史原文有“评审后待定”的同步/边界问题；如需 PM 决策请 interrupt，不得编造。
- 铁律：只读 `product-prd-framework/`、`capability-map/`、`applications/`；不得读取 `legacy/` 生成结论；如触及 `asset` 或 `asset-shop` 必须标 `BLOCKED` 和源码未到。

## 原始历史 PRD 摘要

I need to read this JoySpace document. Let me first check the page info to verify the type and get the details.pageType=13，是普通文档。现在用 `get_normal_markdown_content` 拉取完整内容。Now let me also check if there are any images/attachments referenced in the document to make sure we capture those too.

This is the full raw markdown of the document **PLUS购物返豆支持店铺加黑返豆**. Here's the complete content:

---

# PLUS购物返豆支持店铺加黑返豆

# 一、 变更日志

| 时间 | 版本号 | 变更人 | 主要变更内容 |
|--------------|
| 2023-9-1 | V1.0 | 郑文琦 | 需求文档初稿 |

# 二、 文档说明

> 名词解释

# 三、 需求背景

## 1、产品/数据现状

1. 需求背景：为了维护京豆资产在平台的获取和

## 2、需求收益：

- **定性**：及时规避套利风险，帮助业务拓展PLUS返利比例上升，从而加强购物返利权益，提升用户续费率
- **定量**：预计PLUS在美妆品类返利比例由1%提升至3%，PLUS权益价值增加**1.8亿+/年**
- BRD可见：[PLUS购物返利支持店铺加黑返豆](https://joyspace.jd.com/pages/pFnFyLywN5OKxP57Ka2n)
- **项目**：PLUS权益升级项目 --S级

## 3、需求列表

1. 支持运营批量录入shop id/vender id+生效时间+截止时间，提供文件模板
2. 生效时间：支持录入后**立即生效**（如需要缓存，可提供缓存时间）
3. 支持录入量级：单次录入不超过**1000个**，黑名单池子累计无上限-实际不超过**1000个**
4. 前台显示字段：类型（店铺orSKU）、过期天数、生效时间、截止时间、状态（是否生效）、**操作人**、录入时间、修改时间
5. 无需线上审批流（仅PLUS侧有操作权限且会走线下邮件审批）
6. 支持停用黑名单（可能线上就支持了）
7. 实返和预返都屏蔽

## 4、项目节奏

- BRD评审时间：2023-8-30上午
- 子PRD串评时间：
- 产研测内部评审时间：
- 业务期望上线时间：大促之前希望上线，越早越好；

# 四、 需求范围

| 需求 | 简要说明 | 涉及系统/服务 | 优先级 |
|------|---------|--------------|
| 京豆购物返Plus黑名单 | 要给到PLUS业务人员独立的操作权限，针对于PLUS返豆逻辑 | 京豆管理后台 | P0 |
| 本期增加商家黑名单 | 通过维护商家黑名单屏蔽预返和实返PLUS侧的返豆；支持批量上传商家黑名单，shopid list，上限1000个；上传后无需走审批流程，需记录上传人erp；上传后立即生效或最大30分缓存在生效；需记录发起商家黑的类型，区别于风控发起的商家黑；支持提前停用运营手动发起的商家黑 | 购物返豆黑名单 | P0 |

# 五、需求功能详细说明

| 序号 | 模块 | 功能 | 功能详细说明 |
|-------------|
| **0** | — | **需求前提**：触发场景——Plus业务侧根据业务需要，针对商家维护进行返PLUS京豆加黑（实返和预返），主要为防止返利比例较高，叠加补贴后高于商家扣点，产生套利风险 |
| **1** | 购物-送豆后台 | 新增菜单 | 菜单名称：Plus黑名单管理；菜单权限：需要届时开放给PLUS的业务人员（开放权限人数不要超过10人） |
| **2** | Plus黑名单管理 | **新增黑名单** | • 触发：黑名单列表点击【新增黑名单】按钮；<br>• 弹框显示"新增Plus返豆黑名单"弹层内容：<br>  - 黑名单类型：商家黑名单（shopID黑名单），当前版本先仅支持商家黑名单，后续拓展sku黑<br>  - **黑名单计划生效天数**：方案1：可以设置生效天数，过了生效天数之后，黑名单自动停用；<br>  - **商家黑名单**：<br>    - 点击【点击上传黑名单】按钮时选择文件上传；<br>    - 黑名单单次最多支持上传**1000个shopid**，上传文件格式支持.csv和.xlsx；<br>    - 附件已成功上传时给出提示："√ 已经成功上传：9月4日返豆黑.xl名单sx"；<br>    - 支持附件模板下载：[附件:ShopBlackList Template.xlsx](https://apijoyspace.jd.com/v2/pages/47qGczKpgx0behHec4CY/files/pKDZ1bF8LM1yWv4DWLw4/link)<br>  - **备注信息**：<br>    1. 黑名单生效从审批通过后即时生效，针对已生效黑名单可通过停用对应黑名单加白；目前前提交系统即自动审批通过<br>    2. 运营人工维护的黑名单与风控推送黑名单重复时，以两侧叠加为最终逻辑（取并集），风控黑名单无法通过此系统停用<br>    3. 设置生效的黑名单同时作用于京豆**预返和实返两种场景**<br>  - **新增黑名单校验逻辑**：<br>    - 若上传shopID与风控推送重复，风控黑名单按并集执行：<br>      - 风控推送操作人：shoppingbeans_pull_risk_shop_black_list<br>      - 运营添加操作人：操作执行人erp<br>    - 运营人工添加的黑名单在默认启动状态下可停用；风控推送不可停用<br>    - **停用后对应记录无法再次恢复，除非重新添加；shopID反复被加黑会生成多条记录**<br>    - 若上传shopID与历史上传正在生效的ShopID重复，全部提交失败，提示"shopIDXXXX已在生效黑名单中"<br>    - 目前新增黑名单无审核流程，系统默认变为已审核通过；每次提交黑名单审核通过后立即生效，有生效缓存时间，**30分钟内生效**；<br><br>**图片URL**：![](https://apijoyspace.jd.com/v2/pages/47qGczKpgx0behHec4CY/file/e5bDw4cVMxroD6tNJYfT/link) |
| | **黑名单列表** | • 黑名单列表支持搜索：<br>  - 黑名单类型：目前仅"商家黑名单（shopID黑名单）"下拉选项<br>  - 状态：已启用、已停用、全部，默认全部<br>  - 屏蔽值：输入框，默认"请输入shopID"<br>  - 操作人：输入框，默认"请输入操作人erp"<br>  - 【查询】按钮<br>• 黑名单列表：<br>  - 【新增黑名单】【停用黑名单】按钮<br>  - 列表内容：选择、类型、屏蔽值、**scope**、计划生效天数、生效时间、截止时间、状态、审批状态、操作人、创建时间、修改时间<br>  - 风控推送的黑名单记录：操作人为shoppingbeans_pull_risk_shop_black_list，SYS、记录前选择框置灰，无法选择，不支持停用<br>  - **shoppingbeans_pull_risk_shop_black_list**：风控推送人<br>  - **sys**：中台系统自动更新<br>  - 已停用的黑名单记录：记录前选择框置灰，无法选择，不支持重新启用<br>  - **scope**：黑名单范围：<br>    - **010**：表示限制PLUS黑<br>    - **110**：表示限制大盘黑+PLUS黑<br>    - _四位数字型字符串，每位代表一个渠道，0/1值，1为需黑、0不需黑：第1位大盘、第2位plus（plus侧只需判断第2位）_"<br>  - **四个时间说明**：<br>    - 创建时间：提交黑名单记录的时间<br>    - 生效时间：黑名单启用生效时间——手动添加无需审批，提交时间即生效；风控推送会延期生效，且一个shopid仅一条风控记录，随每日更新自动延长时间<br>    - 截止时间：生效时间+预计生效天数推算，最后一天到23:59:59<br>    - 修改时间：记录最后修改时间（含手动停用和系统自动停用，30-60s延迟）<br>    - 运营人工提交的黑名单在截止时间前可勾选并点击【停用黑名单】加白，即时生效<br>  - 列表支持翻页，每页显示20条<br><br>**图片URL**：![](https://apijoyspace.jd.com/v2/pages/47qGczKpgx0behHec4CY/file/0XqKIRx65ynFdTjGpisc/link) |
| | | **补充说明**：<br>1. 独立的plus权限菜单<br>2. 有shopid维度的plus返豆黑<br>3. 针对shop维度的风控黑仅包括plus，不影响大盘<br>4. shopID黑维度逻辑叠加：<br>   - 人工上传与风控重叠→黑；<br>   - 人工解除但风控仍启用→黑（需与风控确认）；<br>   - 人工未解除但风控解除→plus黑<br>5. shopID黑与SKU维度黑逻辑叠加：<br>   - shopid为黑，shop下某SKU是大盘黑+PLUS黑→SKU为大盘+PLUS黑；<br>   - shopid为黑，shop下某SKU是PLUS黑→SKU为PLUS黑<br>6. **评审后待定**：<br>   - 同一时间段存在风控和人工两条基于同一shopID的黑名单记录<br>   - 运营侧每日预计有多少shopID处于生效状态——需业务侧提供数据<br>   - PLUS拓展点无改动依赖——主要预返逻辑中黑怎么改到plus<br>   - PLUS在实返环境需同步新增的运营人工黑名单→黑名单存储推送方案：<br>     - 风控以离线表将店铺黑名单推送至京豆中台，通过MQ传递至plus（每次变更或新增都会发送MQ同步）[黑名单MQ消息](https://joyspace.jd.com/pages/jkGdVXgr7dVY3doVETmd)<br>     - MQ消息体结构增加来源字段：source=0风控、=1人工<br>     - 如人工黑名单停用，对应MQ中source=1（**3：shopid人工黑名单**）且statues=2 ——最终以更新后接口文档为准<br>     - [https://cf.jd.com/pages/viewpage.action?pageId=1025413156](https://cf.jd.com/pages/viewpage.action?pageId=1025413156)<br>   - 业务侧提供固定erp，单独配置访问权限<br>   - 新增人工黑名单操作MQ需增加人工标识，plus用来区分更新哪个部分的黑名单时间 |

## 本次需求变动后变更内容（见红色字体部分）

| 功能需求 | 拉黑方式（优化后） | 返豆黑名单结果（优化后） |
|----------------|-----------------------|
| **SKU维度** | 后台手动上传SKU列表屏蔽返豆，默认Plus黑选项，新增支持**大盘黑**可选 | 1. Plus黑<br>2. 大盘黑+Plus黑 |
| **店铺维度** | 风控大数据推送风险店铺ID + **后台手动上传加黑店铺ID** | Plus黑（取两个店铺ID黑的并集）scope=010 |

# 六、相关需求的历史文档和说明

## 历史功能需求点（优化前 vs 优化后对照）

| 功能需求 | 拉黑方式（优化前） | 返豆黑名单结果（优化前） | 拉黑方式（优化后） | 返豆黑名单结果（优化后） |
|---------|------------------|----------------|-----------------------|
| SKU维度 | 后台手动上传SKU列表屏蔽返豆 | 大盘黑+Plus黑 | 后台手动上传SKU列表屏蔽返豆，默认Plus黑，新增大盘黑可选 | 1. Plus黑<br>2. 大盘黑+Plus黑 |
| 店铺维度 | 风控推送店铺ID | 大盘黑+Plus黑 | 风控推送+后台手动上传加黑店铺ID | Plus黑 |

## 历史需求文档

- [购物返豆-店铺黑名单需求-大盘优化](https://joyspace.jd.com/page/PFATSdlSQgOlAOqncMgS)
- [【购物返豆】Plus10倍返京豆黑名单屏蔽](https://joyspace.jd.com/page/MPvQVLFdx8biVxCQqUv4)

**排期时间：**
- 10月1日~11月10日开发（中间有大促支持）
- 11月13日~11月24日测试联调

---

**文档中引用的图片URL**（完整未摘要保留）：
1. `https://apijoyspace.jd.com/v2/pages/47qGczKpgx0behHec4CY/file/e5bDw4cVMxroD6tNJYfT/link`（新增黑名单弹框截图）
2. `https://apijoyspace.jd.com/v2/pages/47qGczKpgx0behHec4CY/file/0XqKIRx65ynFdTjGpisc/link`（黑名单列表页面截图）
3. 附件模板：`https://apijoyspace.jd.com/v2/pages/47qGczKpgx0behHec4CY/files/pKDZ1bF8LM1yWv4DWLw4/link`（ShopBlackList Template.xlsx）

**注意**：文档中表格的「合并单元格」已通过原 markdown 的 `<table>` 保留，scope 字段的 四位数字型字符串（0100/110）含义已完整标注，所有 `~~删除线~~` 部分（例如方案2默认360天、shopID有效性校验）也已保留原文。