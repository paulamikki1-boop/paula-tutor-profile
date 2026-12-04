/* Draw on the notes: pen, highlighter, eraser, undo, clear.
   Drawings are saved in the student's own browser (localStorage), one set per page section,
   and each stroke is pinned to the paragraph / figure / table row it was drawn on, so it
   follows the notes when the page is resized or an answer is opened.
   Works on any page; on notes pages it uses the open `.section.active`. */
(function () {
  'use strict';
  if (window.__ptDraw) return;
  window.__ptDraw = true;

  var PEN = ['#0a1628', '#d93838', '#2f6fc4', '#1f8a4c'];
  var HIGH = ['#ffe45c', '#9be89b', '#ffb3d1', '#9fd0ff'];
  var ANCHORS = 'p,li,h2,h3,h4,h5,figure,tr,pre,blockquote,dl,.step,.convention-item,.formula-box';
  var KEY = 'pt-draw:' + location.pathname + ':';

  var css = [
    '.ptd-canvas{position:fixed;left:0;top:0;width:100vw;height:100vh;z-index:60;pointer-events:none}',
    '.ptd-canvas.hi{mix-blend-mode:multiply}',
    '.ptd-on .ptd-canvas.ink{pointer-events:auto;touch-action:none;cursor:crosshair}',
    '.ptd-fab{position:fixed;right:16px;bottom:16px;z-index:150;font:600 15px/1 "DM Sans",system-ui,sans-serif;',
    'background:#0a1628;color:#fff;border:0;border-radius:999px;padding:13px 18px;cursor:pointer;',
    'box-shadow:0 6px 20px rgba(10,22,40,.25);display:flex;align-items:center;gap:8px}',
    '.ptd-fab:hover{background:#1e3a5f}',
    '.ptd-on .ptd-fab{display:none}',
    '.ptd-bar{position:fixed;left:0;right:0;margin:0 auto;width:max-content;bottom:14px;z-index:150;display:none;',
    'flex-wrap:wrap;align-items:center;justify-content:center;gap:6px;padding:8px;max-width:calc(100vw - 32px);',
    'box-sizing:border-box;background:#fff;border:1px solid #d6e2f3;border-radius:18px;',
    'box-shadow:0 10px 30px rgba(10,22,40,.2);font:600 14px/1 "DM Sans",system-ui,sans-serif}',
    '.ptd-on .ptd-bar{display:flex}',
    '.ptd-bar button{min-width:44px;height:44px;border:1px solid transparent;border-radius:12px;background:#f2f6fc;',
    'color:#0a1628;font:inherit;cursor:pointer;padding:0 10px;display:inline-flex;align-items:center;justify-content:center;gap:6px}',
    '.ptd-bar button:hover{background:#e8f0fe}',
    '.ptd-bar button[aria-pressed="true"]{background:#0a1628;color:#fff}',
    '.ptd-bar .ptd-sw{min-width:34px;width:34px;height:34px;border-radius:50%;padding:0;border:3px solid #fff;box-shadow:0 0 0 1px #c9d6ea}',
    '.ptd-bar .ptd-sw[aria-pressed="true"]{box-shadow:0 0 0 3px #4a90d9}',
    '.ptd-bar .ptd-sep{width:1px;height:28px;background:#d6e2f3;margin:0 2px}',
    '.ptd-bar .ptd-done{background:#4a90d9;color:#fff}',
    '.ptd-bar .ptd-done:hover{background:#1e3a5f}',
    '.ptd-bar svg{width:20px;height:20px;flex:none}',
    '.ptd-tip{position:fixed;left:50%;transform:translateX(-50%);bottom:84px;z-index:151;background:#0a1628;color:#fff;',
    'font:500 14px/1.4 "DM Sans",system-ui,sans-serif;padding:10px 14px;border-radius:12px;max-width:calc(100vw - 48px);',
    'text-align:center;opacity:0;transition:opacity .3s;pointer-events:none}',
    '.ptd-tip.show{opacity:1}',
    '.ptd-board{position:fixed;inset:0;z-index:1000;background:#fff;display:none}',
    '.ptd-board.grid{background-color:#fff;background-image:linear-gradient(#e3ebf7 1px,transparent 1px),linear-gradient(90deg,#e3ebf7 1px,transparent 1px);background-size:28px 28px}',
    '.ptd-board-on .ptd-board{display:block}',
    '.ptd-board-on .ptd-canvas{z-index:1001}',
    '.ptd-board-on .ptd-bar,.ptd-board-on .ptd-tip{z-index:1002}',
    '.ptd-board-title{position:fixed;left:16px;top:12px;z-index:1002;display:none;font:600 13px/1 "DM Mono",ui-monospace,monospace;letter-spacing:.08em;color:#6b7c93;text-transform:uppercase}',
    '.ptd-board-on .ptd-board-title{display:block}',
    '@media (max-width:560px){.ptd-bar .ptd-lbl{display:none}.ptd-bar{bottom:10px;width:auto;left:12px;right:12px;max-width:none;gap:5px;padding:7px}.ptd-bar .ptd-sep{display:none}.ptd-bar button{min-width:42px;height:42px;padding:0 8px}.ptd-bar .ptd-sw{min-width:32px;width:32px;height:32px}.ptd-tip{top:70px;bottom:auto}}',
    '@media print{.ptd-canvas,.ptd-fab,.ptd-bar,.ptd-tip{display:none!important}}'
  ].join('');

  var I = {
    pen: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l4-1L19 8a2.1 2.1 0 0 0-3-3L5 16l-1 4z"/><path d="M14 7l3 3"/></svg>',
    high: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14l-3 3v3h3l3-3"/><path d="M9 14l6-9 4 4-9 6z"/><path d="M4 21h16"/></svg>',
    erase: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 20h12"/><path d="M4.5 15.5l9-9a2 2 0 0 1 2.8 0l2.2 2.2a2 2 0 0 1 0 2.8L12 18H7z"/><path d="M9 11l5 5"/></svg>',
    undo: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/></svg>',
    board: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M12 16v4M8 20h8"/></svg>',
    grid: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="4" y="4" width="16" height="16" rx="1.5"/><path d="M4 9.3h16M4 14.7h16M9.3 4v16M14.7 4v16"/></svg>',
    clear: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16"/><path d="M10 11v6M14 11v6"/><path d="M6 7l1 13h10l1-13"/><path d="M9 7V4h6v3"/></svg>'
  };

  // ---------- state ----------
  var on = false, tool = 'pen', penColor = PEN[0], highColor = HIGH[0];
  var strokes = [], history = [], secKey = null, sec = null;
  var cur = null, pointers = {}, penSeen = false, panY = null, erasing = false;
  var ink, hi, ictx, hctx, bar, fab, tip, dpr = 1, raf = 0;
  var boardOn = false, board, boardBtn, gridBtn, boardTitle;

  function store(k, v) { try { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); } catch (e) {} }
  function load(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  function activeSection() {
    if (boardOn) return board;
    return document.querySelector('.section.active') || document.querySelector('main') || document.body;
  }

  function syncSection() {
    var s = activeSection();
    var k = boardOn ? 'pt-draw:whiteboard' : KEY + (s.id || 'page');
    if (k === secKey && s === sec) return;
    sec = s; secKey = k; history = []; cur = null;
    try { strokes = JSON.parse(load(k) || '[]'); } catch (e) { strokes = []; }
    if (!Array.isArray(strokes)) strokes = [];
    schedule();
  }

  function save() { store(secKey, strokes.length ? JSON.stringify(strokes) : null); }

  // ---------- anchoring: each stroke remembers the block it was drawn on ----------
  function pathTo(el) {
    var p = [];
    while (el && el !== sec) {
      var parent = el.parentElement;
      if (!parent) return null;
      p.unshift(Array.prototype.indexOf.call(parent.children, el));
      el = parent;
    }
    return el === sec ? p : null;
  }
  function fromPath(p) {
    var el = sec;
    for (var i = 0; i < p.length; i++) { el = el && el.children[p[i]]; }
    return el || null;
  }
  function anchorAt(x, y) {
    var els = document.elementsFromPoint ? document.elementsFromPoint(x, y) : [];
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (e === ink || e === hi || !sec.contains(e) || e === sec) continue;
      var a = e.closest(ANCHORS);
      if (!a || !sec.contains(a)) { a = e; while (a.parentElement && a.parentElement !== sec) a = a.parentElement; }
      var p = pathTo(a);
      if (p) return { el: a, path: p, fig: a.tagName === 'FIGURE' ? 1 : 0 };
    }
    return nearestBlock(y);
  }
  // Drawn in the margin: pin to the block level with it (or the closest one above/below)
  function nearestBlock(y) {
    var best = null, bd = Infinity, bh = Infinity, list = sec.querySelectorAll(ANCHORS);
    for (var i = 0; i < list.length; i++) {
      var r = list[i].getBoundingClientRect();
      if (!r.height) continue;
      var d = y < r.top ? r.top - y : (y > r.bottom ? y - r.bottom : 0);
      if (d < bd || (d === bd && r.height < bh)) { best = list[i]; bd = d; bh = r.height; }
    }
    var p = best && pathTo(best);
    return p ? { el: best, path: p, fig: best.tagName === 'FIGURE' ? 1 : 0 } : { el: sec, path: [], fig: sec === board ? 1 : 0 };
  }
  function pin(stroke, an) {
    // Re-express a finished stroke relative to the block under its middle
    var pts = screenPts(stroke, {});
    var x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    pts.forEach(function (q) { x0 = Math.min(x0, q[0]); x1 = Math.max(x1, q[0]); y0 = Math.min(y0, q[1]); y1 = Math.max(y1, q[1]); });
    an = an || anchorAt((x0 + x1) / 2, (y0 + y1) / 2);
    var r = an.el.getBoundingClientRect(), fr = { x: r.left, y: r.top, w: r.width, f: an.fig };
    stroke.a = an.path; stroke.t = an.path.length ? an.el.tagName : ''; stroke.f = an.fig;
    stroke.sy = Math.round((r.top - sec.getBoundingClientRect().top) * 10) / 10;
    stroke.p = pts.map(function (q) { return fromScreen(fr, q[0], q[1]); });
  }
  // Figures scale with their width, so y is stored as a fraction of width; text keeps y in pixels.
  function frame(s, cache) {
    var k = s.a.join('.');
    if (cache[k] === undefined) {
      var el = s.a.length ? fromPath(s.a) : sec;
      if (!el || (s.t && el.tagName !== s.t)) el = null;
      cache[k] = el ? el.getBoundingClientRect() : null;
    }
    var r = cache[k];
    if (!r) {
      var sr = cache._sec || (cache._sec = sec.getBoundingClientRect());
      return { x: sr.left, y: sr.top + (s.sy || 0), w: sr.width, f: s.f };
    }
    return { x: r.left, y: r.top, w: r.width, f: s.f };
  }
  function toScreen(fr, px, py) { return [fr.x + px * fr.w, fr.y + (fr.f ? py * fr.w : py)]; }
  function fromScreen(fr, x, y) {
    return [Math.round((x - fr.x) / fr.w * 1e4) / 1e4, fr.f ? Math.round((y - fr.y) / fr.w * 1e4) / 1e4 : Math.round((y - fr.y) * 10) / 10];
  }

  // ---------- drawing ----------
  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    [ink, hi].forEach(function (c) {
      c.width = Math.round(window.innerWidth * dpr);
      c.height = Math.round(window.innerHeight * dpr);
    });
    schedule();
  }
  function schedule() { if (!raf) raf = requestAnimationFrame(render); }

  function path(ctx, pts) {
    ctx.beginPath();
    if (pts.length === 1) { ctx.moveTo(pts[0][0], pts[0][1]); ctx.lineTo(pts[0][0] + 0.1, pts[0][1]); return; }
    ctx.moveTo(pts[0][0], pts[0][1]);
    for (var i = 1; i < pts.length - 1; i++) {
      var mx = (pts[i][0] + pts[i + 1][0]) / 2, my = (pts[i][1] + pts[i + 1][1]) / 2;
      ctx.quadraticCurveTo(pts[i][0], pts[i][1], mx, my);
    }
    ctx.lineTo(pts[pts.length - 1][0], pts[pts.length - 1][1]);
  }
  function screenPts(s, cache) {
    var fr = frame(s, cache), out = [];
    for (var i = 0; i < s.p.length; i++) out.push(toScreen(fr, s.p[i][0], s.p[i][1]));
    return out;
  }
  function render() {
    raf = 0;
    if (!sec) return;
    var H = window.innerHeight, cache = {};
    [ictx, hctx].forEach(function (c) { c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, c.canvas.width, c.canvas.height); c.setTransform(dpr, 0, 0, dpr, 0, 0); c.lineCap = 'round'; c.lineJoin = 'round'; });
    var all = cur ? strokes.concat([cur]) : strokes;
    for (var i = 0; i < all.length; i++) {
      var s = all[i], pts = screenPts(s, cache);
      var minY = Infinity, maxY = -Infinity;
      for (var j = 0; j < pts.length; j++) { if (pts[j][1] < minY) minY = pts[j][1]; if (pts[j][1] > maxY) maxY = pts[j][1]; }
      if (maxY < -40 || minY > H + 40) continue;
      var ctx = s.k === 'h' ? hctx : ictx;
      ctx.strokeStyle = s.c; ctx.lineWidth = s.w;
      path(ctx, pts); ctx.stroke();
    }
  }

  // ---------- eraser: removes whole strokes it touches ----------
  function eraseAt(x, y) {
    var cache = {}, removed = false;
    for (var i = strokes.length - 1; i >= 0; i--) {
      var pts = screenPts(strokes[i], cache), r = Math.max(12, strokes[i].w / 2 + 6);
      for (var j = 0; j < pts.length; j++) {
        var a = pts[j], b = pts[j + 1] || a;
        if (distSeg(x, y, a, b) <= r) {
          history.push({ t: 'del', s: strokes[i], i: i });
          strokes.splice(i, 1); removed = true; break;
        }
      }
    }
    if (removed) { save(); schedule(); }
  }
  function distSeg(x, y, a, b) {
    var dx = b[0] - a[0], dy = b[1] - a[1], L = dx * dx + dy * dy;
    var t = L ? Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / L)) : 0;
    var px = a[0] + t * dx - x, py = a[1] + t * dy - y;
    return Math.sqrt(px * px + py * py);
  }

  // ---------- pointer input ----------
  function touchCount() { var n = 0; for (var k in pointers) if (pointers[k] === 'touch') n++; return n; }

  function down(e) {
    if (!on) return;
    if (e.pointerType === 'pen') penSeen = true;
    pointers[e.pointerId] = e.pointerType;
    try { ink.setPointerCapture(e.pointerId); } catch (x) {}
    e.preventDefault();
    syncSection();
    // Two fingers (or one finger once a stylus has been used) scroll the page instead of drawing
    if (e.pointerType === 'touch' && !boardOn && (touchCount() > 1 || penSeen)) {
      if (cur) { cur = null; schedule(); }
      erasing = false; panY = e.clientY; return;
    }
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    if (tool === 'erase') { erasing = true; eraseAt(e.clientX, e.clientY); return; }
    // While drawing, points are kept relative to the section; pin() moves them to a block at the end
    var sr = sec.getBoundingClientRect(), fr = { x: sr.left, y: sr.top, w: sr.width, f: 0 };
    cur = { a: [], t: '', f: 0, sy: 0, k: tool === 'high' ? 'h' : 'p',
      c: tool === 'high' ? highColor : penColor, w: tool === 'high' ? 18 : 3, p: [fromScreen(fr, e.clientX, e.clientY)] };
    schedule();
  }
  function move(e) {
    if (!on || !(e.pointerId in pointers)) return;
    if (panY !== null && e.pointerType === 'touch') {
      window.scrollBy({ top: panY - e.clientY, behavior: 'instant' }); panY = e.clientY; return;
    }
    if (erasing) { eraseAt(e.clientX, e.clientY); return; }
    if (!cur) return;
    var evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [e];
    if (!evs.length) evs = [e];
    var fr = frame(cur, {});
    for (var i = 0; i < evs.length; i++) cur.p.push(fromScreen(fr, evs[i].clientX, evs[i].clientY));
    schedule();
  }
  function up(e) {
    delete pointers[e.pointerId];
    if (touchCount() === 0) panY = null;
    erasing = false;
    if (!cur) return;
    pin(cur);
    strokes.push(cur); history.push({ t: 'add', s: cur }); cur = null;
    save(); schedule();
  }

  // ---------- toolbar ----------
  function btn(html, label, fn, cls) {
    var b = document.createElement('button');
    b.type = 'button'; b.innerHTML = html; b.title = label; b.setAttribute('aria-label', label);
    if (cls) b.className = cls;
    b.addEventListener('click', fn);
    bar.appendChild(b); return b;
  }
  var toolBtns = {}, swatchWrap;
  function setTool(t) {
    tool = t;
    for (var k in toolBtns) toolBtns[k].setAttribute('aria-pressed', k === t ? 'true' : 'false');
    drawSwatches();
  }
  function drawSwatches() {
    swatchWrap.innerHTML = '';
    if (tool === 'erase') return;
    var list = tool === 'high' ? HIGH : PEN, sel = tool === 'high' ? highColor : penColor;
    list.forEach(function (c) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'ptd-sw'; b.style.background = c;
      b.setAttribute('aria-label', 'Colour ' + c); b.setAttribute('aria-pressed', c === sel ? 'true' : 'false');
      b.addEventListener('click', function () { if (tool === 'high') highColor = c; else penColor = c; drawSwatches(); });
      swatchWrap.appendChild(b);
    });
  }
  function sep() { var s = document.createElement('span'); s.className = 'ptd-sep'; bar.appendChild(s); }

  function undo() {
    var h = history.pop();
    if (!h) return;
    if (h.t === 'add') { var i = strokes.indexOf(h.s); if (i > -1) strokes.splice(i, 1); }
    else if (h.t === 'del') strokes.splice(Math.min(h.i, strokes.length), 0, h.s);
    else if (h.t === 'clear') strokes = h.s;
    save(); schedule();
  }
  function clearAll() {
    syncSection();
    if (!strokes.length) return;
    if (!window.confirm(boardOn ? 'Wipe the whiteboard?' : 'Clear all your drawings on this section?')) return;
    history.push({ t: 'clear', s: strokes }); strokes = []; save(); schedule();
  }
  function setBoard(v) {
    boardOn = v;
    document.documentElement.classList.toggle('ptd-board-on', v);
    boardBtn.setAttribute('aria-pressed', v ? 'true' : 'false');
    boardBtn.title = v ? 'Back to the notes' : 'Blank whiteboard';
    boardBtn.querySelector('.ptd-lbl').textContent = v ? 'Notes' : 'Board';
    gridBtn.style.display = v ? '' : 'none';
    if (cur) cur = null;
    syncSection(); schedule();
  }
  function setGrid(v) {
    board.classList.toggle('grid', v);
    gridBtn.setAttribute('aria-pressed', v ? 'true' : 'false');
    store('pt-draw-grid', v ? '1' : null);
  }
  function setOn(v) {
    on = v;
    if (!v && boardOn) setBoard(false);
    document.documentElement.classList.toggle('ptd-on', v);
    fab.setAttribute('aria-pressed', v ? 'true' : 'false');
    syncSection();
    if (v && !load('pt-draw-tip')) {
      tip.textContent = 'Draw with your finger, stylus or mouse. Scroll with two fingers. Your drawings are saved on this device.';
      tip.classList.add('show'); store('pt-draw-tip', '1');
      setTimeout(function () { tip.classList.remove('show'); }, 5000);
    }
  }

  function init() {
    var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
    hi = document.createElement('canvas'); hi.className = 'ptd-canvas hi'; hi.setAttribute('aria-hidden', 'true');
    ink = document.createElement('canvas'); ink.className = 'ptd-canvas ink'; ink.setAttribute('aria-hidden', 'true');
    board = document.createElement('div'); board.className = 'ptd-board'; board.setAttribute('aria-hidden', 'true');
    boardTitle = document.createElement('div'); boardTitle.className = 'ptd-board-title'; boardTitle.textContent = 'Whiteboard';
    document.body.appendChild(board); document.body.appendChild(boardTitle);
    document.body.appendChild(hi); document.body.appendChild(ink);
    ictx = ink.getContext('2d'); hctx = hi.getContext('2d');

    fab = document.createElement('button');
    fab.type = 'button'; fab.className = 'ptd-fab'; fab.innerHTML = I.pen + '<span>Draw</span>';
    fab.setAttribute('aria-label', 'Draw on the notes');
    fab.querySelector('svg').setAttribute('width', '18'); fab.querySelector('svg').setAttribute('height', '18');
    fab.addEventListener('click', function () { setOn(true); });

    bar = document.createElement('div'); bar.className = 'ptd-bar'; bar.setAttribute('role', 'toolbar'); bar.setAttribute('aria-label', 'Drawing tools');
    toolBtns.pen = btn(I.pen + '<span class="ptd-lbl">Pen</span>', 'Pen', function () { setTool('pen'); });
    toolBtns.high = btn(I.high + '<span class="ptd-lbl">Highlight</span>', 'Highlighter', function () { setTool('high'); });
    toolBtns.erase = btn(I.erase + '<span class="ptd-lbl">Rubber</span>', 'Rubber (erase a line)', function () { setTool('erase'); });
    sep();
    swatchWrap = document.createElement('span'); swatchWrap.style.display = 'inline-flex'; swatchWrap.style.gap = '6px';
    bar.appendChild(swatchWrap);
    sep();
    boardBtn = btn(I.board + '<span class="ptd-lbl">Board</span>', 'Blank whiteboard', function () { setBoard(!boardOn); });
    gridBtn = btn(I.grid, 'Squared paper', function () { setGrid(!board.classList.contains('grid')); });
    gridBtn.style.display = 'none';
    sep();
    btn(I.undo, 'Undo', undo);
    btn(I.clear, 'Clear this section', clearAll);
    btn('Done', 'Stop drawing', function () { setOn(false); }, 'ptd-done');

    tip = document.createElement('div'); tip.className = 'ptd-tip'; tip.setAttribute('role', 'status');
    document.body.appendChild(fab); document.body.appendChild(bar); document.body.appendChild(tip);
    setTool('pen');
    setGrid(load('pt-draw-grid') === '1');

    ink.addEventListener('pointerdown', down);
    ink.addEventListener('pointermove', move);
    ink.addEventListener('pointerup', up);
    ink.addEventListener('pointercancel', up);
    window.addEventListener('resize', resize);
    window.addEventListener('scroll', schedule, { passive: true, capture: true });
    document.addEventListener('keydown', function (e) {
      if (!on) return;
      if (e.key === 'Escape') setOn(false);
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); undo(); }
    });
    // Follow the open section and any layout change (answers opened, images loaded, fonts)
    var mo = new MutationObserver(function () { syncSection(); schedule(); });
    document.querySelectorAll('.section').forEach(function (s) { mo.observe(s, { attributes: true, attributeFilter: ['class'] }); });
    if (window.ResizeObserver) new ResizeObserver(schedule).observe(document.body);
    resize(); syncSection();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
