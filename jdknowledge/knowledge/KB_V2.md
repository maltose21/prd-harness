# 知识卡片库 v2.0

规范来源：JoySpace《知识卡片知识库通用方案 v2.0》（pageId=hN82IVEYpqsvxgz26p5F）。

- `cards/`：1096 张独立卡，文件名等于 frontmatter id；批量迁移卡均为 tentative。
- `type-registry.json`：8 类卡的有序槽位、必填槽位和字段契约。
- `index.json` / `slot-map.json` / `_usage/usage-agg.json`：机器派生物，不手改。
- `scenes.json`：场景到类型、槽位和 confirmed_only 的配置。
- `_usage/usage.jsonl`：真实读写事件只追加，不写入卡片。
- 旧知识文档与旧索引不删除，继续承担 L2 原文核对和兼容读取。

## 命令

```bash
python3 <hooks>/kb_v2.py lint --project-root <项目根> --kb-root <本库根>
python3 <hooks>/kb_v2.py rebuild --project-root <项目根> --kb-root <本库根>
python3 <hooks>/kb_v2.py read --project-root <项目根> --kb-root <本库根> --query "关键词" --scene prd-review
```

写操作仅接受 frontmatter 白名单字段与指定 H2 槽位的局部 patch；新建卡强制 tentative，写后自动升 version、追加 CHANGELOG 与 usage 日志并跑校验。
