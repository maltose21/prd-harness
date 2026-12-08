#!/usr/bin/env bash
# Hard-block PRD writes containing code/technical terms.
# Called by common/hooks/hooks.json PreToolUse/Write as command type
# (invoked via CODEX_PLUGIN_ROOT / CLAUDE_PLUGIN_ROOT fallback in hooks.json).
# Reads file content from stdin. CODEX_FILE_PATH / CLAUDE_FILE_PATH has the target path.
# Exit 0 = pass, Exit 2 = block.
#
# ⚠️ 新增任何硬闸(exit 2)前，先过 _meta/gate-design-principles.md 那一问：
#    这道闸查的是「客观结构部件」(可数/可grep/伪造需真补部件)还是「AI质量判断」
#    (像不像真/够不够细)？后者禁止硬 block，只能 WARN 或交人判——el-*组件计数、
#    AskUserQuestion 次数就是查质量判断被一轮绕过、已删的反面样板。

SCRIPT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
PROJECT_DIR="${CODEX_PROJECT_DIR:-${CLAUDE_PROJECT_DIR:-${PWD:-$SCRIPT_ROOT}}}"
FILE_PATH="${CODEX_FILE_PATH:-${CLAUDE_FILE_PATH:-}}"

# 运行模式：PreToolUse/Write 从 stdin 拿新全文（能 block，exit 2）；
# PostToolUse/Edit|MultiEdit|Write 编辑已落盘，改读磁盘最终态（只能强告警，不能拦）。
# 由环境变量 HOOK_PHASE 区分（hooks.json 传入）：post = 读磁盘 + 违规打 BLOCK 文案但 exit 0。
HOOK_PHASE="${HOOK_PHASE:-pre}"

# Reasoning-trace files legitimately reference class/method names (why must trace
# back to code facts). Exempt them entirely from term checks — they are isolated
# to draft/ and never enter deliver (deliver crops from v*.md, not *.reasoning.md).
if [[ "$FILE_PATH" == *.reasoning.md ]]; then
  exit 0
fi

# Only validate PRD正文 output files (docs/ does not move in the migration):
#   - extract/v*.md
#   - draft/v*.md (reasoning already exempted above)
#   - deliver/final.md
# Review reports, corrections, answers, gap-evidence and baseline-code-facts are process
# artifacts; they may quote raw code evidence and must not be blocked by PRD正文 language gates.
if [[ ! ( "$FILE_PATH" =~ docs/prd/[^/]+/extract/v[^/]*\.md$ || \
          "$FILE_PATH" =~ docs/prd/[^/]+/draft/v[^/]*\.md$ || \
          "$FILE_PATH" =~ docs/prd/[^/]+/deliver/final\.md$ ) ]]; then
  exit 0
fi

# 内容来源：pre 用 stdin（待写入的新全文）；post 读磁盘（编辑后的最终态）。
if [[ "$HOOK_PHASE" == "post" ]]; then
  if [ -f "$FILE_PATH" ]; then
    content=$(cat "$FILE_PATH")
  elif [[ "$FILE_PATH" != /* && -f "$PROJECT_DIR/$FILE_PATH" ]]; then
    content=$(cat "$PROJECT_DIR/$FILE_PATH")
  else
    exit 0  # 文件不在（如被删），无可校验
  fi
else
  content=$(cat)
fi
violations=""

# S4 修复：不再剥离内联 @reasoning 块。推理轨迹已 externalize 到独立 .reasoning.md
# （开头 line 13 已整文件豁免）；内联 @reasoning 早已废弃、不再产生。此前"剥离后不查"
# 被对抗测出可夹带类名/表名过检（塞进注释块即绕过术语 Check），故取消剥离——
# 内联块里的术语也一并检查。真需引用代码事实的推理，写进 .reasoning.md，别塞正文注释。

# Check 1: Java class/interface/method names (CamelCase + common suffixes)
java_hits=$(echo "$content" | grep -nE '[A-Z][a-z]+[A-Za-z]*(Service|Strategy|Controller|Mapper|Handler|Impl|Factory|DAO|DTO|VO|BO|PO|Enum|Info|Query|Facade|Manager|Processor|Provider|Client|Task|Job)\b' || true)
if [ -n "$java_hits" ]; then
  violations="${violations}\n❌ Java类名/方法名:\n${java_hits}"
fi

# Check 2: Java DO suffix — only match CamelCase+DO (not standalone "DO")
do_hits=$(echo "$content" | grep -nE '[A-Z][a-z]+[A-Za-z]*DO\b' || true)
if [ -n "$do_hits" ]; then
  violations="${violations}\n❌ Java DO对象:\n${do_hits}"
fi

# Check 3: HTTP status codes — match in technical context
http_hits=$(echo "$content" | grep -nE '(HTTP|http|状态码|status)\s*[: ]*[0-9]{3}\b|返回\s*[0-9]{3}\b|\bHTTP [0-9]{3}\b' || true)
if [ -n "$http_hits" ]; then
  violations="${violations}\n❌ HTTP状态码:\n${http_hits}"
fi

# Check 4: Database table names (snake_case with common suffixes)
table_hits=$(echo "$content" | grep -nE '\b[a-z][a-z0-9_]*_(order|account|record|log|config|info|detail|item|stock|rule|status|history|relation|exchange|point|ware|activity|coupon|rights|task|job|batch|schedule)\b' || true)
if [ -n "$table_hits" ]; then
  violations="${violations}\n❌ 数据库表名:\n${table_hits}"
fi

# Check 5: API paths
api_hits=$(echo "$content" | grep -nE '/(api|rpc)/[a-z]' || true)
if [ -n "$api_hits" ]; then
  violations="${violations}\n❌ 接口路径:\n${api_hits}"
fi

# Check 6: HTTP methods in technical context
method_hits=$(echo "$content" | grep -nE 'HTTP\s+(GET|POST|PUT|DELETE|PATCH)\b' || true)
if [ -n "$method_hits" ]; then
  violations="${violations}\n❌ HTTP方法:\n${method_hits}"
fi

# Check 7: Points-mall specific banned class/method names
sep_hits=$(echo "$content" | grep -nE '\b(ExchangeOrderDomainService|ExchangeWareTypeEnum|CheckChainFactory|SagaStateMachineFactory|PayTypeEnum)\b' || true)
if [ -n "$sep_hits" ]; then
  violations="${violations}\n❌ 积分商城禁止类名/方法名:\n${sep_hits}"
fi

# Check 8: Interface protocol details (Java type declarations)
proto_hits=$(echo "$content" | grep -nE '\b(String|Integer|Long|BigDecimal|Boolean|List<|Map<)\s+[a-z]' || true)
if [ -n "$proto_hits" ]; then
  violations="${violations}\n❌ 接口协议细节(Java类型声明):\n${proto_hits}"
fi

# Check 8.5: Chinese soft-technical terms that often masquerade as business wording
soft_tech_hits=$(echo "$content" | grep -nE '软删|软删除|硬删|硬删除|逻辑删除|物理删除' || true)
if [[ "$FILE_PATH" =~ docs/prd/.*/(extract|draft|deliver)/.*\.md$ ]]; then
  implementation_hits=$(echo "$content" | grep -nE 'Saga|事务编排|状态机|缓存分片|BFF|分布式锁|异步回调|消息队列|(^|[^A-Za-z])(MQ|RPC|JSF|JMQ|SOA|Redis|Tair|MySQL|ElasticSearch|Elasticsearch|worker|handler)([^A-Za-z]|$)' || true)
  if [ -n "$implementation_hits" ]; then
    soft_tech_hits="${soft_tech_hits}${soft_tech_hits:+$'\n'}${implementation_hits}"
  fi
fi
if [ -n "$soft_tech_hits" ]; then
  violations="${violations}\n❌ 业务伪装技术词(改写为业务后果/处理规则，如保留历史记录、后台任务、对应处理步骤):\n${soft_tech_hits}"
fi

if [ -n "$violations" ]; then
  if [[ "$HOOK_PHASE" == "post" ]]; then
    echo -e "⚠️ POST-EDIT 告警(编辑后检出，已落盘，请立即改回)：PRD中包含技术细节：\n${violations}" >&2
    exit 0  # PostToolUse 不能 block，强告警
  fi
  echo -e "BLOCK: PRD中包含技术细节，请使用业务语言重写：\n${violations}" >&2
  exit 2
fi

# ── Check 9: deliver/final.md 必须含 §3A 交互与页面 + 真实渲染截图 (png) ──
# block_or_warn: pre 模式 exit 2 拦截；post 模式（Edit 已落盘）转强告警 exit 0。
block_or_warn() {
  if [[ "$HOOK_PHASE" == "post" ]]; then
    echo -e "⚠️ POST-EDIT 告警(编辑后检出，已落盘，请立即改回)：\n$1" >&2
    exit 0
  fi
  echo -e "BLOCK: $1" >&2
  exit 2
}
# Root-cause fix (2026-07-22): deliver 契约的 §3A+真实渲染闸门此前只写在 skill/契约里，
# 靠 invoke skill 时自觉执行，手写绕过就失效。这里落成 Write 落盘时的硬拦截（唯一绕不过的齿轮）。
# 三选一放过，否则 block：
#   ① 有页面变更：含 §3A/「交互与页面」章节 且 引用了 docs/prototypes/<id>/ 下真实截图 .png
#   ② 纯后端/无页面变更：§3A 含显式豁免标记「本需求无页面变更」
#   ③ 其余 → block（缺 §3A / 只引 html 无 png / 无豁免标记）
# 局限：拦「有没有 png」，拦不了「png 是真渲染还是手工画的」——那层靠 skill qualityGate + 纪律。
if [[ "$FILE_PATH" =~ docs/prd/.*/deliver/[^/]*\.md$ ]]; then
  # 交付版必须去掉分析来源：draft 的来源/依据/参考/置信度只服务审查，final 给产研评审不应暴露。
  source_markers=$(echo "$content" | grep -nE '\[[[:space:]]*(from|source|来源|出处|依据|参考|ref)[[:space:]]*[:：][^]]+\]|【[[:space:]]*(from|source|来源|出处|依据|参考|ref)[[:space:]]*[:：][^】]+】|置信度|置信[[:space:]]*[:：]' || true)
  if [ -n "$source_markers" ]; then
    block_or_warn "交付版仍含来源/置信度标注。
deliver/final.md 必须去掉 draft 阶段的 [from:]/[source:]/[来源:]/[出处:]/[依据:]/[参考:]/[ref:]（含全角【】写法）和置信度信息，只保留业务结论；检出：
${source_markers}"
  fi

  # 交付版是给产研评审的确定口径，不能残留 draft/reasoning 阶段的推断标签。
  # 影响下游开工的推断必须坐实为确定值；真未定项移入 §6 待确认事项并标确认对象。
  inference_markers=$(echo "$content" | grep -nE '⚠️[[:space:]]*(\[(推断|推测)[^]]*\]|【(推断|推测)[^】]*】)|\[(推断|推测)[:：][^]]+\]|【(推断|推测)[:：][^】]+】|推断文案|推断展示' || true)
  if [ -n "$inference_markers" ]; then
    block_or_warn "交付版仍含推断/推测标记。
deliver/final.md 必须给确定业务口径；影响下游开工的推断须收敛为确定值，真未定项移入待确认事项并标明确认对象；检出：
${inference_markers}"
  fi

  stale_knowledge_markers=$(echo "$content" | grep -nE '过期知识|知识待复核|待复核线索|TTL到期|需[[:space:]]*/sync-core|需[[:space:]]*/ground-check|\[[^]]*(待复核|需复核)[^]]*\]|【[^】]*(待复核|需复核)[^】]*】' || true)
  if [ -n "$stale_knowledge_markers" ]; then
    block_or_warn "交付版仍含过期知识/待复核标记。
deliver/final.md 必须给确定业务口径；过期知识须在 deliver 前补 origin/release、codegraph、真实前端或 /sync-core 证据后改写成确定规则。补不了的不能洗白进终版，应回退 draft/design/ground-check 处理；检出：
${stale_knowledge_markers}"
  fi

  draft_decision_markers=$(echo "$content" | grep -nE '代拍决策|不对就改|我替你定的' || true)
  if [ -n "$draft_decision_markers" ]; then
    block_or_warn "交付版仍含 draft 阶段的代拍/口语化决策标记。
deliver/final.md 必须把已自决事项改写成确定业务规则；真未定项放入待确认事项并标明确认对象，不保留“代拍决策/不对就改/我替你定的”这类草稿措辞；检出：
${draft_decision_markers}"
  fi

  product_pending_markers=$(echo "$content" | grep -nE '\[[^]]*(待确认|需确认)[[:space:]]*[:：]?[[:space:]]*产品[^]]*\]|【[^】]*(待确认|需确认)[[:space:]]*[:：]?[[:space:]]*产品[^】]*】|\[[[:space:]]*产品[[:space:]]*\][^\n]*(待确认|需确认)|【[[:space:]]*产品[[:space:]]*】[^\n]*(待确认|需确认)|(待确认|需确认)[[:space:]]*[:：][^\n]*产品|需[[:space:]]*产品[[:space:]]*确认|待[[:space:]]*产品[[:space:]]*确认|产品[[:space:]]*(待确认|需确认)' || true)
  if [ -n "$product_pending_markers" ]; then
    block_or_warn "交付版仍含产品待确认项。
deliver/final.md 是交付评审版，产品主观问题必须在 extract/draft 阶段按全流程唯一问题处理，或按自决闸改成确定业务规则；§6 只保留业务/研发/产研确认事项；不得残留待确认:产品/需确认:产品；检出：
${product_pending_markers}"
  fi

  # 章节存在性：§3A 或「交互与页面」必须是 markdown 标题行（^#+ ...），
  # 而非正文散文——挡"本需求不涉及用户交互"这种否定句里的关键词骗过（S6）。
  # S7 修复：标题行必须「以 3A/交互与页面开头」，不能让文档标题里的"缺 §3A"骗过。
  section_start=$(echo "$content" | grep -nE '^#{1,6}[[:space:]]*(3A([.．、:：]|[[:space:]]|$)|§3A([.．、:：]|[[:space:]]|$)|用户交互与页面|交互与页面)' | head -n1 | cut -d: -f1 || true)
  has_3a="$section_start"
  section_3a=""
  if [ -n "$section_start" ]; then
    section_3a=$(echo "$content" | awk -v start="$section_start" '
      NR < start { next }
      NR == start { match($0, /^#+/); level = RLENGTH; print; next }
      NR > start {
        if ($0 ~ /^#{1,6}[[:space:]]/) {
          match($0, /^#+/)
          if (RLENGTH <= level) exit
        }
        print
      }
    ')
  fi
  # 显式豁免（纯后端需求）：必须写在 §3A 章节内，不能散落正文其它位置。
  has_exempt=$(echo "$section_3a" | grep -nE '本需求无页面变更|⚠️.*无页面变更|无 ?UI ?变更' || true)
  # 真实渲染截图引用：必须写在 §3A 章节内；认相对路径 ../../../prototypes/ 和绝对 docs/prototypes/ 两种写法，不强求 docs/ 前缀。
  has_png=$(echo "$section_3a" | grep -nE 'prototypes/[^ )"]*\.png' || true)

  if [ -z "$has_3a" ]; then
    # 2026-09-14 PM 定(B 改)：§3A 不再无条件必备，别为过闸硬凑章节+原型图。
    # 只有正文出现「真·新增页面/控件/弹窗/表单/入口」这类新 UI 结构信号时，才强制 §3A+真图(防漏画新页面)；
    # 复用现有 UI/仅改文案/置灰现有入口/纯后端 → 无需 §3A，放过(该不该出原型交作者判断)。
    # 仍是客观 grep(查"新增X"结构词)，不查"页面设计好不好"，符合 gate-design-principles。
    new_ui_signal=$(echo "$content" | grep -nE '新增页面|新建页面|新[增建]?浮层|新[增建]?弹窗|新[增建]?表单|新增控件|新增入口|新增[Tt]ab|新增标签页|新增列表页|新建页' || true)
    if [ -n "$new_ui_signal" ]; then
      block_or_warn "PRD 出现新增页面/控件，但缺 §3A「交互与页面」章节 + 真实渲染原型图。\n新增 UI 结构须走 /prototype 出真图并在 §3A 引用；检出疑似新增 UI：\n${new_ui_signal}\n若实为复用现有页面/样式、无新增 UI 结构，请在正文声明「复用现有…、无新造 UI」即可（无需 §3A）。"
    fi
    : # 无新增 UI 信号 → 复用型/纯后端，放过，不强制 §3A
  elif [ -z "$has_png" ]; then
    if [ -n "$has_exempt" ]; then
      # 豁免必须是纯后端/无页面变更；若同一 §3A 里又写了入口/按钮/弹窗等页面内容，不能靠一句豁免绕过真图。
      section_body_without_exempt=$(echo "$section_3a" | sed '1d' | grep -vE '本需求无页面变更|⚠️.*无页面变更|无 ?UI ?变更' || true)
      page_like=$(echo "$section_body_without_exempt" | grep -nE '入口|页面|按钮|弹窗|控件|点击|展示|列表|表单|真图|截图|原型|交互' || true)
      if [ -n "$page_like" ]; then
        block_or_warn "§3A 同时包含「无页面变更」豁免和页面/交互内容，但未引用真实渲染截图。\n豁免只适用于纯后端无页面变更；检测到疑似页面内容：\n${page_like}\n如确有页面变更，须先跑 /prototype 并引用当前 PRD 目录下的有效 PNG；如确无页面变更，请删除入口/页面/控件等描述。"
      fi
      : # §3A 内显式声明无页面变更，且未出现页面/交互内容 → 放过
    else
      block_or_warn "§3A 缺真实渲染截图。\n检测到 §3A 章节但未引用 docs/prototypes/<id>/*.png 真实截图——手写 HTML 不算，须先跑 /prototype 路径A(起 fed.shop-brand + playwright)截真图。\n纯后端无页面需求请在 §3A 显式标注「本需求无页面变更」。"
    fi
  else
    # S2/S8/S9 修复：png 引用不能只是字符串，必须磁盘存在、有效、且归属当前 PRD。逐个解析（相对 final.md 目录）校验。
    # S11 修复：每张有效 PNG 还必须有同路径同名 html 存证，供复核真渲染来源。
    # 挡"写个假 png 路径骗过闸门"——之前 grep 命中子串即放过，一行假路径即破。
    prd_id=""
    if [[ "$FILE_PATH" =~ docs/prd/([^/]+)/deliver/final\.md$ ]]; then
      prd_id="${BASH_REMATCH[1]}"
    fi
    if [[ "$FILE_PATH" == /* ]]; then
      base_dir=$(dirname "$FILE_PATH")
    else
      base_dir="$PROJECT_DIR/$(dirname "$FILE_PATH")"
    fi
    missing_png=""
    invalid_png=""
    foreign_png=""
    missing_html=""
    real_png_count=0
    canonical_path() {
      python3 - "$1" <<'PY'
import os
import sys
print(os.path.realpath(sys.argv[1]))
PY
    }
    current_proto_dir=""
    if [ -n "$prd_id" ]; then
      current_proto_dir=$(canonical_path "$PROJECT_DIR/docs/prototypes/$prd_id")
    fi
    # 抓完整路径（含 ../ 前缀），认 markdown ![](path) 和裸路径两种；必须含 prototypes/*.png
    while IFS= read -r png_ref; do
      [ -z "$png_ref" ] && continue
      # 解析：绝对(/开头)原样；docs/开头按项目根；其余(含../)按 final.md 目录解析
      if [[ "$png_ref" == /* ]]; then
        png_path="$png_ref"
      elif [[ "$png_ref" == docs/* ]]; then
        png_path="$PROJECT_DIR/$png_ref"
      else
        png_path="$base_dir/$png_ref"
      fi
      # S9/S10 修复：有效 PNG 还必须在解析后的当前 PRD prototypes/<prd_id>/ 真实目录内。
      # 不能只看原始字符串，否则 docs/prototypes/<prd_id>/../other-prd/x.png 可跨 PRD 借图。
      if [ -n "$current_proto_dir" ]; then
        png_real=$(canonical_path "$png_path")
        if [[ "$png_real" != "$current_proto_dir"/* ]]; then
          foreign_png="${foreign_png}\n  - ${png_ref}（解析后不在 prototypes/${prd_id}/ 下）"
        fi
      fi
      # 判存在与文件类型
      if [ -f "$png_path" ]; then
        png_type=$(file -b "$png_path" 2>/dev/null || true)
        if echo "$png_type" | grep -qi 'PNG image'; then
          real_png_count=$((real_png_count+1))
          html_path="${png_path%.png}.html"
          if [ ! -f "$html_path" ]; then
            missing_html="${missing_html}\n  - ${png_ref}（缺同名 HTML 存证：${html_path}）"
          fi
        else
          invalid_png="${invalid_png}\n  - ${png_ref}（不是有效 PNG 文件）"
        fi
      else
        missing_png="${missing_png}\n  - ${png_ref}（文件不存在）"
      fi
    done < <(echo "$section_3a" | grep -oE '[^ (]*prototypes/[^ )"]*\.png')

    if [ -n "$foreign_png" ]; then
      block_or_warn "§3A 引用的原型截图不属于当前 PRD。\n检测到截图路径不在当前 PRD 的 prototypes/${prd_id}/ 目录下（疑似跨 PRD 借图骗过闸门）：${foreign_png}\n须引用 docs/prototypes/${prd_id}/*.png 或从 deliver/final.md 相对指向 ../../../prototypes/${prd_id}/*.png。"
    elif [ -n "$missing_png" ] || [ -n "$invalid_png" ]; then
      block_or_warn "§3A 引用的真实渲染截图不可用。\n检测到 png 引用缺失或不是有效 PNG（疑似假路径/假扩展名骗过闸门）：${missing_png}${invalid_png}\n须先跑 /prototype 路径A 真实截图，png 落盘后再引用。"
    elif [ -n "$missing_html" ]; then
      block_or_warn "§3A 引用的原型截图缺少同名 HTML 存证。\n检测到以下 PNG 没有同路径同名 .html，无法复核真渲染来源：${missing_html}\n须先跑 /prototype 路径A 生成每张 PNG 的同名 HTML 存证后再引用。"
    elif [ "$real_png_count" -eq 0 ]; then
      block_or_warn "§3A 引用的真实渲染截图文件不存在。\n检测到 png 引用但磁盘上找不到对应文件（疑似假路径骗过闸门）：${missing_png}\n须先跑 /prototype 路径A 真实截图，png 落盘后再引用。"
    fi
    # 半成品硬闸（2026-07-29 补，治"带待补/暂缺的 PRD 当完成品交评审"）：
    # 交付版是给产研评审的完成品，§3A 出现"待补/暂缺/TODO/待渲染/待补真图/评审前补"等
    # 半成品标记 = 不具备评审条件，硬 block。根因：曾出现 §3A.3 标"真实渲染待补"却进入交付流程，
    # 图缺一环，评审无法进行。完成品的判据是"没有欠账占位符"，可 grep、非主观。
    halfdone=$(echo "$content" | grep -nE '待补|暂缺|待渲染|待补真图|评审前补|TODO|TBD|占位图|先这样' || true)
    if [ -n "$halfdone" ]; then
      block_or_warn "交付版含半成品标记，不具备评审条件（交付版=给产研评审的完成品）。\n检出以下'待补/暂缺/TODO'类占位（须先补齐真实产出再落盘）：\n${halfdone}\n若某状态图确实无法产出，删除该占位并在正文用完整业务语言说清，不留欠账占位符。"
    fi
    # 字段级颗粒度软提醒（L1-7）：涉交互的 §3A 若通篇无"取值范围/校验/必填/字段来源/空态"任一，
    # 极可能停在流程级没到字段级。语义判断 grep 靠不住，故 warn 不 block（exit 0），留 Reviewer/人判。
    has_fieldspec=$(echo "$content" | grep -nE '取值范围|校验|必填|字段来源|空态|默认值' || true)
    if [ -z "$has_fieldspec" ]; then
      echo -e "WARN(不阻断): §3A 疑似停在流程级、未达字段级颗粒度（prd-standard.md L1-7）。\n涉交互的 §3A 应给每个输入项 控件/格式/必填/默认/取值范围/校验，每个展示 字段来源/空态/状态语义。\n建议回真实组件+后端 checkParam 抽规格补全（prototype 截图时顺带抽）。" >&2
    fi
    # 操作链完整性软提醒（治 PRD-2026-007* 病灶②"交互太薄"）：写操作类 §3A 若通篇
    # 无"失败/异常/空态/确认/结果"任一，极可能只画了 happy path（填表+看列表），缺
    # 提交结果反馈/异常态/二次确认/空态。语义判断 grep 靠不住，故 warn 不 block（exit 0），
    # 硬核核对留 completeness-checker F 维"完整操作链核对"。
    has_opchain=$(echo "$content" | grep -nE '失败|异常|空态|确认|结果' || true)
    if [ -z "$has_opchain" ]; then
      echo -e "WARN(不阻断): §3A 疑似交互太薄——通篇无「失败/异常/空态/确认/结果」任一，极可能只画了 happy path（填表+看列表）。\n写操作类功能点须覆盖完整操作链：进入→填写→提交→结果反馈(成功N/失败M)→异常态(校验失败/超上限)→二次确认→操作结果→空态。\n对照 completeness-checker F 维「完整操作链核对」+ prototype 多状态截图补全。" >&2
    fi
    # ── 四动作入口核对（建/查/改/撤 入口是否各自独立）不在此硬闸 ──
    # 原拟 Check10 硬拦"查看入口蹭创建/挂齿轮"，但用 7 篇真实 PRD 实测证否：判据B(齿轮/入口串相等)
    # 对 5 篇真实坏样本(009/009-c/cold/010-iso/011)命中全 0——坏样本靠"同上/省略/改名"对字面 grep 隐形，
    # "齿轮"又几乎只出现在描述现状痛点(013/009-final 都含"齿轮"却是做对的样本)。好坏的真正差异是
    # "查看长出独立管理视图 vs 结果贴回现有列表"=设计质量判断，正属 _meta/gate-design-principles.md
    # 禁止硬闸的那类(grep 抓不干净、必被绕、会误伤)。故四动作入口核对留 completeness-checker F1.5
    # 软判/人工核(Explore 能解引用"同上"+语义判断)，不在此 exit-2 硬拦。
  fi

  # 半成品标记是交付版全局硬闸，不能只在有页面截图时检查。
  # 纯后端用「本需求无页面变更」豁免 §3A 截图，也不能带 TODO/待补进入评审。
  halfdone_global=$(echo "$content" | grep -nE '待补|暂缺|待渲染|待补真图|评审前补|TODO|TBD|占位图|先这样' || true)
  if [ -n "$halfdone_global" ]; then
    block_or_warn "交付版含半成品标记，不具备评审条件（交付版=给产研评审的完成品）。\n检出以下'待补/暂缺/TODO'类占位（须先补齐真实产出再落盘）：\n${halfdone_global}\n若某状态图确实无法产出，删除该占位并在正文用完整业务语言说清，不留欠账占位符。"
  fi
fi

exit 0
