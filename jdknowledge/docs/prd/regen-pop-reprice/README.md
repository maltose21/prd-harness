# 冷启动生成产物（能力验证，2026-09-29）

从 docs/training/raw-prds/20-POP提单改价返豆积分扣减.md（测试集需求）冷启动生成——执行 prompt 未喂任何风格基准，仅让 agent 读 delivery_prd_template：
- extract-v1.md：需求点/规则卡命中（R029/R031/R032 等）/事实核查
- final.md：51 行交付版（材料关键口径 10/10 覆盖）

验证目的：确认 PM 语感基准固化进模板后，冷启动（无人工喂基准）也能直出 PM 想要的形态。
