#!/usr/bin/env python3
"""Build resources/search-index.json from the notes pages.

Run from the repository root after changing any notes page:
    python3 tools/build-search-index.py
"""
import html
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = [
    ("Biology", "igcse-biology-notes"),
    ("Biology", "igcse-biology-paper-6"),
    ("Chemistry", "igcse-chemistry-notes"),
    ("Chemistry", "igcse-chemistry-past-papers"),
    ("Chemistry", "igcse-chemistry-paper-6"),
    ("Physics", "igcse-physics-notes"),
    ("Maths", "igcse-maths-notes"),
    ("A Level Biology", "as-biology-notes"),
    ("A Level Biology", "a2-biology-notes"),
    ("A Level Chemistry", "as-chemistry-notes"),
    ("A Level Chemistry", "a2-chemistry-notes"),
    ("A Level Biology", "as-biology-past-papers"),
    ("A Level Biology", "a2-biology-past-papers"),
    ("A Level Chemistry", "as-chemistry-past-papers"),
    ("A Level Chemistry", "a2-chemistry-past-papers"),
    ("Physics", "igcse-physics-past-papers"),
    ("Physics", "igcse-physics-paper-6"),
    ("Economics", "igcse-economics-notes"),
    ("Economics", "igcse-economics-past-papers"),
    ("Accounting", "igcse-accounting-notes"),
    ("Business", "igcse-business-notes"),
    ("English", "igcse-english-writing-forms"),
]


# short guides: one <article class="content">, split at each <h2 id="...">
GUIDES = [
    ("A Level Biology", "a-level-biology-key-definitions"),
    ("Physics", "igcse-physics-formula-sheet"),
    ("Economics", "igcse-economics-essay-structure-guide"),
    ("Chemistry", "igcse-chemistry-multiple-choice"),
    ("Biology", "igcse-biology-multiple-choice"),
    ("Physics", "igcse-physics-multiple-choice"),
    ("Economics", "igcse-economics-multiple-choice"),
    ("Accounting", "igcse-accounting-multiple-choice"),
]


def text(fragment):
    fragment = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", fragment, flags=re.S)
    fragment = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(fragment)).strip()


entries = []
for subject, slug in PAGES:
    page = (ROOT / "resources" / slug / "index.html").read_text()
    main = page[page.index('<main class="main">'):page.index("</main>")]
    # pp-x-y sub-topic anchors only on pages whose script can open an h3 id directly (otherwise link the unit section)
    pp_ok = "el.tagName === 'H3'" in page
    # each notes section is a <div class="section ..." id="sec-...">
    starts = [m for m in re.finditer(r'<div class="section[^"]*" id="sec-([a-z0-9-]+)">', main)]
    for i, m in enumerate(starts):
        body = main[m.end():starts[i + 1].start() if i + 1 < len(starts) else len(main)]
        title = text(re.search(r"<h2>(.*?)</h2>", body, re.S).group(1))
        # split the section into chunks at each <h3>; the part before the first h3 is the intro
        # (an h3 may carry an id; "st-..." ids, and "pp-..." ids where the page supports them, are sub-topic anchors)
        parts = re.split(r"(<h3(?:\s[^>]*)?>.*?</h3>)", body, flags=re.S)
        heading, chunk, anchor = "", parts[0], m.group(1)
        for part in parts[1:] + [None]:
            if part is None or part.startswith("<h3"):
                t = text(chunk)
                if t:
                    entries.append({"s": subject, "u": f"{slug}/", "id": anchor,
                                    "t": title, "h": heading, "x": t})
                if part is not None:
                    heading, chunk = text(part), ""
                    sub = re.match(r'<h3[^>]*\sid="(st-[^"]+)"', part) or (
                        pp_ok and re.match(r'<h3[^>]*\sid="(pp-[^"]+)"', part))
                    anchor = sub.group(1) if sub else m.group(1)
            else:
                chunk += part

for subject, slug in GUIDES:
    page = (ROOT / "resources" / slug / "index.html").read_text()
    article = page[page.index('<article class="content">'):page.index('<div class="related">')]
    title = text(re.search(r"<h1>(.*?)</h1>", article, re.S).group(1))
    # multiple-choice pages: leave out explanations, answer keys, buttons and the empty test section
    article = re.sub(r'<div class="(?:ex|key|bar)".*?</div>|<section class="test".*', " ", article, flags=re.S)
    parts = re.split(r'<h2 id="([a-z0-9-]+)">(.*?)</h2>', article, flags=re.S)
    for anchor, heading, body in zip(parts[1::3], parts[2::3], parts[3::3]):
        entries.append({"s": subject, "u": f"{slug}/", "id": anchor,
                        "t": title, "h": text(heading), "x": text(body)})

# flashcards: one entry per subject (the cards repeat definitions that are already indexed from the notes)
page = (ROOT / "resources" / "igcse-flashcards" / "index.html").read_text()
for sid, body in re.findall(r'<section class="subj" id="([a-z]+)"(.*?)(?=<section class="subj"|<section class="study")', page, flags=re.S):
    decks = [text(h) for h in re.findall(r"<h3>(.*?)</h3>", body, flags=re.S)]
    entries.append({"s": sid.capitalize(), "u": "igcse-flashcards/", "id": sid, "t": "IGCSE Flashcards",
                    "h": f"{sid.capitalize()} flashcards", "x": "Flashcards, flash cards, revision cards: " + ", ".join(decks)})

out = ROOT / "resources" / "search-index.json"
out.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")))
print(f"{len(entries)} entries, {out.stat().st_size // 1024} KB -> {out.relative_to(ROOT)}")
