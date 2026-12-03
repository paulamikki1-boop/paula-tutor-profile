#!/usr/bin/env python3
"""Make the Shopee listing images (1080 x 1080 PNG) for a built study pack.

    python3 tools/study-pack/listing_images.py <pack folder> --web <a personal web copy .html> --out <folder outside repo>

<pack folder> is the IGCSE-<Subject>-Study-Pack folder made by build_study_pack.py; --web is a copy made with
make_offline.py (use a placeholder buyer such as "Your Name", because the image shows the personal banner).

Writes:
  1-cover.png          title, syllabus, the four formats, author line
  2-contents.png       every section in the pack (+ a banner with the past-paper question count)
  3-sample-compact.png a real page from the Compact Revision Notes PDF
  4-sample-detailed.png a real page (with a diagram) from a Detailed Notes PDF
  5-sample-obsidian.png the matching Obsidian note, shown in an Obsidian-style window
  6-sample-interactive.png the personal web copy: banner with the buyer's name + a past-paper question with its answer
Everything shown is taken from the pack itself, so the samples are always honest. Needs pymupdf, markdown,
Playwright + Chromium (node).
"""
import argparse, base64, html, json, math, os, re, subprocess, sys, tempfile
import pymupdf as fitz
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
FONTS = os.path.join(REPO, 'tools', 'offline-edition', 'fonts')

ap = argparse.ArgumentParser()
ap.add_argument('pack')
ap.add_argument('--web', required=True, help='a personal web copy made with make_offline.py')
ap.add_argument('--out', required=True)
a = ap.parse_args()
PACK, OUT = os.path.abspath(a.pack), os.path.abspath(a.out)
if OUT == REPO or OUT.startswith(REPO + os.sep):
    sys.exit('--out must be outside the repository')
os.makedirs(OUT, exist_ok=True)
work = tempfile.mkdtemp(prefix='listing-')

readme = open(os.path.join(PACK, 'READ ME FIRST.txt')).read()
m = re.search(r'Cambridge IGCSE (.+?) (0\d{3})\s+·\s+(\S+) syllabus', readme)
SUBJECT, CODE, YEARS = m.group(1), m.group(2), m.group(3)
compact = next(os.path.join(PACK, f) for f in os.listdir(PACK) if f.endswith('Compact Revision Notes.pdf'))
ddir = next(os.path.join(PACK, f) for f in os.listdir(PACK) if f.endswith('Detailed Notes'))
vault = next(os.path.join(PACK, f) for f in os.listdir(PACK) if f.endswith('Obsidian Vault'))
dpdfs = sorted(f for f in os.listdir(ddir) if f.endswith('.pdf'))
cdoc = fitz.open(compact)
toc = cdoc.get_toc()
CPAGES = len(cdoc)
DPAGES = sum(len(fitz.open(os.path.join(ddir, f))) for f in dpdfs)
NOTES = len([f for f in os.listdir(vault) if f.endswith('.md')])
web = open(a.web).read()
PPQ = web.count('class="pp-ref"')

def b64(path):
    return base64.b64encode(open(path, 'rb').read()).decode()
def font(n):
    return b64(os.path.join(FONTS, n))
def topic_name(t):
    return re.sub(r'^\d+\s+', '', re.sub(r':.*$', '', t)).strip()

# ------------------------------------------------------------------ pick the sample pages
# compact: the start page of a topic in the middle of the book
mid = toc[len(toc) // 2] if toc else [1, '', 3]
cpage = mid[2] - 1
# detailed + obsidian: a topic (nearest the middle) whose note has a diagram; show the page with that diagram
vault_notes = sorted(f[:-3] for f in os.listdir(vault) if re.match(r'\d\d ', f) and f.endswith('.md') and not f.startswith('00 '))
def first_figure(name):
    txt = open(os.path.join(vault, name + '.md')).read()
    mm = re.search(r'!\[\[[^\]]+\]\]\n\*(.+?)\*\n', txt)
    return re.sub(r'<[^>]+>', '', mm.group(1)) if mm else None
order = sorted(vault_notes, key=lambda n: abs(vault_notes.index(n) - len(vault_notes) // 2))
SAMPLE_TOPIC, caption = next(((n, first_figure(n)) for n in order if first_figure(n) and os.path.exists(os.path.join(ddir, n + '.pdf'))),
                             (vault_notes[0], None))
dfile = SAMPLE_TOPIC + '.pdf'
dd = fitz.open(os.path.join(ddir, dfile))
dpage, cap_rect = 1, None
if caption:
    key = re.sub(r'\s+', ' ', caption)[:38]
    for i in range(1, len(dd)):
        hits = dd[i].search_for(key)
        if hits:
            dpage, cap_rect = i, hits[0]; break

def render_pdf(path, page, out, crop=0.64, anchor=None):
    pg = fitz.open(path)[page]
    r = pg.rect
    h = r.height * crop
    top = 0 if anchor is None else max(0, min(anchor.y1 + 40 - h, r.height - h))
    pg.get_pixmap(dpi=170, clip=fitz.Rect(0, top, r.width, top + h)).save(out)
render_pdf(compact, cpage, os.path.join(work, 'compact.png'))
render_pdf(os.path.join(ddir, dfile), dpage, os.path.join(work, 'detailed.png'), anchor=cap_rect)

# obsidian: the same topic's note rendered in an Obsidian-like window
md_path = os.path.join(vault, SAMPLE_TOPIC + '.md')
md = open(md_path).read()
md = re.sub(r'!\[\[([^\]]+)\]\]', lambda mm: f'![]({os.path.join(vault, "assets", mm.group(1))})', md)
md = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', r'<span class="wl">\2</span>', md)
md = re.sub(r'\[\[([^\]]+)\]\]', r'<span class="wl">\1</span>', md)
md = re.sub(r'(?<![\w&])#(supplement)\b', r'<span class="tag">#\1</span>', md)
def callouts(text):
    out, lines, i = [], text.split('\n'), 0
    while i < len(lines):
        mm = re.match(r'> \[!(\w+)\]\s*(.*)', lines[i])
        if mm:
            body = []
            i += 1
            while i < len(lines) and lines[i].startswith('>'):
                body.append(lines[i][1:].lstrip()); i += 1
            out.append(f'<div class="callout {mm.group(1)}"><div class="ct">{html.escape(mm.group(2) or mm.group(1).title())}</div>'
                       + markdown.markdown('\n'.join(body), extensions=['tables']) + '</div>')
            continue
        out.append(lines[i]); i += 1
    return '\n'.join(out)
body = markdown.markdown(callouts(md), extensions=['tables', 'md_in_html'])
body = body.replace('<img src="/', '<img src="file:///')
files = sorted(f[:-3] for f in os.listdir(vault) if f.endswith('.md'))
tree = ''.join(f'<div class="f{" on" if f == SAMPLE_TOPIC else ""}">{html.escape(f)}</div>' for f in files)
OBS = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'DM Sans';font-weight:100 1000;src:url(data:font/woff2;base64,{font('DMSans-latin-var.woff2')})}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{width:1000px;height:820px;font-family:'DM Sans',sans-serif;background:#fff;color:#2e3338;display:flex;overflow:hidden}}
.side{{width:250px;background:#f6f6f6;border-right:1px solid #e3e3e3;padding:14px 10px;font-size:13px;color:#5c5c5c}}
.side .vt{{font-weight:700;color:#2e3338;margin:4px 6px 10px;font-size:13.5px}} .f{{padding:5px 8px;border-radius:5px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.f.on{{background:#e4e0f6;color:#2e3338}} .main{{flex:1;padding:26px 44px;overflow:hidden;height:820px}}
.tab{{font-size:12.5px;color:#888;margin-bottom:18px}} h1{{font-size:28px;margin:0 0 10px}} h2{{font-size:20px;margin:22px 0 8px}} h3{{font-size:16.5px;margin:16px 0 6px}}
p,li{{font-size:14.5px;line-height:1.6;margin:6px 0}} ul,ol{{padding-left:22px}} em{{color:#5c5c5c}} strong{{color:#1f2328}}
.wl{{color:#7b5fd6;text-decoration:underline;text-decoration-color:#cbbff0}} .tag{{background:#ece8fb;color:#6a4fd1;border-radius:10px;padding:1px 8px;font-size:12.5px}}
.callout{{border-radius:6px;padding:10px 14px;margin:12px 0;background:#eef4ff;border-left:4px solid #4a8bdf}} .callout .ct{{font-weight:700;font-size:13.5px;margin-bottom:4px;color:#2f6fc7}}
.callout.warning{{background:#fff4e8;border-color:#e8922f}} .callout.warning .ct{{color:#c06c14}} .callout.example{{background:#f3effd;border-color:#8a6be0}} .callout.example .ct{{color:#6a4fd1}}
.callout.tip{{background:#e9f8f3;border-color:#2bb38a}} .callout.tip .ct{{color:#16835f}}
table{{border-collapse:collapse;margin:10px 0;font-size:13.5px}} td,th{{border:1px solid #ddd;padding:5px 8px;text-align:left}} img{{max-width:460px;display:block;margin:8px 0}}
</style></head><body><div class="side"><div class="vt">{html.escape(os.path.basename(vault)[2:])}</div>{tree}</div>
<div class="main"><div class="tab">{html.escape(SAMPLE_TOPIC)}</div>{body}</div></body></html>'''
open(os.path.join(work, 'obsidian.html'), 'w').write(OBS)

# ------------------------------------------------------------------ the 1080 x 1080 cards
CSS = f'''@font-face{{font-family:'DM Sans';font-weight:100 1000;src:url(data:font/woff2;base64,{font('DMSans-latin-var.woff2')})}}
@font-face{{font-family:'DM Mono';src:url(data:font/woff2;base64,{font('DMMono-500.woff2')})}}
*{{box-sizing:border-box;margin:0;padding:0}} body{{width:1080px;height:1080px;font-family:'DM Sans';color:#0a1628;
background:radial-gradient(circle at 85% 10%,rgba(74,144,217,.35),transparent 45%),radial-gradient(circle at 5% 75%,rgba(10,123,94,.16),transparent 45%),#f5f7fb;padding:84px;position:relative;overflow:hidden}}
.k{{font-family:'DM Mono';font-size:24px;letter-spacing:.08em;text-transform:uppercase;color:#2563eb}}
h1{{font-size:86px;line-height:.98;letter-spacing:-.04em;margin:20px 0 18px}} h1 span,h2 span{{background:linear-gradient(90deg,#2563eb,#4a90d9);-webkit-background-clip:text;color:transparent}}
h2{{font-size:58px;line-height:1.02;letter-spacing:-.03em;margin:14px 0 10px}}
p{{font-size:30px;color:#46546a;line-height:1.35}} p.s{{font-size:26px}}
.cards{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:40px}} .c{{background:#fff;border:2px solid #e1e7f0;border-radius:26px;padding:22px 26px}}
.c b{{display:block;font-size:30px;margin:10px 0 6px}} .c span{{font-size:22px;color:#5d6b80;line-height:1.3;display:block}} .c i{{font-style:normal;font-family:'DM Mono';color:#2563eb;font-size:22px}}
.c.hi{{border-color:#4a90d9;background:#e8f0fe}}
.by{{position:absolute;left:84px;bottom:70px;font-size:26px}} .by small{{display:block;color:#5d6b80;font-size:21px;margin-top:4px}}
.badge{{position:absolute;right:84px;bottom:66px;background:#0a1628;color:#fff;border-radius:22px;padding:18px 26px;font-size:26px;font-weight:700}}
ol{{list-style:none;columns:2;column-gap:24px;margin-top:24px}} li{{break-inside:avoid;background:#fff;border:2px solid #e1e7f0;border-radius:16px;display:flex;gap:12px}} li em{{font-style:normal;font-family:'DM Mono';color:#2563eb}}
.ban{{margin-top:6px;background:#0a1628;color:#fff;border-radius:18px;padding:16px 20px;font-size:24px}}
.shot{{position:absolute;left:84px;right:84px;bottom:0;top:{{TOP}}px;border-radius:24px 24px 0 0;overflow:hidden;border:2px solid #d5deeb;border-bottom:0;background:#fff;box-shadow:0 30px 60px -20px rgba(10,22,40,.35)}}
.shot img{{width:100%;display:block}} .pill{{position:absolute;right:84px;top:84px;background:#fff;border:2px solid #e1e7f0;border-radius:999px;padding:10px 18px;font-family:'DM Mono';font-size:20px;color:#5d6b80}}'''

def card(name, inner, top=None):
    path = os.path.join(work, name + '.html')
    open(path, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS.replace("{TOP}", str(top or 0))}</style></head><body>{inner}</body></html>')
    return path

ppfmt = f'Works offline · {PPQ} past-paper questions with model answers' if PPQ else 'Works offline · your own named copy'
cards = []
cards.append(('1-cover', card('1-cover', f'''<div class="k">Cambridge IGCSE {CODE} · {YEARS}</div>
<h1>IGCSE <span>{html.escape(SUBJECT)}</span><br>Study Pack</h1>
<p>Exam-focused notes for every topic{", an exam guide" if any("Exam Guide" in t[1] for t in toc) else ""}{", illustrated worked examples" if any("Illustrated" in t[1] for t in toc) else ""}{" and topical past papers" if PPQ else ""}.</p>
<div class="cards"><div class="c"><i>01</i><b>Compact PDF</b><span>All topics in one file · {CPAGES} pages</span></div>
<div class="c"><i>02</i><b>Detailed PDFs</b><span>One per topic · {len(dpdfs)} files</span></div>
<div class="c"><i>03</i><b>Obsidian notes</b><span>Linked, editable notes</span></div>
<div class="c hi"><i>04</i><b>Interactive notes</b><span>{ppfmt}</span></div></div>
<div class="by">Written by Paula<small>IGCSE &amp; A Level Tutor · 9A* IGCSE, 3A* A Level</small></div><div class="badge">Digital download</div>''')))
n = len(toc)
rows = math.ceil(n / 2)
fs = 23 if rows <= 7 else (20 if rows <= 9 else (17 if rows <= 11 else 15))
pad = 11 if rows <= 7 else (8 if rows <= 9 else 5)
items = ''.join(f'<li style="font-size:{fs}px;padding:{pad}px 16px;margin-bottom:{pad}px"><em>{t[1][:2]}</em>{html.escape(topic_name(t[1]))}</li>' for t in toc)
cards.append(('2-contents', card('2-contents', f'''<div class="k">What's covered</div><h2 style="font-size:{64 if rows <= 7 else 54}px">Every topic in the<br><span>{YEARS} syllabus</span></h2>
<ol>{items}</ol>''' + (f'<div class="ban"><b>+ {PPQ} topical past-paper questions</b> with full-mark model answers, sorted by topic (interactive version)</div>' if PPQ else ''))))
samples = [
    ('3-sample-compact', 'compact.png', 'Sample · 01 Compact PDF', 'Every topic in one file', f'{CPAGES} pages · contents with links · printable'),
    ('4-sample-detailed', 'detailed.png', 'Sample · 02 Detailed PDFs', 'One spacious PDF per topic', f'{len(dpdfs)} files · {DPAGES} pages · diagrams · great on a tablet'),
    ('5-sample-obsidian', 'obsidian.png', 'Sample · 03 Obsidian notes', 'Linked notes you can edit', f'{NOTES} notes · diagrams · tags · tick-box checklists'),
    ('6-sample-interactive', 'interactive.png', 'Sample · 04 Interactive notes', 'Your own named copy',
     (f'Works offline · {PPQ} past-paper questions · “Show answer”' if PPQ else 'Works offline · every topic · diagrams')),
]
for name, img, kick, title, sub in samples:
    cards.append((name, card(name, f'''<div class="k">{kick}</div><h2>{title}</h2><p class="s">{sub}</p>
<div class="shot"><img src="file://{os.path.join(work, img)}"></div>''', top=330)))

# ------------------------------------------------------------------ screenshots (node + Playwright)
NODE = r'''
const { chromium } = require('playwright');
const [work, webPath, outDir, cardsJson] = process.argv.slice(2);
const cards = JSON.parse(cardsJson);
(async () => {
  const b = await chromium.launch();
  // Obsidian-style window
  let p = await b.newPage({ viewport: { width: 1000, height: 820 }, deviceScaleFactor: 2 });
  await p.goto('file://' + work + '/obsidian.html'); await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => { const img = document.querySelector('.main img'); if (!img) return;
    let h = img; while (h && !/^H[23]$/.test(h.tagName)) h = h.previousElementSibling || h.parentElement;
    const m = document.querySelector('.main'); const t = (h || img).getBoundingClientRect().top - m.getBoundingClientRect().top;
    if (t > 500) m.scrollTop = t - 20; });
  await p.screenshot({ path: work + '/obsidian.png' }); await p.close();
  // personal web copy: a past-paper question with its answer shown
  p = await b.newPage({ viewport: { width: 1280, height: 1000 }, deviceScaleFactor: 2 });
  await p.route(/^https?:/, r => r.abort());
  await p.goto('file://' + webPath); await p.waitForTimeout(400);
  const unit = await p.evaluate(() => { const n = [...document.querySelectorAll('.nav-item[data-section^="pp-"]')]; return n.length ? n[Math.min(4, n.length - 1)].dataset.section : null; });
  if (unit) {
    await p.evaluate(u => { location.hash = u; }, unit); await p.waitForTimeout(300);
    const btn = await p.$('.section.active button.pp-show, .section.active .pp-answer-btn, .section.active button');
    const blocks = await p.$$('.section.active .example-block');
    const target = blocks[1] || blocks[0];
    if (target) {
      const b2 = await target.$('button'); if (b2) { await b2.click(); await p.waitForTimeout(200); }
      await p.evaluate(el => { const r = el.getBoundingClientRect(); window.scrollBy(0, r.top - 300); }, target);
    }
  }
  await p.evaluate(() => { const ban = document.querySelector('.licence-banner'); if (ban) { const top = document.querySelector('.nav'); const box = ban.cloneNode(true); box.style.cssText += ';position:fixed;bottom:28px;left:50%;transform:translateX(-50%);z-index:999;width:calc(100% - 64px);margin:0;box-shadow:0 10px 30px -10px rgba(10,22,40,.4)'; document.body.appendChild(box); } });
  await p.waitForTimeout(200);
  await p.screenshot({ path: work + '/interactive.png' }); await p.close();
  // the 1080 x 1080 cards
  p = await b.newPage({ viewport: { width: 1080, height: 1080 } });
  for (const [name, html] of cards) {
    await p.goto('file://' + html); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    await p.screenshot({ path: outDir + '/' + name + '.png' });
  }
  await b.close();
})();
'''
js = os.path.join(work, 'shoot.js')
open(js, 'w').write(NODE)
npm_root = subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()
r = subprocess.run(['node', js, work, os.path.abspath(a.web), OUT, json.dumps(cards)], capture_output=True, text=True,
                   env=dict(os.environ, NODE_PATH=npm_root))
if r.returncode:
    sys.exit(r.stderr[-1500:])
print(f'{OUT}: ' + ', '.join(n + '.png' for n, _ in cards))
print(f'samples: compact p.{cpage + 1} ({topic_name(mid[1])}), detailed "{dfile}" p.{dpage + 1}, obsidian "{SAMPLE_TOPIC}.md", web copy {PPQ} questions')
