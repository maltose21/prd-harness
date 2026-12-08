# 简洁待审核稿的文件与范围检查

日期：2026-10-29。当前版本已加入用户补充的研发评估与备选查询方式；本次文件检查不是原SEP完整审核。

## 当前文件

| 产物 | 绝对路径 | 大小 | SHA256 |
|---|---|---:|---|
| Markdown | /Users/cuizhaoming1/.claude/worktrees/agent-a9df46bc6299ee1fe/deliverables/wangbei-459943f703a49202/prd-pending-review.md | 1337字节 | 23f6a13ff0d5498cfefd4d49cec12382bac0919be9f3b4831ddc08b1002f14bd |
| Word | /Users/cuizhaoming1/.claude/worktrees/agent-a9df46bc6299ee1fe/deliverables/wangbei-459943f703a49202/prd-pending-review.docx | 11746字节 | 0e9cefe7da7a7740053f127fd48cc77e59083456dcb646d6084514bf2a9a6187 |

## 最新补充与检查

- 用户补充：是否直接加在活动商品列表查询里，由研发评估；如性能问题导致不能加，可通过其他接口支持。正文已按此补充，不预设必须新增接口、接口协议或性能数值。
- 验收改为按最终确定的查询方式获取信息，再核对五项返回与已有配置是否一致，不再限定必须调用原列表接口。shop配置、商超筛选及兑换仍不在本期验收内。
- 正文369个汉字，仍只含背景、本期提供五项配置及查询方式、两条查询结果验收。
- Word通过ZIP完整性与正文XML解析；去除Markdown结构标记与空白后，两版正文完全一致。新增条款恰好一处，一张五字段表（含表头6行）、两条验收；干净Word无残留修订。
- Word编辑中间稿使用文档库，Schema与Redlining校验已通过。首次校验因自动开启未来修订的设置位置报错，已调整临时编辑脚本后重新通过，未跳过库校验。
- 系统Python 3.9隔离模式无法加载XML依赖，已在独立临时环境使用Python 3.11及所需依赖，安装实际成功。没有修改项目运行环境或业务代码。
- 打包工具因未安装soffice跳过其转换验证；已用Quick Look生成并打开最新预览：`/tmp/zero-wangbei-query-edit.pO3WXi/preview/prd-pending-review.docx.png`。新增条款、字段表及两条验收均完整可读。未完成Word完整逐页渲染验证。

## 原核验与旧稿边界

补充前代码及知识库核验见query-scope-audit-v2.md；本次不修改这部分事实，也不声称重新锁定线上接口。

brief-scope-review.md是补充前版本的小范围独立核对（call_V0fX47EilXRNPjBxCOZbUFvT），不是最新版本的完整审查。对应MD/Word快照保存在交付目录的 `archive/before-query-option-20261029.KWHJeq/`；旧稿SHA256分别为e7f7c4b997b329d11f71744db7f657e127c1801b07fc608bb432776b1cd8e6d7和c39d346d5ff4fcdf5ac5e6482245e19202ad82c8ae49323834e593c5b33300a6。

商超线上具体调用方法、配置读取实现及性能评估结论仍未核实。未启用返回空是本稿新增查询要求，不是声称已经上线。完整extract/draft/deliver独立报告仍未齐全，本稿仍待审核，不记录产研评审或全流程通过。

## 一致性收尾

MD、Word、验收蓝图、执行状态与当前文件检查记录已同步。研发评估条款属于本需求可从文档恢复的内容，不另存记忆。neat-freak仅核对本轮相关产物；项目规则、业务代码、知识库和历史记忆不变，原始材料与旧报告保持不动。
