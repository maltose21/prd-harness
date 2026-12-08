# 产物与版本清单 — PRD-2026-038

## 身份确认

`extract/v1.md`和BRD都是输入/分析材料，不能作为首份完整PRD。正式deliver终版不存在。
最新V0.3只是此次评估截止的阅读初稿，不冒充用户或产研认可终版。

| 版本 | 原始写入行 | 字符数 | 用途 |
|---|---:|---:|---|
| initial-full-prd.md | 456 | 2853 | 首份完整PRD，内部分析稿；主对比初稿 |
| initial-readable-prd.md | 463 | 1240 | 同批次阅读初稿；补充同层对比 |
| analysis-revised-v1.md | 589 | 4236 | 结构检查后补齐的内部稿 |
| readable-v0.2.md | 763 | 1099 | 用户第一轮删技术待确认、指定11.24 |
| readable-v0.3.md | 922 | 830 | 用户第二轮删额外规则、压缩依赖；最新阅读稿 |

恢复版本的时间、原路径、SHA256见`recovered-versions.json`。原稿保持不变。
`initial-full-prd-content.md`仅为计算投影：删除20个完整来源标签，未删除业务正文。

## 其他阶段产物

- `../../extract/v1.md`：两项需求、现状与范围分析；独立闸门不完整。
- `../../design/feature-list-v1.md`：购物车、结算两个功能点；独立设计审查失败。
- `../../draft/v1.md`：当前内部分析稿，不是独立Writer成功产物。
- `../../draft/review-log.md`：真实调用成败、读取清单和两轮修订。
- `../evidence.md`：截图参数、职责和旧代码快照证据。
- `../metrics.md`、`../validation.md`：首轮历史记录，不拿首轮纠错0覆盖后续2轮。
- `../../meta.yaml`：仍是draft阶段，未授予正式质量通过或交付批准。

## 自动版本链的限制

已运行`rework_trace.py`并产生`../02-clean/rework-trace.json/.md`。
固定目录扫描只看到两份当前文件；同名文件被覆盖后，脚本不能恢复历史版数。
这里根据原始Write补齐五份历史快照，不能把脚本的两份文件当成只改过两版。
