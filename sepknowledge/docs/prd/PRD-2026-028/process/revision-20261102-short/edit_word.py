from pathlib import Path
from difflib import SequenceMatcher
from xml.sax.saxutils import escape
import sys, re, copy, json, shutil, subprocess
from datetime import datetime, timezone

sys.path.append('/Users/cuizhaoming1/Library/Python/3.9/lib/python/site-packages')
skill = Path(sys.argv[1])
sys.path.insert(0, str(skill))
from scripts.document import Document, DocxXMLEditor
from defusedxml import minidom

work = Path(sys.argv[2])
old_md = work / 'baseline-v1.2/final.md'
new_md = work / 'candidate.md'

def plain(s):
    return s.replace('**', '').replace('`', '')

def parse(md):
    blocks = []
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [plain(x.strip()) for x in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?', x) for x in cells):
                    rows.append(cells)
                i += 1
            blocks.append(('table', rows))
            continue
        if line.startswith('### '): kind, text = 'Heading2', line[4:]
        elif line.startswith('## '): kind, text = 'Heading1', line[3:]
        elif line.startswith('# '): kind, text = 'Title', line[2:]
        elif line.startswith('- '): kind, text = 'bullet', line[2:]
        elif re.match(r'^\d+\. ', line): kind, text = 'number', re.sub(r'^\d+\. ', '', line)
        else: kind, text = 'text', line
        blocks.append((kind, plain(text)))
        i += 1
    return blocks

def text(n):
    return ''.join(c.data for t in n.getElementsByTagName('w:t') for c in t.childNodes if c.nodeType in (c.TEXT_NODE, c.CDATA_SECTION_NODE))

def children(n, tag=None):
    return [x for x in n.childNodes if x.nodeType == x.ELEMENT_NODE and (tag is None or x.tagName == tag)]

def p_kind(p):
    styles = p.getElementsByTagName('w:pStyle')
    style = styles[0].getAttribute('w:val') if styles else ''
    nums = p.getElementsByTagName('w:numId')
    if style in ('Title', 'Heading1', 'Heading2'): return style
    if nums: return 'number' if nums[0].getAttribute('w:val') == '3' else 'bullet'
    return 'text'

def blocks_from_body(body):
    result, nodes = [], []
    for n in children(body):
        if n.tagName == 'w:p' and text(n):
            result.append((p_kind(n), text(n))); nodes.append(n)
        elif n.tagName == 'w:tbl':
            rows = [[text(c) for c in children(r, 'w:tc')] for r in children(n, 'w:tr')]
            result.append(('table', rows)); nodes.append(n)
    return result, nodes

old_blocks, new_blocks = parse(old_md.read_text()), parse(new_md.read_text())
doc = Document(str(work / 'word-unpacked'), author='Zero', initials='Z', track_revisions=True, rsid='7112D4D1')
ed = doc['word/document.xml']
body = ed.dom.getElementsByTagName('w:body')[0]
actual, nodes = blocks_from_body(body)
if actual != old_blocks:
    mismatches = [{'index': i, 'word': x, 'markdown': y} for i, (x, y) in enumerate(zip(actual, old_blocks)) if x != y]
    print(json.dumps({'word_blocks': len(actual), 'markdown_blocks': len(old_blocks), 'mismatches': mismatches}, ensure_ascii=False, indent=2))
    raise AssertionError('原Word与原Markdown正文不一致，停止修改')
templates = {k: n.cloneNode(True) for (k, _), n in zip(actual, nodes) if k != 'table'}
templates['text'] = nodes[3].cloneNode(True)
changes = 0

def save_revision():
    tracked = list(ed.dom.getElementsByTagName('w:ins')) + list(ed.dom.getElementsByTagName('w:del'))
    next_id = max([int(n.getAttribute('w:id')) for n in tracked if n.hasAttribute('w:id')] + [0]) + 1
    for n in tracked:
        if not n.hasAttribute('w:id'):
            n.setAttribute('w:id', str(next_id)); next_id += 1
        if not n.hasAttribute('w:author'): n.setAttribute('w:author', 'Zero')
    doc.save(str(work / 'word-redlined-unpacked'))

def run_xml(run, s, deleted=False):
    if not s: return ''
    clone = run.cloneNode(True)
    for c in list(clone.childNodes):
        if c.nodeType == c.ELEMENT_NODE and c.tagName != 'w:rPr': clone.removeChild(c)
    tag = 'w:delText' if deleted else 'w:t'
    t = clone.ownerDocument.createElement(tag)
    t.setAttribute('xml:space', 'preserve')
    t.appendChild(clone.ownerDocument.createTextNode(s))
    clone.appendChild(t)
    return clone.toxml()

def replace_text(p, new_text):
    global changes
    old_text = text(p)
    if old_text == new_text: return
    runs = children(p, 'w:r')
    assert runs and not p.getElementsByTagName('w:ins') and not p.getElementsByTagName('w:del')
    spans, cursor = [], 0
    for r in runs:
        s = text(r); spans.append((cursor, cursor + len(s), r)); cursor += len(s)
    assert cursor == len(old_text)
    def slice_xml(a, b, deleted=False):
        return ''.join(run_xml(r, old_text[max(a,l):min(b,h)], deleted) for l,h,r in spans if h>a and l<b)
    inner = ''
    for op,a,b,c,d in SequenceMatcher(None, old_text, new_text, autojunk=False).get_opcodes():
        if op == 'equal': inner += slice_xml(a,b)
        else:
            if a != b: inner += '<w:del>' + slice_xml(a,b,True) + '</w:del>'
            if c != d:
                style_run = next((r for l,h,r in spans if l<=a<h), runs[-1])
                inner += '<w:ins>' + run_xml(style_run,new_text[c:d]) + '</w:ins>'
    props = ''.join(x.toxml() for x in children(p, 'w:pPr'))
    ed.replace_node(p, '<w:p>' + props + inner + '</w:p>')
    changes += 1
    if changes % 10 == 0: save_revision()

def new_paragraph(kind, value):
    base = templates[kind]
    props = ''.join(x.toxml() for x in children(base, 'w:pPr'))
    r = children(base, 'w:r')[0]
    return DocxXMLEditor.suggest_paragraph('<w:p>' + props + run_xml(r,value) + '</w:p>')

def key(block, table_index):
    return ('table', table_index) if block[0] == 'table' else block

def keys(blocks):
    out, count = [], 0
    for b in blocks:
        out.append(key(b,count))
        if b[0] == 'table': count += 1
    return out

for op,a,b,c,d in SequenceMatcher(None,keys(old_blocks),keys(new_blocks),autojunk=False).get_opcodes():
    if op == 'equal':
        for i,j in zip(range(a,b),range(c,d)):
            if old_blocks[i][0] == 'table':
                rows = children(nodes[i], 'w:tr')
                assert len(rows) == len(new_blocks[j][1])
                for row, values in zip(rows,new_blocks[j][1]):
                    cells = children(row,'w:tc'); assert len(cells)==len(values)
                    for cell,value in zip(cells,values):
                        ps = children(cell,'w:p'); assert len(ps)==1
                        replace_text(ps[0],value)
        continue
    old_idx, new_idx = list(range(a,b)), list(range(c,d))
    assert all(old_blocks[i][0]!='table' for i in old_idx)
    assert all(new_blocks[i][0]!='table' for i in new_idx)
    paired = min(len(old_idx),len(new_idx))
    anchor = nodes[b] if b < len(nodes) else children(body,'w:sectPr')[0]
    for oi,ni in zip(old_idx[:paired],new_idx[:paired]):
        if old_blocks[oi][0] == new_blocks[ni][0]:
            replace_text(nodes[oi],new_blocks[ni][1])
        else:
            ed.insert_before(nodes[oi],new_paragraph(*new_blocks[ni]))
            ed.suggest_deletion(nodes[oi]); changes += 2
    for oi in old_idx[paired:]:
        ed.suggest_deletion(nodes[oi]); changes += 1
    for ni in new_idx[paired:]:
        ed.insert_before(anchor,new_paragraph(*new_blocks[ni])); changes += 1

save_revision()
tracked = work / '028-v1.3-修订留痕.docx'
subprocess.run([sys.executable,str(skill/'ooxml/scripts/pack.py'),str(work/'word-redlined-unpacked'),str(tracked)],check=True)
# 阅读版接受本次修订；修订留痕与v1.3原稿单独保留。
clean = work / 'word-clean-unpacked'
assert not clean.exists(), '不覆盖已存在的清理目录'
shutil.copytree(work/'word-redlined-unpacked',clean)
xpath = clean/'word/document.xml'
xml = minidom.parse(str(xpath))
for p in list(xml.getElementsByTagName('w:p')):
    props=children(p,'w:pPr')
    if props and any(r.getElementsByTagName('w:del') for r in children(props[0],'w:rPr')):
        p.parentNode.removeChild(p)
for n in list(xml.getElementsByTagName('w:del')):
    n.parentNode.removeChild(n)
for n in list(xml.getElementsByTagName('w:ins')):
    parent=n.parentNode
    for child in list(n.childNodes): parent.insertBefore(child,n)
    parent.removeChild(n)
xpath.write_bytes(xml.toxml(encoding='UTF-8'))
settings=clean/'word/settings.xml'
sx=minidom.parse(str(settings))
for n in list(sx.getElementsByTagName('w:trackRevisions')): n.parentNode.removeChild(n)
settings.write_bytes(sx.toxml(encoding='UTF-8'))
clean_blocks,_=blocks_from_body(xml.getElementsByTagName('w:body')[0])
assert clean_blocks == new_blocks, '接受修订后Word与候选稿不一致'
core_path = clean / 'docProps/core.xml'
core = minidom.parse(str(core_path))
for tag, value in [('dc:description', 'PRD-2026-028 v1.3 待评审'), ('cp:lastModifiedBy', 'Zero'), ('cp:revision', '3'), ('dcterms:modified', datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'))]:
    node = core.getElementsByTagName(tag)[0]
    for child in list(node.childNodes): node.removeChild(child)
    node.appendChild(core.createTextNode(value))
core_path.write_bytes(core.toxml(encoding='UTF-8'))
output=work/'028-v1.3-阅读版.docx'
subprocess.run([sys.executable,str(skill/'ooxml/scripts/pack.py'),str(clean),str(output)],check=True)
(work/'word-text-validation.json').write_text(json.dumps({'baseline_match':True,'tracked_change_batches':'每10处校验及最终校验','changed_paragraphs_or_cells':changes,'accepted_text_matches_candidate':True,'table_counts':[len(v) for k,v in new_blocks if k=='table'],'tracked_docx':str(tracked),'clean_docx':str(output)},ensure_ascii=False,indent=2)+'\n')
print(output)
