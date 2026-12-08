#!/usr/bin/env python3
"""能力全景图指针有效性校验（capability-graph.yaml v0.3 八闸）。

两段式指针格式： "<文件> <锚段 ## 或 ###...> →<定位符段>"
校验：锚段标题逐字存在 + 定位符关键词逐字存在（优先锚章节内）+ 类名lint + arch覆盖 +
      跨层链路可达 + 待补诚实闸 + 前端档案存在 + 索引一致。

用法： python3 validate-capability-graph.py [capability-graph.yaml]
退出码：0=全过（warning 不阻塞），1=有 hard error（假锚等）。
"""
import sys, os, re, yaml

ARCH_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../architecture
WARN = "⚠️"
CLASS_RE = re.compile(r'[A-Z][a-zA-Z0-9]*(Impl|Service|Api|Handler|Job|Factory|Helper)\b|check[A-Z][a-zA-Z0-9]*')

errors, warnings = [], []
def err(cap, msg): errors.append(f"[{cap}] {msg}")
def warn(cap, msg): warnings.append(f"[{cap}] {msg}")

# 目标文件缓存：路径 -> (全文, {标题行文本集合})
_cache = {}
def load(relpath):
    if relpath in _cache: return _cache[relpath]
    p = os.path.join(ARCH_DIR, relpath)
    if not os.path.isfile(p):
        _cache[relpath] = (None, None); return _cache[relpath]
    text = open(p, encoding='utf-8').read()
    titles = set()
    for line in text.splitlines():
        if line.startswith('#'):  # markdown 标题行
            titles.add(line.lstrip('#').strip())
    _cache[relpath] = (text, titles); return _cache[relpath]

def section_text(text, anchor):
    """取 anchor 标题所在章节的正文（到下一个同级或更高级标题为止）。找不到返回全文。"""
    lines = text.splitlines()
    start = None; level = None
    for i, ln in enumerate(lines):
        m = re.match(r'^(#+)\s+(.*)', ln)
        if m and m.group(2).strip() == anchor:
            start = i; level = len(m.group(1)); break
    if start is None: return text
    end = len(lines)
    for j in range(start+1, len(lines)):
        m = re.match(r'^(#+)\s+', lines[j])
        if m and len(m.group(1)) <= level:
            end = j; break
    return '\n'.join(lines[start:end])

# 指针解析： "<file> <anchors...> →<locator>" ；file 以 .md 结尾
PTR_RE = re.compile(r'^\s*([^\s]+\.md)\s+(.*)$')
def parse_pointer(s):
    m = PTR_RE.match(s)
    if not m: return None
    relpath, rest = m.group(1), m.group(2)
    # 拆锚段与定位符（→ 或 :）
    if '→' in rest:
        anchor_part, locator = rest.split('→', 1)
    elif ':' in rest:
        anchor_part, locator = rest.split(':', 1)
    else:
        anchor_part, locator = rest, ''
    anchors = re.findall(r'#{2,4}\s*[^#/]+', anchor_part)
    anchors = [a.replace('#', '').strip() for a in anchors] if anchors else []
    return relpath, anchors, locator.strip()

def has_warn_tag(s): return WARN in s

def check_pointer(cap, s, is_frontend=False):
    parsed = parse_pointer(s)
    if not parsed:
        # 非文件型指针（如 thinking-factors 纯关键词），跳过锚校验但记 info
        return
    relpath, anchors, locator = parsed
    text, titles = load(relpath)
    if text is None:
        if has_warn_tag(s): warn(cap, f"前端档案不存在但已标{WARN}: {relpath}")
        else: err(cap, f"目标文件不存在且未标{WARN}[待建]: {relpath}")
        return
    # 闸1 锚段存在
    for a in anchors:
        a_clean = re.split(r'[（(]', a)[0].strip()  # 容忍标题带括号后缀
        if not any(a == t or a_clean == re.split(r'[（(]', t)[0].strip() or a in t for t in titles):
            if has_warn_tag(s): warn(cap, f"锚标题未找到(已标{WARN}): '{a}' in {relpath}")
            else: err(cap, f"锚标题不存在: '{a}' in {relpath}")
    # 闸2 定位符存在（逐字，优先章节内）
    if locator:
        # 提取定位符里的业务语言关键词（『』中文引号 + →行:X 的行名）
        kws = re.findall(r'[『「]([^』」]+)[』」]', locator)
        rowkw = re.findall(r'行[:：]\s*([^\s/(（]+)', locator)
        kws += rowkw
        scope = section_text(text, anchors[0]) if anchors else text
        for kw in kws:
            kw = kw.strip()
            if not kw: continue
            if kw not in text:
                if has_warn_tag(s): warn(cap, f"定位符未找到(已标{WARN}): '{kw}' in {relpath}")
                else: err(cap, f"定位符不存在(假锚): '{kw}' in {relpath}")
            elif kw not in scope:
                warn(cap, f"定位符在文件内但不在所锚章节内: '{kw}' ({relpath} ## {anchors[0] if anchors else '?'})")
    # 闸3 类名 lint
    for cm in CLASS_RE.finditer(locator):
        token = cm.group(0)
        if token not in text and not has_warn_tag(s):
            err(cap, f"定位符含裸类名/方法名且目标文件无此token: '{token}' in {relpath}")

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ARCH_DIR, 'capability-graph.yaml')
    doc = yaml.safe_load(open(path, encoding='utf-8'))
    caps = doc.get('capabilities', {})
    for cap, node in caps.items():
        arch = node.get('arch', []) or []
        backend = node.get('backend', []) or []
        # 逐条 backend 指针
        backend_files = []
        for s in backend:
            check_pointer(cap, s)
            p = parse_pointer(s)
            if p: backend_files.append((p[0], s))
        # 闸4 arch 覆盖
        for sysname in arch:
            hit = False
            for relpath, s in backend_files:
                base = os.path.basename(relpath).replace('.md', '')
                if sysname == base or sysname in relpath or sysname in s:
                    hit = True; break
                # jd-sep 允许由 cross-calls Path A 覆盖
                if sysname == 'jd-sep' and 'cross-calls' in relpath and ('Path A' in s or '老链路' in s):
                    hit = True; break
            if not hit:
                warn(cap, f"arch '{sysname}' 无对应 backend 指针覆盖")
        # 闸5 跨层链路可达（both/multi 需 cross-calls 指针）
        if len(arch) >= 2:
            if not any('cross-calls' in relpath for relpath, _ in backend_files):
                warn(cap, f"arch 跨系统({arch}) 但无 cross-calls 链路指针")
        # 前端指针
        for endname, fe in (node.get('frontends', {}) or {}).items():
            if not isinstance(fe, dict): continue
            if fe.get('kind') == 'none': continue
            ref = fe.get('ref', '')
            note = fe.get('note', '')
            check_pointer(cap, ref + ' ' + note, is_frontend=True)
        # risk 指针（软校验，只查文件型的锚）
        for s in node.get('risk', []) or []:
            if parse_pointer(s): check_pointer(cap, s)

    # 闸8 索引一致
    slugs = set(caps.keys())
    referenced = set()
    for idxname in ('by_page', 'by_intent', 'by_term', 'by_backend'):
        idx = doc.get('indexes', {}).get(idxname, {}) or {}
        for key, val in idx.items():
            capids = val.get('caps', []) if isinstance(val, dict) else val
            for cid in (capids or []):
                if cid not in slugs:
                    warn('index', f"{idxname}['{key}'] 指向不存在的能力 slug: {cid}")
                else:
                    referenced.add(cid)
            if idxname == 'by_backend' and CLASS_RE.search(str(key)):
                warn('index', f"by_backend 键含裸类名: '{key}'（应用业务语言键）")
    # 闸9 反查可达（C1 卡点2 教训：stock-append-task 曾只加节点体没回填 indexes，
    # 节点体质量再高也按 loader 第10步指令不可达 = 死内容）
    unreachable = slugs - referenced
    for slug in sorted(unreachable):
        warn('index', f"能力 slug '{slug}' 未被任何 indexes 条目引用——节点体按指令不可达，请在 by_intent/by_page/by_term/by_backend 回填")

    print(f"能力节点数: {len(caps)}  |  hard error: {len(errors)}  |  warning: {len(warnings)}")
    if warnings:
        print("\n--- WARNINGS (不阻塞，多为 ⚠️[待补/待建] 或章节外命中) ---")
        for w in warnings: print("  ", w)
    if errors:
        print("\n--- HARD ERRORS (假锚/断链，必须修) ---")
        for e in errors: print("  ", e)
        return 1
    print("\n✅ 全部指针过闸（含 warning 的为诚实标注的待补项）")
    return 0

if __name__ == '__main__':
    sys.exit(main())
