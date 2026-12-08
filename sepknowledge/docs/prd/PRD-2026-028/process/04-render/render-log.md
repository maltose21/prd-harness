# 渲染过程

```bash
# ② 过程报告
python3 /tmp/zero-prd-kit-110/unpacked/prd-process-analyzer/scripts/render_html.py \
  docs/prd/PRD-2026-028/process/process-report.md
# ① 合并评估报告（prd-eval 渲染器）
python3 ".../SKILLs/prd-eval/scripts/render_html.py" \
  docs/prd/PRD-2026-028/process/eval-report.md
```

两次均脚本渲染，未手拼 HTML。

| 检查 | process-report.html | eval-report.html |
|---|---|---|
| 大小 | 37,126 字节 | 59,066 字节 |
| 加粗星号漏出（grep `**`） | 0 | 0 |
| CDN/外链/script | 0 | 0 |
| 公式折叠 `details class="fold"` | 不适用（②无公式块） | 1 |
| ## 章节数 md vs html | 14 vs 14 | 四大节一致 |
| 关键数值抽检（活跃 9.02 小时、4.3%、88.6%、0 份完整报告） | md/html 均在 | md/html 均在 |
| 行长 ≤200 字节（eval-report.md 硬约束） | 不适用 | ✅ `awk length>200` 输出 0 行 |

视觉检查：未在桌面/窄屏/打印三态下实际目视核对（本轮未执行），如实记录为未完成。HTML 自包含、离线可开已通过静态检查。
