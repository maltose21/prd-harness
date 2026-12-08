#!/usr/bin/env zsh
# 批量抓取 JoySpace PRD 一手全文
# joyclaw 抓取后会存到 ${JOYSPACE_TMPDIR:-${TMPDIR:-/tmp}}/joyspace_doc_{pageId}.md，本机同文件系统可直接读
set -e
SCRIPT_DIR="${0:A:h}"
MANIFEST="$SCRIPT_DIR/_manifest.txt"
RAWDIR="$SCRIPT_DIR"
TMPROOT="${JOYSPACE_TMPDIR:-${TMPDIR:-/tmp}}"
TMPROOT="${TMPROOT%/}"
LOG="${JOYSPACE_FETCH_LOG:-$TMPROOT/realprd_joyspace_fetch.log}"
BRIDGE="${JOYCLAW_BRIDGE:-$HOME/.claude/skills/joyclaw/joyclaw-bridge.mjs}"
: "${OPENCLAW_GATEWAY_TOKEN:=joyclaw-dev-token}"
export OPENCLAW_GATEWAY_TOKEN

if [[ ! -f "$BRIDGE" ]]; then
  echo "joyclaw bridge not found: $BRIDGE" >&2
  echo "Set JOYCLAW_BRIDGE=/path/to/joyclaw-bridge.mjs and retry." >&2
  exit 1
fi

MSG='请读取这个JoySpace文档的完整内容：__URL__
要求：
1. 返回完整文字内容和所有表格（包括合并单元格的表格，请标注哪些单元格是合并的）
2. 文档中所有图片，请返回图片的完整URL链接，并标注每张图片在文档中的位置
3. 如果有附件，请返回附件信息（文件名、类型、链接）
4. 如果有评论/批注，请返回评论内容、评论者、评论位置
5. 如果文档中有颜色标注或高亮文字，请用【红色】【黄色】【高亮】等标签标出
6. 如果有折叠块/展开块，请展开后返回全部内容，并标注"[折叠块: 标题]"
7. 如果有嵌入的子文档/ET表格/多维表/思维导图/白板/视频，请返回嵌入对象的类型和链接
8. 如果是 board（画板）类型文档，请注意元素间的空间位置关系，用描述标注布局
重要：文档可能很大，请务必把完整内容写入本地文件 __TMPROOT__/joyspace_doc_<pageId>.md，不要因为太长而省略。'

echo "=== 抓取开始 $(date +%H:%M:%S) ===" > "$LOG"
echo "抓取日志：$LOG"
while IFS=$'\t' read -r PAGEID NAME GROUP TITLE; do
  [[ "$PAGEID" == \#* ]] && continue
  [[ -z "$PAGEID" ]] && continue
  # PRD-08 已抓,跳过
  if [[ "$NAME" == "prd-08-ebuy-cross" ]]; then
    echo "[$NAME] 已完成,跳过" >> "$LOG"; continue
  fi
  URL="https://joyspace.jd.com/pages/$PAGEID"
  # 断点续传:已有非空全文则跳过
  if [[ -s "$RAWDIR/$NAME.full.md" ]]; then
    echo "[$NAME] 已有全文,跳过" >> "$LOG"; continue
  fi
  THISMSG="${MSG/__URL__/$URL}"
  THISMSG="${THISMSG/__TMPROOT__/$TMPROOT}"
  echo "[$NAME] 抓取中 $PAGEID ($GROUP) $(date +%H:%M:%S)" >> "$LOG"
  node "$BRIDGE" send \
    --session "agent:main:docread-$PAGEID-$RANDOM" \
    --message "$THISMSG" \
    --timeout 540000 \
    --reset-after > "$RAWDIR/$NAME.json" 2>/dev/null || echo "[$NAME] bridge非0退出" >> "$LOG"
  # 从 joyclaw 落盘的临时目录文件复制全文
  TMPF="$TMPROOT/joyspace_doc_$PAGEID.md"
  if [[ -f "$TMPF" ]]; then
    cp "$TMPF" "$RAWDIR/$NAME.full.md"
    SZ=$(wc -c < "$RAWDIR/$NAME.full.md" | tr -d ' ')
    LN=$(wc -l < "$RAWDIR/$NAME.full.md" | tr -d ' ')
    echo "[$NAME] ✅ 全文 ${SZ}bytes ${LN}行" >> "$LOG"
  else
    JSZ=$(wc -c < "$RAWDIR/$NAME.json" | tr -d ' ')
    echo "[$NAME] ⚠️ 无临时全文,仅JSON ${JSZ}bytes 需复查" >> "$LOG"
  fi
done < "$MANIFEST"
echo "=== 抓取完成 $(date +%H:%M:%S) ===" >> "$LOG"
echo "ALLDONE" >> "$LOG"
