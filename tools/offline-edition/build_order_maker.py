#!/usr/bin/env python3
"""Build Order-Maker.html: one file Paula keeps on her laptop to make buyer copies with no tokens and no internet.

    python3 tools/offline-edition/build_order_maker.py --out ~/Desktop

It makes a master copy of every subject (make_offline.py --master), packs them into one HTML page (gzip + base64;
photos shared between subjects are stored once) and adds a small form: pick the subject, type the buyer's name and
the order number, click "Make copy" and the browser saves the personalised file. The result is byte-for-byte the
same as running make_offline.py with that name and order. Re-run this after the notes change.
"""
import argparse, base64, collections, datetime, gzip, html, json, os, re, shutil, subprocess, sys, tempfile, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SUBJECTS = ['chemistry', 'biology', 'physics', 'economics', 'business', 'accounting', 'english-writing-forms']

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True, help='folder for Order-Maker.html (outside the repo)')
ap.add_argument('--packs', default='chemistry',
                help='comma-separated subjects whose order is a full study pack zip (PDFs + Obsidian + READ ME + named web copy)')
a = ap.parse_args()
out_dir = os.path.abspath(os.path.expanduser(a.out))
if out_dir == REPO or out_dir.startswith(REPO + os.sep):
    sys.exit('--out must be outside the repository')

tmp = tempfile.mkdtemp(prefix='order-maker-')
masters = {}
for s in SUBJECTS:
    r = subprocess.run([sys.executable, os.path.join(HERE, 'make_offline.py'), s, '--master', '--out', tmp], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{s}: {r.stderr.strip() or r.stdout.strip()}')
    masters[s] = open(os.path.join(tmp, f'master-{s}.html')).read()
shutil.rmtree(tmp, ignore_errors=True)

# photos and other big embedded files that appear in more than one subject are stored once
uris = collections.Counter()
for doc in masters.values():
    uris.update(set(re.findall(r'data:image/(?:jpeg|png|webp);base64,[A-Za-z0-9+/=]{20000,}', doc)))
shared = [u for u, n in uris.items() if n > 1]
subjects = []
for s, doc in masters.items():
    for i, u in enumerate(shared):
        doc = doc.replace(u, f'QQASSET{i}QQ')
    h1 = re.search(r'<nav class="sidebar">.*?<h1>(.*?)</h1>', doc, re.S).group(1)   # the notes title, not the About page headline
    subjects.append(dict(key=s, h1=html.unescape(h1), questions=doc.count('class="pp-ref"'),
                         kb=len(masters[s]) // 1024, data=base64.b64encode(gzip.compress(doc.encode(), 9)).decode()))

# full study packs: build each with tools/study-pack, store every file ready to drop into a zip (deflated unless already compressed)
packs, pack_blocks = {}, []
for s in [x.strip() for x in a.packs.split(',') if x.strip()]:
    ptmp = tempfile.mkdtemp(prefix='pack-')
    r = subprocess.run([sys.executable, os.path.join(REPO, 'tools', 'study-pack', 'build_study_pack.py'), s, '--with-html', '--out', ptmp],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'study pack {s}: {r.stderr.strip()[-800:] or r.stdout.strip()[-800:]}')
    folder = next(d for d in sorted(os.listdir(ptmp)) if os.path.isdir(os.path.join(ptmp, d)))
    files = []
    for dp, dn, fn in os.walk(os.path.join(ptmp, folder)):
        dn.sort()
        for f in sorted(fn):
            full = os.path.join(dp, f)
            data = open(full, 'rb').read()
            if f.lower().endswith(('.pdf', '.png', '.jpg', '.zip')):
                comp, method = data, 0
            else:
                c = zlib.compressobj(9, zlib.DEFLATED, -15); comp, method = c.compress(data) + c.flush(), 8
            i = len(files)
            files.append(dict(name=os.path.relpath(full, ptmp).replace(os.sep, '/'), crc=zlib.crc32(data), size=len(data), method=method))
            pack_blocks.append(f'<script type="text/plain" id="pk-{s}-{i}">{base64.b64encode(comp).decode()}</script>')
    packs[s] = dict(folder=folder, files=files)
    shutil.rmtree(ptmp, ignore_errors=True)
today = datetime.date.today()
DOS_DATE = ((today.year - 1980) << 9) | (today.month << 5) | today.day
DOS_TIME = 12 << 11

def font(name):
    return base64.b64encode(open(os.path.join(HERE, 'fonts', name), 'rb').read()).decode()

built = datetime.date.today().strftime('%d %b %Y')
options = '\n'.join(f'<option value="{x["key"]}">{html.escape(x["h1"])}'
                    f'{f" ({x["questions"]} past-paper questions)" if x["questions"] else ""}</option>' for x in subjects)
meta = json.dumps({x['key']: {'h1': x['h1'], 'pack': packs.get(x['key'])} for x in subjects})
blocks = '\n'.join(f'<script type="text/plain" id="m-{x["key"]}">{x["data"]}</script>' for x in subjects)
assets = '\n'.join(f'<script type="text/plain" id="a-{i}">{u}</script>' for i, u in enumerate(shared))

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex">
<title>Order Maker | Paula's notes</title>
<style>
@font-face {{ font-family: 'DM Sans'; font-weight: 100 1000; src: url(data:font/woff2;base64,{font('DMSans-latin-var.woff2')}) format('woff2'); }}
@font-face {{ font-family: 'DM Mono'; font-weight: 400; src: url(data:font/woff2;base64,{font('DMMono-400.woff2')}) format('woff2'); }}
:root {{ --navy: #0a1628; --blue: #1e3a5f; --accent: #4a90d9; --deep: #2563eb; --sky: #e8f0fe; --line: #e1e7f0; --muted: #5d6b80; --green: #0a7b5e; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: 'DM Sans', system-ui, sans-serif; background: #f5f7fb; color: #46546a; min-height: 100vh; padding: 40px 16px; }}
.card {{ max-width: 560px; margin: 0 auto; background: #fff; border: 1px solid var(--line); border-radius: 24px; padding: 32px; box-shadow: 0 12px 32px -12px rgba(10,22,40,.14); }}
.brand {{ display: flex; align-items: center; gap: 10px; font-weight: 700; color: var(--navy); font-size: 17px; }}
.mark {{ width: 30px; height: 30px; border-radius: 9px; background: linear-gradient(135deg, var(--deep), var(--green)); color: #fff; display: grid; place-items: center; font-size: 14px; }}
h1 {{ font-size: 30px; letter-spacing: -.02em; color: var(--navy); margin: 22px 0 6px; }}
p.lead {{ font-size: 15.5px; margin-bottom: 22px; }}
label {{ display: block; font-family: 'DM Mono', monospace; font-size: 12px; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); margin: 16px 0 6px; }}
select, input {{ width: 100%; font: inherit; font-size: 16px; color: var(--navy); background: #f5f7fb; border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; }}
select:focus, input:focus {{ outline: none; border-color: var(--accent); background: #fff; box-shadow: 0 0 0 3px rgba(74,144,217,.18); }}
button {{ width: 100%; margin-top: 22px; font: inherit; font-weight: 600; font-size: 16px; color: #fff; background: var(--navy); border: 0; border-radius: 12px; padding: 14px; cursor: pointer; }}
button:hover {{ background: #14274a; }}
button:disabled {{ opacity: .6; cursor: wait; }}
.status {{ margin-top: 16px; font-size: 14.5px; min-height: 22px; }}
.status.ok {{ color: var(--green); }} .status.err {{ color: #b42318; }}
.made {{ margin-top: 18px; padding: 14px 16px; background: var(--sky); border-radius: 12px; font-size: 14px; display: none; }}
.made a {{ color: var(--deep); font-weight: 600; }}
.chk {{ display: flex; gap: 10px; align-items: flex-start; font-family: 'DM Sans', sans-serif; font-size: 15px; letter-spacing: 0; text-transform: none; color: var(--navy); margin-top: 14px; }}
.chk input {{ width: 18px; height: 18px; margin-top: 2px; }}
.note {{ font-size: 13.5px; color: var(--muted); margin-top: 8px; }}
.foot {{ max-width: 560px; margin: 18px auto 0; font-size: 13px; color: var(--muted); line-height: 1.55; }}
</style>
</head>
<body>
<div class="card">
  <div class="brand"><span class="mark">P</span>Paula &middot; Order Maker</div>
  <h1>Make a buyer&rsquo;s copy</h1>
  <p class="lead">Choose the subject, type the buyer&rsquo;s name and Shopee order number, then save the file and send it to the buyer. Works offline; nothing is sent anywhere.</p>
  <label for="subject">Subject</label>
  <select id="subject">{options}</select>
  <label class="chk" id="fullrow"><input type="checkbox" id="full" checked> <span><strong>Full study pack</strong> (one zip: PDFs, Obsidian notes, READ ME and the buyer&rsquo;s named web copy)</span></label>
  <p class="note" id="packnote"></p>
  <label for="buyer">Buyer&rsquo;s name</label>
  <input id="buyer" autocomplete="off" placeholder="e.g. Aisha Rahman">
  <label for="order">Order number</label>
  <input id="order" autocomplete="off" placeholder="e.g. 2611220001">
  <button id="make" type="button">Make copy</button>
  <div class="status" id="status"></div>
  <div class="made" id="made"></div>
</div>
<p class="foot">Notes version: {built}. When you update your notes, ask Claude to rebuild the Order Maker so new copies include the changes. Each copy shows your &copy; and the buyer&rsquo;s name and order number on every page.</p>
{blocks}
{assets}
{chr(10).join(pack_blocks)}
<script>
var META = {meta};
var DOS_DATE = {DOS_DATE}, DOS_TIME = {DOS_TIME};
var CRC_T = (function () {{ var t = new Uint32Array(256); for (var n = 0; n < 256; n++) {{ var c = n; for (var k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; }} return t; }})();
function crc32(b) {{ var c = 0xFFFFFFFF; for (var i = 0; i < b.length; i++) c = CRC_T[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }}
function b64bytes(s) {{ var bin = atob(s.trim()), u = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) u[i] = bin.charCodeAt(i); return u; }}
async function deflateRaw(u) {{ var st = new Blob([u]).stream().pipeThrough(new CompressionStream('deflate-raw')); return new Uint8Array(await new Response(st).arrayBuffer()); }}
// a plain ZIP file: local headers + data, central directory, end record (UTF-8 names)
function makeZip(files) {{
  var enc = new TextEncoder(), parts = [], central = [], off = 0, csize = 0;
  files.forEach(function (f) {{
    var nm = enc.encode(f.name), h = new DataView(new ArrayBuffer(30)), c = new DataView(new ArrayBuffer(46));
    h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, f.method, true);
    h.setUint16(10, DOS_TIME, true); h.setUint16(12, DOS_DATE, true); h.setUint32(14, f.crc, true);
    h.setUint32(18, f.data.length, true); h.setUint32(22, f.size, true); h.setUint16(26, nm.length, true);
    parts.push(h.buffer, nm, f.data);
    c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true);
    c.setUint16(10, f.method, true); c.setUint16(12, DOS_TIME, true); c.setUint16(14, DOS_DATE, true); c.setUint32(16, f.crc, true);
    c.setUint32(20, f.data.length, true); c.setUint32(24, f.size, true); c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
    central.push(c.buffer, nm); csize += 46 + nm.length; off += 30 + nm.length + f.data.length;
  }});
  var e = new DataView(new ArrayBuffer(22));
  e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, csize, true); e.setUint32(16, off, true);
  return new Blob(parts.concat(central, [e.buffer]), {{ type: 'application/zip' }});
}}
function showPackOption() {{
  var key = document.getElementById('subject').value, has = !!META[key].pack;
  document.getElementById('fullrow').style.display = has ? 'flex' : 'none';
  document.getElementById('packnote').textContent = has ? '' : 'This subject has no study pack yet, so the buyer gets the named web copy only.';
}}
document.getElementById('subject').addEventListener('change', showPackOption);
showPackOption();
function esc(s) {{ return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#x27;'); }}
// same encoding as Python urllib.parse.quote(s, safe="=:/,'%() .#")
function pyquote(s) {{
  return encodeURIComponent(s).replace(/%(3D|3A|2F|2C|25|20|23)/g, function (m) {{ return decodeURIComponent(m); }})
    .replace(/[!*]/g, function (c) {{ return '%' + c.charCodeAt(0).toString(16).toUpperCase(); }});
}}
function tidy(s) {{ return s.replace(/\\s+/g, ' ').trim(); }}
async function unpack(key) {{
  var b64 = document.getElementById('m-' + key).textContent.trim();
  var bytes = Uint8Array.from(atob(b64), function (c) {{ return c.charCodeAt(0); }});
  var stream = new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'));
  var doc = await new Response(stream).text();
  return doc.replace(/QQASSET(\\d+)QQ/g, function (m, i) {{ return document.getElementById('a-' + i).textContent.trim(); }});
}}
function personalise(doc, buyer, order) {{
  // inside the watermark picture the text is URL-encoded; everywhere else it is plain HTML
  var parts = doc.split(/(data:image\\/svg\\+xml;utf8,[^"]*)/);
  return parts.map(function (p, i) {{
    if (i % 2) return p.split('QQBUYERQQ').join(pyquote(esc(buyer))).split('QQORDERQQ').join(pyquote(esc(order)));
    return p.split('QQBUYERQQ').join(esc(buyer)).split('QQORDERQQ').join(esc(order));
  }}).join('');
}}
function fileName(key, buyer, order) {{
  var safe = buyer.replace(/[^A-Za-z0-9]+/g, '-').replace(/^-+|-+$/g, '') || 'buyer';
  return META[key].h1.replace(/ /g, '-') + '-' + safe + '-' + order.replace(/[^A-Za-z0-9]+/g, '') + '.html';
}}
document.getElementById('make').addEventListener('click', async function () {{
  var st = document.getElementById('status'), made = document.getElementById('made'), btn = this;
  var key = document.getElementById('subject').value, buyer = tidy(document.getElementById('buyer').value), order = tidy(document.getElementById('order').value);
  st.className = 'status'; made.style.display = 'none';
  if (!buyer || !order) {{ st.className = 'status err'; st.textContent = 'Please type the buyer\\u2019s name and the order number.'; return; }}
  if (typeof DecompressionStream === 'undefined' || typeof CompressionStream === 'undefined') {{ st.className = 'status err'; st.textContent = 'This browser is too old. Please open the Order Maker in an up-to-date Chrome, Edge or Safari.'; return; }}
  btn.disabled = true; st.textContent = 'Making the copy\\u2026';
  try {{
    var doc = personalise(await unpack(key), buyer, order);
    var name = fileName(key, buyer, order);
    var url = URL.createObjectURL(new Blob([doc], {{ type: 'text/html' }}));
    var save = url, pack = META[key].pack;
    if (pack && document.getElementById('full').checked) {{
      var files = pack.files.map(function (f, i) {{ return {{ name: f.name, crc: f.crc, size: f.size, method: f.method, data: b64bytes(document.getElementById('pk-' + key + '-' + i).textContent) }}; }});
      var raw = new TextEncoder().encode(doc);
      files.push({{ name: pack.folder + '/4 Interactive Notes (personal copy).html', crc: crc32(raw), size: raw.length, method: 8, data: await deflateRaw(raw) }});
      name = pack.folder + '-' + (buyer.replace(/[^A-Za-z0-9]+/g, '-').replace(/^-+|-+$/g, '') || 'buyer') + '-' + order.replace(/[^A-Za-z0-9]+/g, '') + '.zip';
      save = URL.createObjectURL(makeZip(files));
    }}
    var a = document.createElement('a'); a.href = save; a.download = name; document.body.appendChild(a); a.click(); a.remove();
    st.className = 'status ok'; st.textContent = 'Saved: ' + name;
    made.innerHTML = 'Check your Downloads folder. <a href="' + url + '" target="_blank" rel="noopener">Preview the web copy</a>';
    made.style.display = 'block';
  }} catch (e) {{ st.className = 'status err'; st.textContent = 'Something went wrong: ' + e.message; }}
  btn.disabled = false;
}});
</script>
</body>
</html>
'''
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, 'Order-Maker.html')
open(path, 'w').write(page)
print(f'{path}  ({len(page) // 1024} KB, {len(subjects)} subjects, {len(shared)} shared photos, study packs: {sorted(packs) or "none"})')
