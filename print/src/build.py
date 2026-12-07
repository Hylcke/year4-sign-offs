"""Writes print/src/*.html from the procedure lists in index.html, so paper and app always match."""
import re, json, html
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(ROOT + '/index.html').read()
block = src[src.index('const PROCEDURES = {'):src.index('};', src.index('const PROCEDURES = {'))]
def group(name):
    m = re.search(name + r': \[(.*?)\n  \]', block, re.S)
    return re.findall(r"\['[^']+', '([^']+)'\]", m.group(1))
PRI, REQ, OTH = group('priority'), group('required'), group('others')
assert (len(PRI), len(REQ), len(OTH)) == (10, 9, 6)
e = html.escape

CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; color: #111; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1 { white-space: nowrap; font-size: 20pt; font-weight: 700; letter-spacing: -0.01em; }
h2 { font-size: 11pt; font-weight: 700; }
.note { font-size: 6.5pt; color: #555; font-weight: 400; margin-left: 6px; }
.row { display: grid; align-items: center; border-bottom: 0.6pt solid #d6d6d6; }
.name { font-size: 7.6pt; line-height: 1.25; padding-right: 6px; }
.box { border: 0.8pt solid #9a9a9a; border-radius: 4pt; position: relative; }
.box.comp { border: 1.6pt solid #111; }
.box span { position: absolute; left: 4pt; bottom: 2pt; font-size: 4.6pt; color: #888; }
.box span::before { content: ''; position: absolute; left: 0; right: -60%; bottom: 7pt; border-top: 0.5pt solid #bbb; }
.heads { display: grid; font-size: 7pt; font-weight: 700; text-align: center; margin: 4pt 0 2pt; }
.heads .comp { font-weight: 700; }
.line { display: inline-block; border-bottom: 0.7pt solid #111; height: 9pt; vertical-align: bottom; }
.lbl { font-size: 8pt; }
"""

def rows(names, n, cols, comp=False, h=24, gap=5):
    out = []
    for nm in names:
        boxes = ''.join('<div class="box%s" style="height:%dpt"><span>Date / initials</span></div>' % (' comp' if comp and i == n - 1 else '', h) for i in range(n))
        out.append('<div class="row" style="grid-template-columns:%s; padding:%dpt 0; column-gap:%dpt">' % (cols, gap, gap) +
                   '<div class="name">%s</div>%s</div>' % (e(nm), boxes))
    return ''.join(out)

def heads(cols, labels, gap=5):
    return '<div class="heads" style="grid-template-columns:%s; column-gap:%dpt"><span></span>%s</div>' % (cols, gap, ''.join('<span>%s</span>' % l for l in labels))

# ---------- A4 procedure sheet, portrait, one page ----------
PC = '1.55fr repeat(4, 0.62fr) 0.15fr 0.72fr'
def pri_rows(names, h):
    out = []
    for nm in names:
        b = ''.join('<div class="box" style="height:%dpt"><span>Date / initials</span></div>' % h for _ in range(4))
        out.append('<div class="row" style="grid-template-columns:%s; padding:4pt 0; column-gap:5pt"><div class="name">%s</div>%s<i></i><div class="box comp" style="height:%dpt"><span>Date / initials</span></div></div>' % (PC, e(nm), b, h))
    return ''.join(out)
half = lambda xs: (xs[:(len(xs) + 1) // 2], xs[(len(xs) + 1) // 2:])
RC = '1.6fr 0.62fr 0.62fr'
def two_col(names, label_note, h):
    a, b = half(names)
    col = lambda xs: heads(RC, ['1', '2']) + rows(xs, 2, RC, h=h)
    return '<div style="display:grid; grid-template-columns:1fr 1fr; column-gap:16pt">' + '<div>' + col(a) + '</div><div>' + col(b) + '</div></div>'

sheet = """<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Mandatory Procedures, A4 sheet</title><style>%s
@page { size: A4 portrait; margin: 12mm 13mm; }
.top { display: flex; align-items: baseline; gap: 14pt; margin-bottom: 8pt; }
.top .lbl { margin-left: 6pt; }
section { margin-top: 9pt; }
.foot { margin-top: 8pt; font-size: 6.5pt; color: #666; }
</style></head><body>
<div class="top"><h1>Mandatory Procedures</h1>
<span class="lbl">Name <span class="line" style="width:130pt"></span></span>
<span class="lbl">Block <span class="line" style="width:40pt"></span></span>
<span class="lbl">Year <span class="line" style="width:40pt"></span></span></div>
<section><h2>Priority <span class="note">4 attempts + 1 competency = 5 each</span></h2>
%s%s</section>
<section><h2>Required <span class="note">2 attempts each</span></h2>%s</section>
<section><h2>Others <span class="note">On the GMC list. No set number, not counted in the 68. Log if you want a record.</span></h2>%s</section>
<p class="foot">68 sign offs by the end of Year 5: 34 in Year 4, 34 in Year 5. Student-made aid, not an official record. Log every sign off on SPARK. hylcke.github.io/year4-sign-offs</p>
</body></html>""" % (CSS, heads(PC, ['1', '2', '3', '4', '', 'Competency']), pri_rows(PRI, 25), two_col(REQ, '', 22), two_col(OTH, '', 20))
open(ROOT + '/print/src/procedure-sheet-a4.html', 'w').write(sheet)

# ---------- A5 pocket booklet: A4 landscape, page 1 outside (notes | cover), page 2 inside upside down (Priority | Required + Others) ----------
notes = ''.join('<div style="border-bottom:0.6pt solid #bbb; height:19.5pt"></div>' for _ in range(22))
cover = """<div style="padding-top:8mm"><div style="border-top:2pt solid #111; margin-bottom:10pt"></div>
<h1 style="font-size:22pt; line-height:1.05; white-space:normal">Mandatory<br>Procedures</h1><p style="font-size:8pt; margin-top:8pt">Sign off log</p>
<p style="font-size:7pt; color:#555; margin-top:6pt">68 by the end of Year 5, 34 in Year 4</p>
<div style="position:absolute; left:11mm; right:11mm; bottom:14mm; display:grid; gap:15pt; font-size:7.5pt">
<div class="fl">Name <i></i></div>
<div class="fl">Section <i style="flex:0.6"></i> Year <i></i></div>
<div class="fl">If found, please return to <i></i></div>
<div class="fl"><i></i></div></div></div>"""
BP = '1.5fr repeat(4, 0.62fr) 0.1fr 0.75fr'
def bpri(names):
    out = []
    for nm in names:
        b = ''.join('<div class="box" style="height:22pt"><span>Date / initials</span></div>' for _ in range(4))
        out.append('<div class="row" style="grid-template-columns:%s; padding:3.5pt 0; column-gap:4pt"><div class="name">%s</div>%s<i></i><div class="box comp" style="height:22pt"><span>Date / initials</span></div></div>' % (BP, e(nm), b))
    return ''.join(out)
BR = '2.2fr 0.8fr 0.8fr'
booklet = """<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>Mandatory Procedures, pocket booklet</title><style>%s
@page { size: A4 landscape; margin: 0; }
.sheet { width: 297mm; height: 210mm; display: grid; grid-template-columns: 1fr 1fr; position: relative; page-break-after: always; overflow: hidden; }
.sheet:last-child { page-break-after: auto; }
.half { position: relative; padding: 10mm 11mm 9mm; }
.fold::before, .fold::after { content: ''; position: absolute; left: 50%%; width: 0; height: 4mm; border-left: 0.5pt solid #999; }
.fold::before { top: 0; } .fold::after { bottom: 0; }
.flip { transform: rotate(180deg); }
.fl { display: flex; align-items: flex-end; gap: 6pt; }
.fl i { flex: 1; border-bottom: 0.7pt solid #111; height: 9pt; }
.half h2 { margin-bottom: 2pt; }
.name { font-size: 7pt; }
</style></head><body>
<div class="sheet fold"><div class="half"><h2 style="margin-bottom:8pt">Notes</h2>%s</div><div class="half">%s</div></div>
<div class="sheet fold flip">
<div class="half"><h2>Priority <span class="note">4 attempts + 1 competency</span></h2>%s%s</div>
<div class="half"><h2>Required <span class="note">2 attempts each</span></h2>%s%s
<h2 style="margin-top:9pt">Others <span class="note">no set number, not counted</span></h2>%s%s</div>
</div></body></html>""" % (CSS, notes, cover, heads(BP, ['1', '2', '3', '4', '', 'Comp.'], 4), bpri(PRI),
    heads(BR, ['1', '2']), rows(REQ, 2, BR, h=18, gap=4), heads(BR, ['1', '2']), rows(OTH, 2, BR, h=16, gap=4))
open(ROOT + '/print/src/pocket-booklet-a5.html', 'w').write(booklet)
print('written', len(PRI), len(REQ), len(OTH))
