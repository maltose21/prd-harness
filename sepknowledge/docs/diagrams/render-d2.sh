#!/bin/bash
# 用法: ./render-d2.sh <图名不带扩展>  [--sketch]  [布局引擎,默认 dagre]
# 依赖: d2 (brew) + Google Chrome。绕开坏掉的 Playwright/mmdc。
set -e
cd "$(dirname "$0")"
NAME="$1"; SKETCH=""; LAYOUT="dagre"
[ "$2" = "--sketch" ] && SKETCH="--sketch"
[ -n "$3" ] && LAYOUT="$3"
SCALE=2
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
d2 --layout "$LAYOUT" --theme 0 $SKETCH --pad 40 "$NAME.d2" "$NAME.svg"
W=$(sed -n 's/.*<svg[^>]* width="\([0-9]*\)".*/\1/p' "$NAME.svg" | head -1)
H=$(sed -n 's/.*<svg[^>]* height="\([0-9]*\)".*/\1/p' "$NAME.svg" | head -1)
# scale 高清：窗口按逻辑尺寸给，device-scale-factor 负责放大，两者一致才不裁切
"$CHROME" --headless --disable-gpu --screenshot="$NAME.png" \
  --window-size="${W},${H}" --default-background-color=FFFFFFFF \
  --force-device-scale-factor=$SCALE "file://$(pwd)/$NAME.svg" 2>/dev/null
echo "rendered $NAME.png : $(sips -g pixelWidth -g pixelHeight "$NAME.png" 2>/dev/null | tail -2 | tr '\n' ' ')"
