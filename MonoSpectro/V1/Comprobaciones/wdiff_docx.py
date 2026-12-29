"""Word-level diff of two .tex bodies into a .docx (deleted: red strikethrough, inserted: blue underline).
Usage: python3 -I wdiff_docx.py OLD.tex NEW.tex OUT.docx"""
import difflib, re, sys
from docx import Document
from docx.shared import RGBColor, Pt
def body(f):
    t = open(f, encoding='utf8').read().split(r'\begin{document}')[1]
    t = re.sub(r'(?m)^\s*%.*$', '', t)
    return [p.split() for p in re.split(r'\n\s*\n', t) if p.strip()]
old, new = body(sys.argv[1]), body(sys.argv[2])
flat = lambda ps: [w for p in ps for w in p + ['¶']]
a, b = flat(old), flat(new)
doc = Document(); st = doc.styles['Normal']; st.font.name = 'Courier New'; st.font.size = Pt(9)
doc.add_heading('Diff orientativo EN: V1 recibida → V1 corregida', 1)
doc.add_paragraph('Rojo tachado = borrado; azul subrayado = añadido. ¶ = cambio de párrafo. Generado por wdiff_docx.py (latexdiff no disponible).')
p = doc.add_paragraph(); n_ins = n_del = 0
def emit(words, kind):
    global p
    for w in words:
        if w == '¶':
            if kind == 'eq': p = doc.add_paragraph(); continue
            w = '¶'
        r = p.add_run(w + ' ')
        if kind == 'del': r.font.strike = True; r.font.color.rgb = RGBColor(0xC0, 0, 0)
        if kind == 'ins': r.font.underline = True; r.font.color.rgb = RGBColor(0, 0x40, 0xC0)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == 'equal': emit(a[i1:i2], 'eq')
    if op in ('delete', 'replace'): emit(a[i1:i2], 'del'); n_del += i2 - i1
    if op in ('insert', 'replace'): emit(b[j1:j2], 'ins'); n_ins += j2 - j1
doc.save(sys.argv[3]); print(f"words deleted {n_del}, inserted {n_ins}, old {len(a)}, new {len(b)}")
assert n_del + n_ins > 0, "diff found no change"
