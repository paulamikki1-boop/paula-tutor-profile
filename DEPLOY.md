# Deployment Notes

## Static Site

This site is deployed as a collection of static HTML files. No build step is required. All CSS and JS are inline within each HTML file.

## Directory Structure

```
/
├── resources/
│   ├── index.html                              — Resource hub (filterable card grid)
│   ├── _template-pdf.html                      — Template for PDF-primary resources
│   ├── _template-notes.html                    — Template for written notes resources
│   ├── igcse-chemistry-past-paper-technique/
│   │   └── index.html                          — Full resource page
│   ├── igcse-economics-notes/
│   │   └── index.html                          — Full resource page (exam technique, 6 topics, illustrated examples, model answers, topical past papers)
│   ├── igcse-economics-past-papers/
│   │   └── index.html                          — Topical Past Papers (198 questions by topic; each unit links back to its notes)
│   ├── igcse-chemistry-notes/
│   │   └── index.html                          — Full resource page (Exam Guide, all 12 topics, illustrated examples; each topic links to its past papers)
│   ├── igcse-chemistry-past-papers/
│   │   └── index.html                          — Topical past papers (168 real 0620 Paper 4 questions by topic; each unit links back to its notes)
│   ├── igcse-chemistry-multiple-choice/
│   │   └── index.html                          — Papers 1/2 practice: 129 original questions by topic, instant marking, 40-question timed test
│   ├── igcse-chemistry-paper-6/
│   │   └── index.html                          — Paper 6 (Alternative to Practical): revision notes, a full real practice paper, real questions by question type
│   ├── igcse-biology-multiple-choice/
│   │   └── index.html                          — Papers 1/2 practice: 183 original questions by topic, instant marking, 40-question timed test
│   ├── igcse-biology-paper-6/
│   │   └── index.html                          — Biology Paper 6 (Alternative to Practical): revision notes, a full real practice paper, real questions by skill
│   ├── igcse-accounting-notes/
│   │   └── index.html                          — Full resource page (7 topics + worked examples + 8 illustrated examples with diagrams + 40 past-paper examples by topic)
│   ├── igcse-business-notes/
│   │   └── index.html                          — Full resource page (0264 syllabus: exam technique, 6 topics, formulas, 12 illustrated examples, model answers, 148 topical past-paper questions)
│   ├── igcse-maths-notes/
│   │   └── index.html                          — Full resource page (0580, Core + Extended: exam guide, formulas, 9 topics, worked examples, practice questions)
│   ├── igcse-physics-notes/
│   │   └── index.html                          — Full resource page (topics 2, 3, 5, 6 so far; 1 and 4 marked "Soon")
│   ├── igcse-physics-past-papers/
│   │   └── index.html                          — Topical Past Papers (180 questions by topic; each unit links back to its notes)
│   ├── igcse-physics-multiple-choice/
│   │   └── index.html                          — Papers 1/2 practice: 183 original questions by topic, instant marking, 40-question timed test
│   ├── igcse-economics-multiple-choice/
│   │   └── index.html                          — Paper 1 practice: 106 original questions by topic, 40-question timed test (60 min)
│   ├── igcse-accounting-multiple-choice/
│   │   └── index.html                          — Paper 1 practice: 84 original questions by topic, 40-question timed test (90 min)
│   ├── igcse-flashcards/
│   │   └── index.html                          — 440 flashcards for six subjects, by topic; progress saved in the browser
│   ├── my-progress/
│   │   ├── index.html                          — quiz scores and flashcards by topic, what to revise next, send to Paula or a parent
│   │   └── data.js                             — made by tools/build-progress-data.py; re-run after changing questions or cards
│   ├── igcse-physics-paper-6/
│   │   └── index.html                          — Physics Paper 6 (Alternative to Practical): revision notes, a full real practice paper, real questions by type
│   ├── igcse-biology-notes/
│   │   └── index.html                          — Full resource page (all 21 topics, sidebar-navigated)
│   ├── as-biology-notes/
│   │   └── index.html                          — Full resource page (Cambridge 9700 AS Level, 11 topics, exam guide with Paper 3 and maths skills)
│   ├── a2-biology-notes/
│   │   └── index.html                          — Full resource page (Cambridge 9700 A2, topics 12–19, exam guide for Papers 4 and 5, statistics)
│   ├── as-chemistry-notes/
│   │   └── index.html                          — Full resource page (Cambridge 9701 AS Level, 22 topics, exam guide with Paper 3 and maths skills)
│   ├── a2-chemistry-notes/
│   │   └── index.html                          — Full resource page (Cambridge 9701 A2, topics 23–37, exam guide for Papers 4 and 5)
│   ├── as-biology-past-papers/
│   │   └── index.html                          — Topical Past Papers (9700 Paper 2, 135 questions by topic; each topic links back to its notes)
│   ├── a2-biology-past-papers/
│   │   └── index.html                          — Topical Past Papers (9700 Paper 4, 114 questions by topic; each topic links back to its notes)
│   ├── as-chemistry-past-papers/
│   │   └── index.html                          — Topical Past Papers (9701 Paper 2, 192 questions by topic; each topic links back to its notes)
│   ├── a2-chemistry-past-papers/
│   │   └── index.html                          — Topical Past Papers (9701 Paper 4, 165 questions by topic; each topic links back to its notes)
│   ├── igcse-english-writing-forms/
│   │   └── index.html                          — Full resource page (sidebar-navigated notes)
│   ├── a-level-biology-key-definitions/
│   │   └── index.html                          — 303 AS and A2 definitions by topic (9700), hide terms or definitions to self-test, print
│   ├── igcse-physics-formula-sheet/
│   │   └── index.html                          — Formula sheet: 55 formulas, Core filter, self-test, print, practice
│   └── igcse-economics-essay-structure-guide/
│       └── index.html                          — Paper 2 essay guide: frames, three-level answer, 12 plans
├── shop/
│   └── index.html                              — PDF notes shop (4 Payhip product embeds)
├── assets/
│   └── resources/                              — PDF files go here as [slug].pdf
├── sitemap.xml
└── DEPLOY.md
```

## Email Capture Form Endpoint

The PDF template (`_template-pdf.html`) includes an optional email capture form that posts to `/api/send-resource`. This endpoint does not exist yet and must be wired up before the form will work. The direct PDF download link works independently of the form.

### Endpoint Specification

**URL:** `POST /api/send-resource`

**Request body** (JSON or form-encoded):

| Field           | Type   | Description                              |
|-----------------|--------|------------------------------------------|
| `name`          | string | The user's name                          |
| `contact`       | string | Email address or WhatsApp number         |
| `resource_slug` | string | Slug identifying which resource PDF      |

**Expected behaviour:**

1. Look up the PDF at `/assets/resources/{resource_slug}.pdf`
2. Send the PDF to the provided contact (email with attachment, or WhatsApp link)
3. Optionally store the contact for future resource update notifications
4. Return a success/error JSON response

### Implementation Options

Choose one of these approaches:

- **Netlify Functions:** Create `netlify/functions/send-resource.js`. Use Nodemailer or SendGrid to send the email. Set SMTP credentials as environment variables.
- **Formspree:** Replace the form action with your Formspree endpoint URL (`https://formspree.io/f/YOUR_FORM_ID`). Formspree handles delivery but does not attach the PDF — include the PDF download link in the auto-reply instead.
- **Google Apps Script:** Deploy a Web App that receives the POST, sends the PDF via Gmail, and logs the contact to a Google Sheet.
- **Custom API:** Deploy a serverless function (AWS Lambda, Vercel, Cloudflare Workers) that handles the POST, sends the email, and logs the contact.

### Environment Variables (if using Netlify Functions or custom API)

```
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=your-email@example.com
SMTP_PASS=your-password
FROM_EMAIL=paula@yourdomain.com
SITE_URL=https://yourdomain.com
```

## Adding New Resources

1. Create a new folder under `/resources/` with the resource slug as the folder name.
2. Copy either `_template-pdf.html` or `_template-notes.html` into the folder as `index.html`.
3. Replace all `[placeholder]` values in the template.
4. If the resource has a PDF, place it at `/assets/resources/[slug].pdf`.
5. Add a card for the resource in `/resources/index.html` inside the `#cards-grid` div.
6. Add a `<url>` entry in `/sitemap.xml`.
7. Update the related resources blocks on other pages as appropriate.

## Search

The search box on the Resources page and in each notes page's sidebar uses `resources/search.js` with the index file
`resources/search-index.json`. After adding or editing a notes page, rebuild the index from the repository root:

```
python3 tools/build-search-index.py
```

To include a new notes page in search, add it to `PAGES` in `tools/build-search-index.py` and add
`<script src="../search.js"></script>` before `</body>` on that page.
