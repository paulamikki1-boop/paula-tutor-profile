# Paula's tutor website — project notes for Claude

Paula is an IGCSE/GCSE/A Level tutor in Kuala Lumpur (Cambridge & Edexcel). This repo is her static website.
Owner prefers: changes merged straight to `main` via a PR after browser testing; plain-English summaries; teen-appropriate
(not childish) design for study materials; never copy third-party notes (Save My Exams, r/IGCSE guides, past papers) —
use them only as a topic checklist and write original content.
  Exception (owner-approved): topical past-paper sections may quote Cambridge question wording exactly, cited with the full
  reference (e.g. `0455/22/M/J/25 Q2(d)`) and a UCLES credit line; the model answers must still be original.

**Every task: load the skill `fable-playbook` (`.claude/skills/fable-playbook/SKILL.md`) before the first edit or command** —
it sets how to plan, split the work into steps, check the result in a browser and report back.

## Site
- Live: https://paulamikki1-boop.github.io/paula-tutor-profile/ (GitHub Pages, project subpath → **all internal links must be
  relative**; canonical/og/sitemap URLs absolute). No build step; plain HTML/CSS/JS.
- Brand: navy `#0a1628`, blue `#1e3a5f`, accent `#4a90d9`, sky `#e8f0fe`. Whole site uses the "hub" style since Nov 2026 (DM Sans + DM Mono;
  corners vary by purpose since Dec 2026, owner asked: sharp = reading, one curved corner = link cards, rounded = buttons and tips; see skill `.claude/skills/paula-web-design/`). The homepage has its own full stylesheet; every other page
  gets the look from a shared override layer at the end of its `<style>` block. **After adding a page or changing the
  layer, run** `python3 .claude/skills/paula-web-design/scripts/apply_hub_layer.py`.
- Contact: WhatsApp +60 10-368 6902 (`wa.me/60103686902`), Facebook https://www.facebook.com/paulamikkitutor
- Google Business Profile: "Paula IGCSE & A-level Tuition" (Tutoring service).

## Pages
- `index.html` — homepage (hero photo embedded as base64 WebP, About Me boxes, subject cards linking to notes,
  mobile Menu button, Facebook + WhatsApp CTAs, OG preview image `assets/og-image.jpg`).
- `resources/index.html` — resources hub: "Search all notes" box, subject/level filters, cards.
- Notes pages (sidebar + sections layout, `showSection()` + URL hash per section):
  - `resources/igcse-english-writing-forms/` (Cambridge 0500)
  - `resources/igcse-biology-notes/` (0610, 2026–2028 syllabus **version 3**, Aug 2026, uploaded by the owner; 21 topics in
    syllabus order: **Topic 20 = Human influences (id `human-influences`, past papers `pp-unit21`, h3s `pp-21-x` labelled
    20.x), Topic 21 = Biotechnology (id `biotechnology`, `pp-unit20`, `pp-20-x` labelled 21.x)** — ids kept from the old
    order so links still work). "Exam Guide" `#exam-guide` first in the sidebar (papers/timing from the syllabus: P1/P2 45 min
    40 MCQ 30%, P3/P4 1h15 80 marks 50%, P5 1h15 / P6 1h 40 marks 20%; AO1 50 / AO2 30 / AO3 20; the **14** syllabus command
    words; key calculations; practical contexts; table/graph/drawing rules). "Illustrated Examples" `#illustrated` (10 original
    worked examples with SVGs, `st-illustrated-1`…`10`). **66 original notes SVGs** (Dec 2026, 2–5 per topic in all 21 topics, each right after the text it
    explains; ids prefixed `b-<section>-`; all ≤ 430 wide; independently reviewed against syllabus v3; deliberately no
    repeats of the Illustrated Examples or past-paper revision diagrams, so e.g. virus, fermenter, nitrogen cycle and
    sigmoid curve stay in the past papers only). Full QC + syllabus alignment done Nov 2026 (every Core/Supplement
    bullet covered and labelled, practical methods added, off-syllabus items tagged `key-term bg-term` "Background" /
    `.background-note`, e.g. deficiency symptoms, 2,4-D, loop of Henle, fitness).
    "Topical Past Papers" sidebar group: `#pp-unit1`…`#pp-unit21` (**290 questions** across 39 sub-topics, e.g. `h3#pp-14-3`):
    real 0610 Paper 4 (41/42/43) questions 2020–2026 (67 from May/June 2026 added Nov 2026), verbatim + cited, original
    answers, every answer checked against the mark schemes (papers from pastpapers.papacambridge.com; no examiner reports exist
    there for M/J 2020, M/J 2024, O/N 2023–2025 or M/J 2026, so those notes rely on the mark scheme only). 62 original
    "Revision diagram (not required by the question)" SVGs in the answers. Past-paper h3s keep the older grouped sub-topic
    names (e.g. 7.3 "Chemical Digestion and Absorption" spans syllabus 7.4–7.5). No "Get it marked" links. Timing tip says
    "under 1 minute per mark". Sidebar sub-topics as on Chemistry (arrow toggle, hover flyout, scroll-spy; same JS): notes h3
    ids `st-<section>-<n>` (e.g. `#st-transport-animals-2`), past-paper units list their `pp-` h3s. Figures with viewBox ≥ 440
    wide get `.diagram.wide`. Don't re-run the topical-past-papers renderer on this page: it would rebuild the sections and
    drop the diagrams and fixes (new questions were inserted with a one-off script instead).
  - `resources/igcse-chemistry-notes/` (0620, 2026–2028, 12 topics) plus "Exam Guide" section `#exam-guide` (papers/timing/
    command words/key relationships, from the official 2026–2028 syllabus **version 2**, Aug 2026: P1/P2 45 min 40 MCQ 30%,
    P3/P4 1h15 80 marks 50%, P5 1h15 / P6 1h 40 marks 20%) and "Illustrated Examples" `#illustrated` (10 original worked
    examples with SVG diagrams). Full QC + syllabus alignment done Nov 2026 (every calculation re-worked, every Core/Supplement
    bullet covered and labelled, off-syllabus items tagged `key-term bg-term` "Background" or `.background-note`).
    **64 original notes SVGs** (Dec 2026: 57 added, 3–6 per topic, each right after the paragraph/table it explains; ids
    prefixed `c<topic>-`; independently reviewed against the syllabus) + 10 in Illustrated Examples; figures with viewBox
    ≥ 440 wide get `.diagram.wide` (rule added Dec 2026; the new ones are all ≤ 430 so they fit a phone without scrolling).
    Sidebar sub-topics as on Accounting (arrow toggle, hover flyout, scroll-spy): notes h3 ids `st-<section>-<n>` (e.g.
    `#st-stoichiometry-5`). Each topic has a `a.pp-link-box` under its header and one at the end (`.end`) linking to its
    past-paper unit; the sidebar has a "Topical Past Papers" box (styled `.pdf-promo`) linking to the separate page.
    Old `#pp-…` hashes on the notes page are forwarded by JS to the past-papers page (owner asked for separate pages, Nov 2026).
  - `resources/igcse-chemistry-past-papers/` — **separate page** for Chemistry's Topical Past Papers: `#pp-unit1`…`#pp-unit12`
    (168 questions across 29 grouped sub-topics, e.g. `h3#pp-2-5` = 2.5–2.7 structures; sub-topic menu reuses the `pp-x-y`
    ids). Real 0620 Paper 4 (41/42/43) questions 2020–2025, verbatim + cited, original answers, 44 original SVG diagrams.
    Each unit starts with a "Revise the notes first" `a.pp-link-box` back to `../igcse-chemistry-notes/#<topic>`; sidebar has a
    "← Back to the notes" box. Same CSS/JS as the notes page. No "Get it marked" links (marking page only offers
    full-paper marking for Chemistry). Economics and Physics were split the same way; Biology, Business and Accounting still keep past papers inside their notes page. Figures sit in `figure.diagram`; `.example-block`
    text is italic, so the page sets `.diagram { font-style: normal }`.
  - `resources/igcse-chemistry-paper-6/` — **Paper 6 (Alternative to Practical)** page (Dec 2026, owner asked, based on her uploaded
    third-party P6 revision PDFs used as a topic checklist only). Revision notes (original): `#p6-guide` (format from syllabus
    v2: 1 h, 40 marks, 20%, AO3; question types Q1 5–9, Q2 15–20, Q3 6–11, Q4 planning 6; command words; examiner advice),
    `#p6-apparatus`, `#p6-separation`, `#p6-tests` (follows the qualitative-analysis notes printed in the 2026 papers: sulfite =
    acidified KMnO4, Ca orange-red / Ba light green flames, Fe2+ ppt browns on standing), `#p6-experiments`, `#p6-data`,
    `#p6-evaluation`, `#p6-planning` (6 original model plans); h3 ids `st-p6-<x>-<n>`. Practice: `#p6-paper` = the whole of
    0620/61/M/J/26 as a timed paper; `#p6-q1`…`#p6-q4` = 26 more real P6 questions by question type (6 / 4 / 6 / 10), h3 ids
    `pp-p6-<sec>-<n>`; all quotes verbatim + cited, figures redrawn as original SVGs, answers checked against mark schemes
    (no examiner reports exist for s20, s24, w23–w25, s26). **Burettes on Paper 6 are recorded to 1 d.p.** (mark schemes
    2020–26), not 2 d.p. Labelled "2026–2029 Syllabus" (2029 syllabus: no significant changes); Paper 6 prints the
    qualitative-analysis notes but **no Periodic Table**. Page CSS = notes CSS + `th { text-transform: none }` so units in headings keep their case.
    Built from fragments with scripts kept outside the repo; edit the page HTML directly now. Linked from the notes sidebar,
    exam guide and Topic 12, the past-papers sidebar and the hub.
  - `resources/igcse-biology-paper-6/` — **Biology Paper 6** page (Dec 2026, same layout as Chemistry's; labelled 2026–2029).
    Notes (original): `#b6-guide` (1 h, 40 marks, 20%, AO3; papers have moved from two ~20-mark questions to three since
    late 2022, so it teaches the jobs not question numbers; all 46 papers 2020–26 have a results table and a large drawing),
    `#b6-apparatus`, `#b6-tests` (food tests + hydrogencarbonate indicator), `#b6-experiments`, `#b6-drawing` (magnification,
    no unit on a magnification), `#b6-data`, `#b6-evaluation`, `#b6-planning` (6 original plans; plan mark schemes list ~9
    points, max 6, IV needs ≥2 values in 2024–26). Practice: `#b6-paper` = all of 0610/61/M/J/26; `#b6-p-inv` / `-p-draw` /
    `-p-data` / `-p-plan` = 31 more real questions by skill (6 / 7 / 8 / 10), h3 ids `pp-b6-<sec>-<n>`. Photos in the papers
    are redrawn as line illustrations with the printed line length in the caption. Linked from the Biology notes sidebar
    and exam guide, and the hub. Built from fragments outside the repo; edit the page HTML directly now.
  - `resources/igcse-physics-paper-6/` — **Physics Paper 6** page (Dec 2026, same layout as Biology's; labelled 2026–2029: the
    2029 syllabus says no significant changes). Notes (original): `#ph6-guide` (1 h, 40 marks, 20%, AO3; all 46 papers 2020–26
    have four questions, Q1–Q3 normally 11 marks each and Q4 always a 7-mark plan; every paper has a graph to plot; no
    formula list or reference notes are printed), `#ph6-instruments`, `#ph6-experiments`, `#ph6-rays`, `#ph6-data`,
    `#ph6-conclusions` (the ±10% "limits of experimental accuracy" check), `#ph6-evaluation`, `#ph6-planning` (6 original plans
    that match no real Q4); h3 ids `st-ph6-<name>-<n>`. Practice: `#ph6-paper` = all of 0625/61/M/J/26; `#ph6-p-mech` / `-p-thermal` /
    `-p-elec` / `-p-light` / `-p-plan` = 40 more real questions by topic (8 / 6 / 7 / 7 / 12), h3 ids `pp-ph6-<sec>-<n>`. Rules from the mark
    schemes: match the instrument (1.4 V not 1.40; ammeter 2 d.p.; lengths to the nearest mm, 4.0 not 4), pins ≥ 5.0 cm apart,
    gradient triangle ≥ half the line. No examiner reports exist for M/J 2020, O/N 2024, O/N 2025 or M/J 2026. Rulers/centimetre
    scales were added to figures students measure (captions say so). No shop promo (no Physics PDFs). Linked from the Physics notes
    sidebar and exam guide, the past-papers sidebar and the hub. Built from fragments outside the repo; edit the page HTML
    directly now.
  - `resources/igcse-economics-notes/` (0455 NEW syllabus 2027–2029, official syllabus PDF from cambridgeinternational.org
    `/Images/718148-2027-2029-syllabus.pdf`; 2027 specimen Paper 2 + mark scheme `/Images/718809-…`, `/Images/718805-…`).
    Exam Technique (P1 40 MCQ 1h 30%; P2 2h 80 marks 70%: Section A Q1 (a)–(f) 20 marks, Section B three from four, 2/4/6/8;
    only Section B (d) Discuss [8] is levels-marked (L3 6–8), Section A (f) Discuss [6] point-marked max 4 per side; AO weights;
    the 9 syllabus command words), 6 topics whose h3s are exactly the syllabus sub-topics (1.1–6.4, PED = 2.6, PES = 2.7),
    37 model answers, "Illustrated Examples" `#illustrated` (12 original worked examples, two per topic, SVGs drawn to scale).
    Full QC + syllabus alignment done Nov 2026 (every calculation re-worked, every syllabus bullet covered, independently
    reviewed); off-syllabus items tagged `key-term bg-term` "Background" / `.background-note` (micro vs macro, role of
    government, mobility of all factors, fixed exchange rates, pyramids/dependency ratio, etc.). 113 SVG diagrams in all;
    figures with viewBox ≥ 430 wide get `.diagram.wide`. Sidebar sub-topics as on Chemistry/Physics (arrow toggle, hover
    flyout, scroll-spy; same JS): notes h3 ids `st-<section>-<n>` (e.g. `#st-allocation-of-resources-6`), past-paper units
    list their `pp-` h3s.
    Each topic has `a.pp-link-box`es (under its header and `.end`) to its past-paper unit; sidebar `.side-link` box to the
    past-papers page; old `#pp-…` hashes forward there (split Nov 2026 with skill `split-past-papers`).
  - `resources/igcse-economics-past-papers/` — **separate page** for Economics' Topical Past Papers: `#pp-unit1`…`#pp-unit6`
    (187 questions across 38 sub-topics, `h3#pp-2-3` etc.) and `#pp-ped` (11 questions). Each unit opens with a "Revise the
    notes first" box back to the notes; same CSS/JS as the notes page. All real 0455 Paper 2 questions 2020–2025, verbatim + cited (`span.pp-ref`), with
    original exemplar answers; 68 SVG diagrams (60 added Nov 2026 as "Revision diagram (not required by the question)",
    reviewed). Headings keep the old (pre-2027) sub-topic numbers the papers were set on; a `.syl-tag` beside each heading
    gives the 2027–2029 number where it differs. Papers/mark schemes/examiner reports came from pastpapers.papacambridge.com.
    Paper 1 (MCQ) not covered. "Get it marked" links → marking page.
  - `resources/igcse-accounting-notes/` (0452 NEW syllabus 2027–2029: exam technique, 7 topics, 30 worked examples + "Illustrated Examples" section `#illustrated` (8 original examples, 11 inline SVG diagrams) + "Past-Paper Examples" sidebar group `#pp-t1`…`#pp-t7` (one section per syllabus topic; 55 real 0452 Paper 2 questions 2023–2026 (15 from F/M and M/J 2026 added Nov 2026; M/J 2026 Papers 21 and 23 are identical, cited as /21/), verbatim + cited, 83 original SVG diagrams, original model answers; figures checked against the mark schemes, new ones independently reviewed. Headings are numbered "Past paper 1…55" in page order; to add questions, insert blocks before each section's `p.pp-credit` and renumber. Note: `extract_questions.py` mislabels some Paper 2 question numbers (e.g. M/J/25 Jasmine is Q3 not Q4), so always take numbers from the printed paper; some column headings that wrap across lines in the PDF are not quoted verbatim, and a few advice answers use extra figures worked out from the paper, labelled as such). Full QC pass done Nov 2026 (every calculation re-worked, explanations corrected), then aligned with the official 2027–2029 syllabus PDF (owner uploaded it): syllabus terminology in the original notes (statement of profit or loss, allowance for irrecoverable debts, owner’s equity, uncredited deposits, statement of changes in equity), the ten syllabus ratios with syllabus formulas (ROCE = profit before interest ÷ capital employed), Paper 1 40 MCQs/1h30/30% and Paper 2 five 20-mark questions/1h45/70%, the 16 syllabus command words, and every topic bullet covered (incl. revaluation method, 7.3 data storage). Past-paper answers keep the older papers’ wording, with a note;
    `table.ledger` / `table.statement` layouts, `ledger colsN` adds the Dr/Cr divider; sidebar sub-topics: every sidebar item (7 notes topics, 4 worked-answer sections, Illustrated, the 7 past-paper sections) has an arrow toggle + `.subnav` list of its h3s (ids `st-<section>-<n>`, e.g. `#st-procedures-2`, `#st-pp-t5-15` deep-link; past-paper/answer h3 ids go by position, so they shift if blocks are inserted), inline list for the open topic, hover flyout on desktop, scroll-spy highlight. `tools/build-search-index.py` links search hits to `st-` anchors)
  - `resources/igcse-business-notes/` (**Cambridge IGCSE Business 0264**, 2027–2029 syllabus **version 2** (owner uploaded it,
    Nov 2026; `/Images/718123-2027-2029-syllabus.pdf`), which replaced Business Studies 0450; 2027 specimen mark schemes
    `/Images/718522-…` (P1) and `/Images/718525-…` (P2) from cambridgeinternational.org). Page title "IGCSE Business Notes".
    Exam Technique `#exam-technique` (P1 Short Answer & Data Response and P2 Case Study, each 1h30, 80 marks, 50%, four
    compulsory 20-mark questions; P1 parts (a) 2 · (b) 4 · (c) 6 · (d) 8 per the specimen, (d) point-marked 2 K + 2 App + 2 An
    + 2 Eval; P2 (a) 8 · (b) 12 levels-marked L1 1–4 / L2 5–8 / L3 9–12; AO weights 35/30/22/13 (P1 40/30/20/10, P2 30/30/25/15);
    the **8** syllabus command words). Six topics whose h3s are exactly the syllabus sub-topics (1.1–6.5: e.g. 2.1 HRM,
    2.4 Motivating employees, 4.2 Technology, 4.3 Sustainable production, 3.4 Legal controls, 6.4 Ethics, 6.5 Pressure groups)
    with h4s for each 1.1.1-style sub-sub-topic. Full QC + syllabus alignment done Dec 2026 (every calculation re-worked,
    every bullet covered, independently reviewed); off-syllabus items tagged `key-term bg-term` "Background" /
    `.background-note` (specialisation, PED, TQM, delayering, debt factoring, exchange-rate calculations, etc.).
    Key Formulas `#formulas` = the syllabus formula list (p.23–24) with worked examples. "Illustrated Examples"
    `#illustrated` (12 original worked examples, two per topic, 13 SVGs drawn to scale). 3 model-answer sections with
    original cases (Siti's Batik Studio, Arjun's FixIt, KL Scoot, BrewHaus) in the 0264 [2]/[4]/[6]/[8]/[12] format.
    "Topical Past Papers" sidebar group: `#pp-unit1`…`#pp-unit6` (148 questions across 25 sub-topics, `h3#pp-3-3` etc.).
    Real 0450 Paper 1 (11/12/13) and Paper 2 case-study (21/22/23, stimulus quoted from the insert) questions 2020–2025,
    verbatim + cited, original answers, 45 "Revision diagram (not required by the question)" SVGs (Dec 2026, reviewed);
    headings keep the old 0450 sub-topic numbers with a `.syl-tag` giving the 0264 number; questions on content not in 0264
    carry a "Background for 2027–29" tag; "Get it marked" links → marking page. Sidebar sub-topics as on Chemistry (arrow
    toggle, hover flyout, scroll-spy; same JS): notes h3 ids `st-<section>-<n>` (e.g. `#st-operations-4` = 4.4), past-paper
    units list their `pp-` h3s. Figures with viewBox ≥ 440 wide get `.diagram.wide`.
  - `resources/igcse-physics-notes/` (0625, 2026–2028, official syllabus **version 2**, Dec 2025; all six topics, one section per
    sub-topic: 1.1–1.8 Motion/forces/energy (ids `physical-quantities`, `motion`, `mass-weight`, `density`, `forces`, `turning-effect`,
    `momentum`, `energy-work-power`, `energy-resources`, `pressure`), 2.1–2.3 Thermal, 3.1–3.4 Waves, 4.1–4.5 Electricity & magnetism
    (`magnetism`, `electric-charge`, `current-voltage-resistance`, `electrical-energy`, `circuits`, `circuit-components`,
    `practical-electricity` = syllabus 4.4 "Electrical safety", `em-induction`, `motor-effect`, `transformer`), 5.1–5.2 Nuclear,
    6.1–6.2 Space; plus "Exam Guide" `#exam-guide` (papers/timing/15 syllabus command words/symbols+units/practical skills, all
    from the syllabus: P1/P2 45 min 40 MCQ 30%, P3/P4 1h15 80 marks 50%, P5 1h15 / P6 1h 40 marks 20%), "Key Equations"
    (every equation in topics 1–6, Supplement-tagged) and "Illustrated Examples" `#illustrated` (10 original worked examples with
    SVGs); landing section is 1.1. Full QC + syllabus alignment done Nov 2026 (every calculation re-worked, every Core/Supplement
    bullet covered and labelled; off-syllabus items tagged `key-term bg-term` "Background" / `.background-note`). **88 original notes SVGs** (Dec 2026: 46 added,
    aimed at sections that had none and Paper 4 drawing topics, each right after the text it explains; ids prefixed
    `p-<section>-`; independently reviewed against the syllabus; all new ones ≤ 430 wide so they fit a phone) + 10 in Illustrated Examples;
    `.formula-box`, `.nuclide` (A/Z stacked) classes; figures with viewBox ≥ 440 wide get `.diagram.wide` (scroll inside the figure
    on phones so labels stay legible). Sidebar sub-topics as on Chemistry (arrow toggle, hover flyout, scroll-spy): notes h3 ids
    `st-<section>-<n>` (e.g. `#st-motor-effect-6`), past-paper units list their `pp-` h3s. Malaysian mains quoted as 230 V.
    No Physics PDFs yet, so no shop promo box.)
    Each notes topic links to its past-paper unit (`a.pp-link-box`), sidebar `.side-link` box; old `#pp-…` hashes forward.
  - `resources/igcse-physics-past-papers/` — **separate page** (split Nov 2026): `#pp-unit1`…`#pp-unit6` (180 questions across 31 sub-topics; `h3#pp-1-5-1` etc.).
    Real 0625 Paper 4 (41/42/43) questions 2020–2025, verbatim + cited, original answers, 50 SVG diagrams (41 added Nov 2026,
    reviewed); parts on content dropped from the 2026–2028 syllabus (logic gates etc.) skipped. A few papers say take g = 10 N/kg
    and their answers follow that. No "Get it marked" links (marking page only offers full-paper marking for Physics).
  - `resources/igcse-maths-notes/` (Dec 2026, owner chose 0580; labelled exams 2025–2030: the 2028–2030 content is the same as 2025–2027). Core and
    Extended on one page: Extended-only material has `key-term` "Extended", everything else is for both. `#exam-guide` (P1/P3 Core 1h30 80 marks,
    P2/P4 Extended 2h 100 marks, 50% each; P1/P2 non-calculator; no multiple-choice papers; 13 command words), `#formulas` (given / not given),
    then 34 topic sections from `#number-sets` (1.1–1.3) to `#cumulative-histograms` (9.6–9.7). 153 original worked examples, 75 original SVG
    figures (≤ 380 wide), 148 "Try these" questions with answers in `details`. Independently reviewed
    against the syllabus (box-and-whisker plots were removed from 0580 in 2025: do not add them). Markup: `.m` maths text, `.fr` stacked fraction, `.rt` root, `.cv` column
    vector, `.ov` vector arrow, `.h` visually hidden text so search reads "3 / 4". h3 ids `st-<section>-<n>`. No past papers,
    flashcards or My Progress link yet. Built from fragments outside the repo; edit the page HTML directly now.
  - Short guides (single article pages, no sidebar; indexed for search through `GUIDES` in `tools/build-search-index.py`, by `h2 id`):
    - `resources/igcse-physics-formula-sheet/` (Dec 2026): 55 formulas (23 Core, 32 Supplement) taken from Key Equations in the Physics
      notes, so change both together; Core/Extended filter, "Test yourself" hides formulas, print layout, 14 original practice questions.
    - `resources/igcse-economics-essay-structure-guide/` (Dec 2026, 0455 2027–2029): paragraph shape, frames for Explain [4] / Analyse [6] /
      Discuss [6] / Discuss [8], one answer at three levels, evaluation table, 12 original [8] essay plans.
    - `resources/igcse-chemistry-past-paper-technique/` (older).
  - `resources/igcse-chemistry-multiple-choice/` (Dec 2026, owner asked; pilot for other subjects): 129 **original** MCQs for 0620 Papers 1/2
    (79 Core, 50 Supplement `li.mcq.sup`), 10–12 per topic in `section.topic[data-topic]` with `h2 id` = notes section name (`#metals` opens
    it). Each `li.mcq` holds `data-a` (0–3 = A–D), a stable `data-q` id (don't change: saved scores use it), `.opts` buttons, `.ex` explanation
    with a link to the notes `st-` anchor; `.key` is the print-only answer list (keep it in step with `data-a`). Core/Extended switch, instant
    marking saved in localStorage `pt-mcq:chemistry`, timed test (40 questions, 45 min, topic weights in `WEIGHTS`; each topic needs at
    least that many Core questions), print = questions then answers. No real Cambridge MCQs are quoted. Letters are balanced A–D
    and numerical options run in ascending order, as in the real papers. If the count changes, update the hub card and both Chemistry sidebar boxes.
  - `resources/igcse-biology-multiple-choice/` (Dec 2026, same build, markup and rules as the Chemistry one; its CSS and JS are copies, so change
    all three subjects together): 183 original MCQs for 0610 Papers 1/2 (129 Core, 54 Supplement), 6–12 per topic in all 21 topics, scores in
    `pt-mcq:biology`. Past papers link in "Keep going" → notes `#pp-unit1`. Count also appears on the hub card and the Biology sidebar box.
  - `resources/igcse-physics-multiple-choice/` (Dec 2026, same build and rules): 183 original MCQs for 0625 Papers 1/2 (123 Core, 60 Supplement) in
    **14 grouped topics** (the notes have 28 sections; `h2 id` = the first notes section in the group, e.g. `#circuits` also covers circuit
    components and electrical safety), 11 SVGs, g = 9.8, scores in `pt-mcq:physics`. Count also on the hub card and both Physics sidebar boxes.
    SVGs on these pages must not use `id`/`url(#…)` (markers, gradients): the timed test copies questions and strips ids, so arrowheads vanish.
  - `resources/igcse-economics-multiple-choice/` (106 questions, 9 grouped topics, 60-minute test) and `resources/igcse-accounting-multiple-choice/`
    (84 questions, 7 topics, 90-minute test), Dec 2026: same build and rules as the science ones but no Core/Extended switch (one tier).
    Topic `h2 id`s are not always notes section names. Business has none: 0264 has no multiple-choice paper. A CSS/JS fix must go in all five pages.
  - `resources/igcse-flashcards/` (Dec 2026): one page, 440 original cards (Biology 104, Chemistry 78, Physics 90, Economics 50, Business 55,
    Accounting 63). Each `section.subj#<subject>` holds `section.deck#<subject>-<notes section id>`; each card is a `div[data-c]` with `dt`/`dd`
    (`.sup` = Supplement, hidden on Core). Don't change `data-c`: saved progress (`pt-cards`) uses it. Links: `#physics`, `#physics-forces`,
    `#physics-all`. Counts also on the hub card (data-subject "All subjects", shown under all six filters) and in each notes sidebar box.
  - `resources/my-progress/` (Dec 2026, owner asked): reads the saved quiz (`pt-mcq:<subject>`) and flashcard (`pt-cards`) results in the student's
    browser and shows, per subject (`#chemistry` etc.), totals, "Revise next" (max 3), every topic with a Strong / In progress / Needs work /
    Not started label, and an editable WhatsApp report ("Send to Paula" / "Send to a parent" / Copy). Saves nothing itself. Question and card
    ids come from `data.js`: **after adding or changing quiz questions or flashcards run** `python3 tools/build-progress-data.py`. Economics quiz topics
    are grouped into the 6 flashcard topics by `GROUP` in that script. Linked from the hub, the five quiz pages and the flashcards (`p.mine`).
  - Notes additions, Dec 2026: Economics Topic 4 got 9 SVGs and Accounting 10 (at least one in Topics 1–6); 13 Chemistry and 12 Physics worked
    examples; 8 "Weigh it up" h4 boxes in Business, most with a "Judgement in action" example.
  - **A Level notes** (Cambridge International, owner asked Dec 2026; four stages: 1 AS Biology, 2 AS Chemistry 9701, 3 A2 Biology, 4 A2 Chemistry; AS and A2 on
    separate pages; show the owner after each stage. Topical past papers added Jan 2027, see below; no quizzes or flashcards yet). Hub cards use data-level "A Level"; its filter button is back.
    - `resources/as-biology-notes/` (stage 1, Dec 2026; **9700**, labelled exams 2025–2030: the 2025–2027 and 2028–2030 syllabuses, both version 2, have the same
      learning outcomes and papers). `#exam-guide` (P1 1h15 40 MCQ 31%, P2 1h15 60 marks 46%, P3 2h 40 marks 23% of AS; 17 command words; Paper 3 practical and
      maths skills), then 11 topics in syllabus order: `#cell-structure`, `#biological-molecules`, `#enzymes`, `#membranes-transport`, `#mitotic-cell-cycle`,
      `#nucleic-acids`, `#transport-plants`, `#transport-mammals`, `#gas-exchange`, `#infectious-diseases`, `#immunity`. h3 ids `st-<section>-<n>`, numbered as the
      syllabus (1.1, 1.2 …). 91 original SVG figures (≤ 430 wide), 26 worked examples, 81 practice questions, a checklist per topic. Same CSS/JS and markup as the Maths notes
      (`.m`, `.fr`, `details` answers); marks shown with `.mk`. Statistics (chi-squared, t-test, SD) belong to A2 and are left out on purpose. Independently reviewed
      against the syllabus. Built from fragments outside the repo; edit the page HTML directly now.
    - `resources/as-chemistry-notes/` (stage 2, Dec 2026; **9701**, labelled exams 2025–2030: both syllabuses have the same content). `#exam-guide` (same papers
      and shares as Biology; 22 command words; Paper 3 with the printed qualitative-analysis tables), then 22 topics in syllabus order: `#atomic-structure`, `#stoichiometry`,
      `#chemical-bonding`, `#states-of-matter`, `#chemical-energetics`, `#electrochemistry`, `#equilibria`, `#reaction-kinetics`, `#periodic-table`, `#group-2`, `#group-17`,
      `#nitrogen-sulfur`, `#organic-introduction`, `#hydrocarbons`, `#halogen-compounds`, `#hydroxy-compounds`, `#carbonyl-compounds`, `#carboxylic-acids`, `#nitrogen-compounds`,
      `#polymerisation`, `#organic-synthesis`, `#analytical-techniques`. 81 original SVG figures (≤ 430 wide), 82 worked examples, 163 practice questions, a checklist per topic.
      Same markup as the Biology page plus `.nuc` (mass number over atomic number). Values follow the syllabus Data section (bond energies, electronegativities). Independently
      reviewed against the syllabus. Built from fragments outside the repo; edit the page HTML directly now.
    - `resources/a2-biology-notes/` (stage 3, Dec 2026; **9700**, labelled exams 2025–2030). `#exam-guide` (P4 2h 100 marks 38.5% of A Level, P5 1h15 30 marks 11.5%; planning,
      analysis and evaluation skills), `#statistics` (SD, SE, 95% CI, error bars, choosing a test; degrees of freedom are not given in the exam), then 8 topics in syllabus order:
      `#energy-respiration`, `#photosynthesis`, `#homeostasis`, `#control-coordination`, `#inheritance`, `#selection-evolution`, `#classification-biodiversity`, `#genetic-technology`
      (12–19). 76 original SVG figures (≤ 430 wide), 34 worked examples, 80 practice questions, a checklist per topic. Same markup as the AS page plus `.bar` (x̄). Independently
      reviewed against the syllabus. Built from fragments outside the repo; edit the page HTML directly now.
    - `resources/a2-chemistry-notes/` (stage 4, Dec 2026; **9701**, labelled exams 2025–2030). `#exam-guide` (P4 2h 100 marks 38.5% of A Level, P5 1h15 30 marks 11.5%; 22 command words;
      planning, data and evaluation skills with a model plan), then 15 topics in syllabus order (23–37): `#energetics-entropy`, `#electrochemistry`, `#equilibria`, `#reaction-kinetics`,
      `#group-2`, `#transition-elements`, `#organic-introduction`, `#arenes`, `#halogen-compounds`, `#hydroxy-compounds`, `#carboxylic-acids`, `#nitrogen-compounds`, `#polymerisation`,
      `#organic-synthesis`, `#analytical-techniques`. 79 original SVG figures (≤ 430 wide), 76 worked examples, 87 practice questions, a checklist per topic. Same markup as the AS page.
      E° values, NMR shifts and other data follow the syllabus Data section. Independently reviewed against the syllabus. Built from fragments outside the repo; edit the page HTML directly now.
    - **A Level topical past papers** (Jan 2027, owner asked), one page each, same CSS/JS and answer buttons as `igcse-chemistry-past-papers`: `resources/as-biology-past-papers/` (135 questions,
      Paper 2), `a2-biology-past-papers/` (114, Paper 4), `as-chemistry-past-papers/` (192, Paper 2), `a2-chemistry-past-papers/` (165, Paper 4). Real 9700/9701 questions 2022–2025, verbatim + cited,
      original answers checked against the mark schemes and independently reviewed. Sections `#pp-unitN` (N = syllabus topic number), h3 `pp-N-n`. Each notes topic has `a.pp-link-box`es (top and `.end`) to its
      unit. "Note:" lines under a question are ours, not Cambridge's. Questions needing photos or detailed graphs were left out. Examiner reports exist only for 2022, 2023 and F/M 2025, so other
      questions make no claim about what students usually do. The question counts also appear on the hub cards, in DEPLOY.md and in the notes boxes. Papers 1, 3 and 5 are not covered. Edit the page HTML directly now.
    - `resources/a-level-biology-key-definitions/` (written Dec 2026, was a hidden stub): 303 original AS and A2 definitions, one `div.fx` each inside `h2 id` = the notes
      section id; "Hide definitions" / "Hide terms" self-test, print layout. If the count changes, update the intro, meta description, hub card and DEPLOY.md.
- `marking/` — paid past-paper marking page: full past papers (Chem/Phys/Bio/Maths) RM10–30 per paper, cheaper in batches;
  questions RM10–20 / essays RM20–40 (Business/Econ/English); 48-hour turnaround; form opens WhatsApp prefilled.
  Accounting not yet listed (owner to decide). Economics model answers have "Get it marked" links that prefill the form.
- `shop/` — PDF notes shop: embeds 4 Payhip product pages (`payhip-embed-page`, data-keys `oVPXO`, `F1jYU`, `mJxkK`, `qWKMF`; one shared embed-page.js script). Linked from the nav on the
  homepage, hub, marking and Bio/Chem notes pages, a "Get these notes as a PDF" box in the Bio/Chem sidebars, and
  "PDF available" tags on the Bio/Chem hub cards. Add new subjects here when their PDFs go on Payhip.
- Show/hide answers: `resources/pp-answers.js` (loaded before `../search.js` on every page with `span.pp-ref`: Accounting,
  Biology and Business notes, Chemistry/Economics/Physics past-papers pages). It hides each past-paper answer behind a
  "Show answer" button (question = first bold-only paragraph in the `example-block`; Accounting's multi-part blocks get one
  button per bold "(a)…" part) plus its "Why this scores" box, and adds one "Show all answers" switch per section;
  printing shows everything. A `div.pp-stimulus` between two parts stays visible (it ends the previous part's answer). `make_offline.py` pastes it into offline copies. Any new past-paper page must load it.
- Drawing: `resources/draw.js` adds a "Draw" button (pen, highlighter, rubber, 4 colours each, undo, clear); drawings are
  saved per section in the student's browser (localStorage), each stroke pinned to the paragraph/heading/figure/table row
  under its middle so it follows reflow. Two fingers scroll while drawing; after a stylus is used, one finger scrolls.
  Toolbar "Board" button opens a full-screen blank whiteboard (optional squared paper; one board per browser, key
  `pt-draw:whiteboard`) for working things out or teaching on a shared screen.
  On every notes and past-paper page (Dec 2026), loaded just before `../search.js`; a new notes page must load it too.
  `make_offline.py` pastes it into offline copies (rebuild the Order Maker to pick it up).
- Search: `resources/search.js` + `resources/search-index.json` (hits link to `st-`/`pp-` h3 anchors). **Rebuild after editing notes:** `python3 tools/build-search-index.py`.
  New notes page → add to `PAGES` in that script and include `<script src="../search.js"></script>`.
- `sitemap.xml`, `DEPLOY.md` (structure + search instructions).
- Skill `.claude/skills/paula-web-design/`: designs or restyles pages for all three of Paula's sites (hub, SEO portfolio, this
  site) in a saved style; the "hub" style is the first one (`styles/hub-style.md` + `.css`).
- Skill `.claude/skills/igcse-topical-past-papers/`: builds topical past-paper Q&A sections for any IGCSE notes page
  (download papers, extract questions, parallel writer agents, verbatim validator, renderer). Used for Economics, Physics, Business, Chemistry and Biology. pastpapers.co sits behind a Cloudflare bot check; use PapaCambridge.
  Its renderer targets the notes page; Chemistry, Economics and Physics past papers now live in `resources/igcse-<subject>-past-papers/`.
- Skill `.claude/skills/split-past-papers/`: one command moves a subject's `pp-` sections into `resources/igcse-<subject>-past-papers/`
  with link boxes both ways, old-link forwarding and all followers (search, sitemap, hub card, DEPLOY.md); includes a
  Playwright checker. Applied to Economics and Physics (Nov 2026); dry-run tested on Biology, Business and Accounting, not yet
  applied to them (owner to choose).

## Conventions for new notes pages
Same component classes as existing notes pages: `section-header/form-badge/purpose`, `structure-card/step`, `conventions/convention-item`,
`table-wrap`, `example-block/ex-label`, `tip-box`, `mistake-box`, `checklist`, `key-term` (Supplement tag for Bio/Chem only),
`figure.diagram` with inline SVG. Add: homepage subject card link (`a.subject-card` + "Free notes →"), hub card, sitemap entry,
DEPLOY.md line, search index entry.

## PDFs (built outside the repo)
Sold as two products per subject, delivered as zips to the owner (not in this repo):
- **Compact Revision Notes** (one PDF per subject, condensed, each topic on a new page) and
- **Detailed Notes** (one PDF per topic, spacious layout, own cover).
- Done: Biology, Chemistry, Accounting (compact + detailed); Economics (compact only).
- Each has an unlocked master copy and a locked "FOR SELLING" copy: AES-256 password to open, print allowed, copy/edit blocked,
  faint "© Paula · IGCSE Tutor" diagonal watermark + "For personal use only" line. Passwords are kept privately by the owner —
  never commit them.
- Built with Playwright/Chromium HTML→PDF (`page.pdf`, A4) + PyMuPDF for page numbers, watermark and encryption. The build
  scripts lived in a temporary session folder and are NOT in the repo; recreate from the notes pages' HTML if needed.
- **Study pack builder (Nov 2026):** `tools/study-pack/build_study_pack.py <subject> --out <dir outside repo>` builds Compact PDF +
  one Detailed PDF per section + Obsidian vault + READ ME FIRST.txt + zip straight from the live notes page (see its README).
  Owner chose no open-password; copy/edit blocked, © watermark/footer, no website mentions, past papers left out.
  Chemistry pack built 28 Nov 2026, last rebuilt 24 Dec 2026 with the 13 new worked examples and the new corners (compact 108 pp, detailed 14 PDFs/153 pp, vault 15 notes/76 diagrams) with a Shopee
  listing text + two 1080² listing images (made outside the repo, sent to the owner).
  Biology pack rebuilt 10 Dec 2026 after the 66 new notes diagrams (compact 123 pp, detailed 23 PDFs/178 pp, vault 24 notes/
  76 diagrams; the 62 past-paper SVGs are left out) + new listing images. Contents page numbers now come from the PDF's named
  destinations (text search put short titles like "Enzymes" on the wrong page). The website check ignores ordinary
  "marking point" wording and also flags past-paper material (UCLES, paper references).

- **A Level packs (Jan 2027):** the study pack builder also takes `as-biology`, `a2-biology`, `as-chemistry`, `a2-chemistry`. Owner decided: sell AS,
  A2 and a bundle of both per subject; past papers left out. AS Biology is the sample shown first; prices suggested, not yet confirmed.
  Obsidian tables with formulas (`H₂O` split over three lines) were fixed in the builder on 1 Jan 2027, so the Chemistry and Biology packs and the
  Order Maker built before then need rebuilding.

## Offline personal copies (selling on Shopee)
- `tools/offline-edition/make_offline.py <subject> --buyer "Name" --order N --out <folder outside repo>` makes one
  self-contained HTML file per buyer (works offline, embedded DM fonts, notes + past papers merged, no password).
  Owner chose **no password, just names**: Paula's © and the buyer's name/order on a top banner, every section header,
  a faint diagonal watermark, title and footer. Never write buyer copies into the repo (script refuses).
  Top bar in copies = Home (About page made from the homepage, `about_page.py`), Notes, WhatsApp; owner asked that copies
  never mention or link to the free site (no Resources/Marking/Shop, no "free notes", no marking card) — script enforces it.
  The Paper 6 pages are not part of the copies: `drop_paper6()` removes the boxes that link to them.
- **Order Maker** (`tools/offline-edition/build_order_maker.py --out <dir>`): one ~3 MB `Order-Maker.html` the owner keeps on her
  laptop; makes buyer copies in the browser with no tokens (identical to make_offline.py output). Rebuild and send it to her
  whenever notes change (shows its build date). With `--packs chemistry` (default) it embeds the Chemistry study pack and,
  when "Full study pack" is ticked, saves one zip per buyer: pack + `4 Interactive Notes (personal copy).html` (owner chose
  option C, 28 Nov 2026, and to **keep the past papers in the paid web copy** despite the resale caution). Current build:
  `--packs chemistry,biology` (~43 MB, last rebuilt 24 Dec 2026); each pack adds ~9–11 MB, so over ~40 MB switch to one Order Maker per subject.
  Shopee listing text + 1080² images updated for the 4-format pack (kept outside the repo).
  Listing images (cover, contents + 4 real sample pages) now come from `tools/study-pack/listing_images.py` (see its README).
- Shopee: digital items use the "Virtual Goods" shipping channel, which since 1 Sep 2026 needs Seller KYC as a
  Registered Business (SSM) — owner to confirm her shop status. Delivery = send the file/link per order.

## Editable editions (Obsidian / handwriting PDF / Word)
- Converter scripts in `tools/note-editions/` (see its README). Done: Chemistry (vault, GoodNotes PDF, Word), Biology (vault, GoodNotes PDF).
- Note sources + PDF build files are in the owner's private **Paula-Notes-Build-Kit.zip** (never commit them; repo is public).
  Ask the owner to upload it, set `NOTES_SRC` to its `sources/` folder, then run the scripts.

## Open items / ideas
- Owner to confirm dates: tutoring since 2020 vs 2021; A Level certificate shows June 2022 series.
- Official syllabus PDFs can be downloaded from the subject
  page on cambridgeinternational.org (link "2026-2028 syllabus" → `/Images/<id>-2026-2028-syllabus.pdf`).
- Business notes now follow 0264 (P1 4×20: 2/4/6/8; P2 case 4×20: 8/12). No real 0264 papers exist yet (first exams 2027);
  when they appear, past-paper sections could add them. Owner's sample questions were OxfordAQA 9225 style; model answers use original cases.
- Possible next: Maths practice quiz and flashcards feeding My Progress (promised next), mock papers, Physics PDFs, Business PDFs, Economics detailed PDFs, custom domain
  (Cloudflare Pages or Netlify), Accounting on the marking page, store name (top picks: "Notes by Paula", "A* Starts Here").
