# 过程扣分 · PRD-2026-015-miaosong-xml-jdbean

> 判定可人工改后重算:改 process-judgements.json 重跑 process_score.py。权重:`/Users/cuizhaoming1/Library/Application Support/Relay/Electron/resources/SKILLs/prd-process-analyzer-1/scripts/process-weights.json`(可调)。每项扣分挂依据,无依据拒绝。
> 定位:过程分从 0 起计扣,不独立成总分——合并报告里从改造点分里减。必问加分只记录不折分。

## 总扣分: 14

| 类型 | 次数 | 应扣 | 实扣(封顶后) | 说明 |
|---|---|---|---|---|
| wrong_decision | 1 | 5 | 5 | |
| ai_expression_corrected | 2 | 9 | 9 | |

- **E1**(AI 判断错(方向/口径/定性反了),第1次,本次-5,该类实扣5):round4 line741 “多余了”：初版把卡中台/E卡等他方范围写进本方范围，主PRD已明确京豆不负责卡中台(归因①输入有答案没接住)

- **E4**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第1次,本次-3,该类实扣9):round8 line1174 “有一点绕”：识别条件/位置/范围混写，内容对但表达绕，被PM纠

- **E5**(AI 表述错被 PM 纠(绕/歧义/反向,内容不错),第2次,本次-6,该类实扣9):round9 line1304 “这段有些看不懂”：字段/列表/关联节点混排，被PM纠后按商品记录重组

## 已映射改造点(只记录不扣,根因折入③产物账救援费)

- **E2**(wrong_decision → 已映射 CP1,折入产物账):round5 line760 用户追问识别条件才补：主PRD:37已有checkOutTags=zyO2OSingle，初版漏纳入(归因①输入有)
- **E3**(wrong_decision → 已映射 CP3,折入产物账):round6 line926 用户追问取数节点才补：主PRD:559已有stockDomainSnapshotData.vendorSkuList，初版只写“扩展信息”(归因①输入有)
- **E6**(wrong_decision → 已映射 CP4,折入产物账):round18 line2500 用户代码实锤：计费消息用venderId无shopId，AI之前未查准本地OrderJpeasMqWorkServiceImpl的venderId证据(归因②代码有没查到)
