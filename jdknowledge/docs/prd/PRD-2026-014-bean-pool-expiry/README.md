# PRD-2026-014：豆池查询接口支持发豆有效期

本轮口径：**查询营销豆有效期规则，普通豆允许不返回有效期**。指定接口已有按天查询能力，采用复用，不新增普通豆规则、历史发豆明细或未验证的新有效期模式。

## 主要产物

- [精简交付版](deliver/final.md)：两章、24行，只保留业务要求与范围。
- [独立初版](draft/v1.md)：首份草稿，保留不覆盖。
- [修订稿与溯源](draft/v2.md)：8条Claim Ledger及5项验收。
- [确认输入](input/request.md)、[接口定义快照](input/interface-snapshot.md)。
- [需求提取](extract/v2.md)、[知识包](extract/context-pack.yaml)。
- [独立源码核验](qa/source-review.md)、[接地与复用定性](qa/ground-check.md)、[独立PRD审查](qa/prd-review.md)。
- [机器来源校验](qa/source-coverage-v2.txt)、[内容与锚点校验](qa/content-validation.json)。
- [neat-freak收尾](qa/neat-freak.md)。

## 实际执行路径

使用jdknowledge **A套P5命令流程**，没有执行B套LangGraph的engine/run.py。

| 阶段 | 结果 |
|---|---|
| 输入提纯/澄清 | 已确认有效期规则口径与普通豆缺省 |
| 路由/知识加载 | finance、ROUTE-FIN-003、p2-jifen-soa-001，M1 |
| 独立源码核验/接地 | 已完成；源码与PaaS字段定义交叉核验 |
| design闸门 | 已判“复用”，按项目规则跳过底层方案设计 |
| Writer | 已完成初版、修订稿与交付压缩 |
| 机器校验 | 修订稿0告警、0阻断；8条结论、14处路径/行号；交付版两章 |
| 独立PRD Reviewer | 已完成；通用与finance两组均0阻塞、0重要问题，可进入评审 |
| 收尾 | 已对照项目文档与相关协作偏好检查，去掉交付版重复验收 |

本轮A套P5流程已完成，独立PRD审查通过；本结论仅为可进入产品/研发评审，不代表生产联调或上线验收完成。

## 校验记录与边界

- 初版hook曾将待确认表误当成Claim Ledger行而阻断，修订稿已修正，初版及失败日志仍保留。
- 内容检查初次因Python隔离环境缺PyYAML中断，随后使用Ruby YAML解析通过；未安装依赖。
- 前置定位代理曾调用失败；独立源码核验已成功完成。独立PRD审查曾HTTP 499中断，已沿用相同模型恢复一次。
- 本轮没有进行生产接口调用。实际取值、普通豆缺省和存量兼容需按修订稿验收联调。
- 同题旧PRD-2026-013保留原样；新产物只在本目录生成，未改源码、知识事实、配置或其他未提交文件。
