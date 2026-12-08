# PRD-2026-035｜正文核验记录

日期：2026-10-27。审核对象：draft/v1.md。本文记录主流程实际检查，不是独立PRD审核报告。

## 独立审核与准入

- 功能清单独立报告：design/review-v1.md，真实结果严重0、一般2、提醒0，允许进入草稿。
- 两项一般缺口：品牌卡比较身份、创建商家/会员属性及关联信息逐触点列齐；本金/赠金失败、活动失败、余额未知和结果不完整逐触点区分。主流程已在正文共用C/D和§3.1至3.8承接；是否充分仍待独立正文复验。
- 最新实际调用card-prd-reviewer：服务429限流拒绝，无成功报告、无read_manifest；落盘对账未发现draft/review-v1.md。
- 不把功能清单审核、主流程自检或服务失败冒称正文独立通过。不评L1/L2，不生成deliver/final.md，无产品人工定稿。

## 本地脚本实际结果

| 检查 | 结果 | 说明 |
|---|---|---|
| validate-prd-l0.sh，指定唯一稿件 | 返回0，硬门禁通过 | 章节、组合矩阵、业务语言扫描及非空溯源章节通过；仍有八个金额风险软提醒，不是语义审核通过 |
| validate-prd-source-coverage.sh | 95个候选、3行缺标提示 | 最后复验行133/184/241均为表头：情况、卡种、验收场景；其余92个被识别条目有来源标注，标注存在不代表来源语义正确 |
| validate-prd-type-structure.sh，正文 | 四个疑似消费写提示 | §3.1/3.2/3.3/3.8引用“不授权抵扣/不扣减资产”触发词；主流程按已审核清单判为展示聚合。信息来源及空状态/部分源失败结构提醒已消除，不添加资产写或业务去重需求来迎合词匹配 |
| validate-prd-reasoning-coverage.sh | 六个逐功能拆分注释提示 | §3.2/3.4至3.8。拆分理由已在design；Writer指引要求正文只注真正的正文决策，不重复拆分。正文三个闭合五字段块记录完整活动候选、商品/创建商家区分、五种卡门槛差异；不把软提醒数写0 |
| validate-prd-type-structure.sh，功能清单 | 八项结构完整 | 已补“是否可进入Phase 2”结论，并同步表头状态 |
| 主流程追加结构检查 | 通过 | 十二个必需章节、八个对应功能标题、三个注释闭合、Markdown表格列数一致 |

首次L0发现缺“### 组合矩阵”，已经补齐并复验。首次来源检查发现共用信息及异常矩阵的逐行标注不足，已经补齐；目前三项提示为表头，不隐去原结果。

金额风险软提醒的人工核对：八个功能点均明确不操作资产，列有对照基准及错商家、错适用卡、错门槛、错金额/赠金等具体风险。脚本仍提示出错场景，保留待独立审核判断；不伪造“零提醒”。

追加标题检查曾因未兼容带点的章节标题而失败；修正检查表达式后重跑通过，未为适配检查改动章节内容。

## 关键内容核对及业务边界

- 原文七个资源位→八项功能点，吸底条两个页面分别展开；暂缓筛选未纳入。
- 品牌余额按单卡本金+有效可用赠金；最高余额、同额编号小是原文页面承接要求，不裁成中台只返回一张。
- 搜后商品店招及两个推荐触点要求商品适用并匹配当前商家创建；搜后店铺店招、两吸底条及商详店铺卡片为商家级，不擅加商品过滤。
- 五种卡原文门槛与固定顺序已核对；原文“≥”与旧商详“>”差异列Q9，恰好等于未定稿，不机械复用旧最终选优。
- 有余额不依赖活动；未知余额不得变成无余额促充值。活动失败与正常无活动、批量缺失与正常无卡分开。
- 既有活动资格限制不会因新触点恢复赠金；资格判断异常的既有语义放待产研讨论，不在本期擅定放行/拦截。
- 20亿元/年仅为BPRD估算；原文图片及线上能力未核验。没有新增性能、排期、节省成本或人工采纳数据。

## 实际读取范围

以下为本窗口主流程复验实际Read文件；压缩前累计读取记录保留在extract/v1.md，不把独立审核者读取清单算成主流程本轮读取。

[读取清单]
- 项目及技能指引：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/AGENTS.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/skills/card-prd-writer/SKILL.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/skills/card-prd-reviewer/SKILL.md
  - neat-freak通过Skill实际调用加载全文
- 输入与状态文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-035/input/BPRD.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-035/design/review-v1.md
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-035/meta.yaml
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-035/process/metrics.md
  - 功能清单全文、正文及检查脚本已在工具上下文提供，并由本地脚本按实际文件复核；不冒称独立读取。
- 本窗口事实文件：
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/core/shop-display.md，§17–18
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/domain/cross-module-rules.md，全文
  - /Users/cuizhaoming1/Documents/trae_projects/realprd/hooks/validate-prd-l0.sh，相关检查部分
  - 本窗口无新增源码下钻；此前源码核对证据见extract/v1.md。
- 结论依据：
  - 八项功能骨架、原文余额/活动条件与点击冲突 ← 本编号BPRD及实际功能清单独立报告。
  - 余额聚合、旧推荐模式、资格限制及容量风险 ← shop-display §17–18。
  - 退款不经卡中台、展示与交易时效不一致 ← cross-module-rules对应章节。
  - 本地硬门禁通过且软提醒仍有、表格/标题结构完整 ← 实际脚本输出，不当业务事实或独立语义审核。
[/读取清单]

## 限定范围收尾

已调用neat-freak，对本编号实际文件与状态对账：同步feature-list表头、draft状态、meta及process记录，确保不再写“正文未生成”或“功能清单审核待返回”。未修改代码、Skills、项目/全局规则、知识库或持久记忆；无删除、发布、上传或Git提交。

未完成：独立正文审核及必要的复验；业务/研发待确认仍保留。该记录和PRD均不是正式定稿证明。
