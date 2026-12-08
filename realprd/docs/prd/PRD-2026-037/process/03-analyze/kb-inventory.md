# 知识检索与方案落点

## K1 有效余额是本金还是本赠合计

- 用于核验复用基础。独立审核查到单卡资产本赠合计。终稿按两类有效资产计算，另列本金到账关联与结果完整性待核。
- 日志 [agent-ab817480dd4498075](<../01-collect/recovery-20261120/agent-ab817480dd4498075.jsonl>)，调用第 110 行，返回第 120 行。
- 按路径直接读正文，读取参数 `{'offset': 363, 'limit': 22}`。
- 当时返回的原文

  > 371	- 金额：principalBalance（本金）、subBalance（赠金）、balance（= 本金 + 赠金）、acceptBonusBalance（收礼红包）、acceptPrincipalBalance、usedGiftAmount/unUsedGiftAmount/nonRefundableGiftAmount

- [交付稿](<../../deliver/final.md>) 第 21 行。

## K2 能否从流水直接算新到账且未使用

- 查到部分能力。返回的资产信息支持查询基础。现状资料不能证明订单本期能取得到账关联、部分使用与剩余金额，终稿把这些作为待核。
- 日志 [3c01a436-3654-4171-8b70-fc1fa4c9b479](<../01-collect/recovery-20261120/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl>)，调用第 333 行，返回第 339 行。
- 按路径直接读正文，读取参数 `{'offset': 362, 'limit': 33}`。
- 当时返回的原文

  > 371	- 金额：principalBalance（本金）、subBalance（赠金）、balance（= 本金 + 赠金）、acceptBonusBalance（收礼红包）、acceptPrincipalBalance、usedGiftAmount/unUsedGiftAmount/nonRefundableGiftAmount

- [交付稿](<../../deliver/final.md>) 第 45 行。

## K3 普通充赠是否能沿用已有选档

- 仅保留候选。现有多种选档策略，门槛取决于场景。终稿将最低展示档、无赠金档和按钮列作候选，没把其他推荐场景的排序直接套给订单。
- 日志 [3c01a436-3654-4171-8b70-fc1fa4c9b479](<../01-collect/recovery-20261120/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl>)，调用第 352 行，返回第 358 行。
- 按路径直接读正文，读取参数 `{'offset': 175, 'limit': 114}`。
- 当时返回的原文

  > 203	| **固定档位（取最接近）** | V1/V2/V5/V8/V14/V15 | 从激励/礼品卡返回的固定档位里，过滤无赠金档位，选"本金+赠金 ≥ 计算金额 且 充值金额最小"的一档 | 1 张 |

- [交付稿](<../../deliver/final.md>) 第 55 行。

## K4 异常空能不能按正常无权益继续

- 沿用原则，接口待核。终稿区分正常未命中与资料查失败，失败时本单不展示。超市侧超时也返回空时如何识别，仍需对接确认。
- 日志 [3c01a436-3654-4171-8b70-fc1fa4c9b479](<../01-collect/recovery-20261120/3c01a436-3654-4171-8b70-fc1fa4c9b479.jsonl>)，调用第 189 行，返回第 192 行。
- 按路径直接读正文，读取参数 `{'offset': 0, 'limit': 2000}`。
- 当时返回的原文

  > 30	- **规则**：卡中台异常处理原则：返回错误状态，不静默降级为空/0

- [交付稿](<../../deliver/final.md>) 第 65 行。

## K5 后期核查是否补出普通选档口径

- 命中但不足以定案。查到不同版本的金额覆盖口径，仍未解释本期“最低”的比较项或多活动并列责任。终稿保留未决。
- 日志 [d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0](<../01-collect/recovery-20261120/d9a26aa6-e48a-4bbf-b713-b06c8b84aeb0.jsonl>)，调用第 2849 行，返回第 2853 行。
- 查询命令 `rg -n "临期|48|72|限时|新到账|存钱罐|抽奖|普通充|优先|单店|赠金|未使用|>=|≥" "/Users/cuizhaoming1/Documents/trae_projects/realprd/docs/prd/PRD-2026-037/materials/2026-10-30/main/source.md"; rg -n "^#|历史|优先|档位|赠金|最大|零|最小" "/Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards" --glob '*recommend*' --glob '*recharge*'; command -v skill-observer; command -v pandoc; git -C "/Users/cuizhaoming1/.claude/skills/mermaid-skill" ls-remote --tags origin 'v*' 2>/dev/null; NODE_EXTRA_CA_CERTS=/tmp/cacert.pem NODE_OPTIONS="--dns-result-order=ipv4first" node "$ZEROCODE_SKILLS_ROOT/read-joyspace/scripts/joyspace.js" joyspace.get_folder_info --folder_id a06SNzZLllakXKc2JCEb`。
- 当时返回的原文

  > /Users/cuizhaoming1/Documents/trae_projects/realprd/knowledge/judgment-cards/recommendation-recharge-tiers.md:41:  - ⚠️ 但**覆盖口径不统一**：V1 按"本金≥当单"判，V2 按"本金+赠金≥当单"判。BRD 用哪个口径未定 → 归 🔧 待产研讨论

- [交付稿](<../../deliver/final.md>) 第 55 行。
