# Study pack builder (PDFs + Obsidian + READ ME, for selling)

```bash
pip install pymupdf beautifulsoup4 lxml
python3 tools/study-pack/build_study_pack.py chemistry --out <folder outside the repo>
```

For A Level use `as-biology`, `a2-biology`, `as-chemistry` or `a2-chemistry` (packs `AS-Biology-Study-Pack` etc.). Differences: no
Supplement wording, practice-question answers move from the website's "Show answer" buttons to an answers box at the end of each topic
(a folded callout in Obsidian), and table headings repeat across pages. Run several subjects at the same time; each takes under a minute.

Builds `IGCSE-<Subject>-Study-Pack/` and `.zip` from the **live notes page** (`resources/igcse-<subject>-notes/`), so the
pack always matches the checked website notes:

- `1 <Subject> <code> - Compact Revision Notes.pdf`: all sections, compact layout (scale 0.8), each topic on a new
  page, contents page with real page numbers and links, PDF bookmarks.
- `2 Detailed Notes/`: one PDF per section (Exam Guide, topics, Illustrated Examples), spacious, own cover.
- `3 <Subject> <code> Obsidian Vault/`: one Markdown note per section, a Start Here index, prev/next and `[[links]]`,
  `#supplement` tags, callouts for tips/mistakes/examples, diagrams rendered to PNG in `assets/`.
- `READ ME FIRST.txt`: what each file is and how to open it. With `--with-html` it also describes
  `4 Interactive Notes (personal copy).html`, which the Order Maker adds per buyer.

Every PDF page has a faint "© Paula · IGCSE Tutor" watermark, a footer "© <year> Paula … personal use only" and page
numbers. PDFs open **without a password** (owner's choice); printing is allowed, copying/editing is switched off with a
random owner password that is not stored. The past-paper sections are **left out** (Cambridge question wording should not
be resold). The script checks that nothing mentions the free website. Format conversion only: the wording is unchanged.

Uses the notes page's own CSS (screen look, shadows removed so files stay small), the DM fonts from
`tools/offline-edition/fonts/`, Playwright/Chromium for HTML→PDF and PNG, PyMuPDF for stamps, bookmarks and permissions.
Never commit the output (paid product).

Tested on Chemistry and Biology. The contents page numbers come from the PDF's named destinations (`#sec-<id>`), so a
short title that also appears in earlier text cannot land on the wrong page. The final check prints a WARNING if any file
mentions the website or contains past-paper material (UCLES, paper references such as 0610/42/M/J/24).

## Shopee listing images

```bash
python3 tools/offline-edition/make_offline.py <subject> --buyer "Your Name" --order 2612030001 --out <dir>
python3 tools/study-pack/listing_images.py <dir>/IGCSE-<Subject>-Study-Pack --web <dir>/IGCSE-<Subject>-Notes-Your-Name-2612030001.html --out <dir>
```

Makes six 1080 × 1080 PNGs from the built pack (everything shown is real pack content): `1-cover`, `2-contents`
(every section + past-paper count), and four samples: `3-sample-compact` (start of a middle topic), `4-sample-detailed`
(the page with that topic's first diagram, found by its caption), `5-sample-obsidian` (the same note in an
Obsidian-style window, scrolled to the diagram) and `6-sample-interactive` (a past-paper question with its answer shown,
plus the "Personal copy for Your Name" banner). Same style as the site: DM Sans, soft blue/green background.
Keep the output outside the repo.
