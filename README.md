# Enqodex Quantum

Phase 1–4 interactive static build for a quantum physics learning and research platform, with a Phase 3 research pipeline/editorial gate and a Phase 4 retrieval tutor plus browser-local dashboard.

**Live site:** <https://enqodex-svg.github.io/quantum/>

This build includes:

- **Phase 1:** homepage, learning hub, 6 core lessons, 10 encyclopedia terms, 9 scientist profiles, 6 peer-reviewed research seed entries, universal search, applications, and static legal/about pages.
- **Phase 2:** 8 interactive simulations, 3 learning paths, 6 self-check quizzes, 6 formal assessments with submit/review/70% pass mark, local lesson completion and path progress, and an interactive 14-node knowledge map with kind filters and an accessible list view.
- **Phase 3:** an arXiv/OpenAlex research pipeline that fetches recent work, verifies metadata, deduplicates, classifies topics, prepares summaries, writes a daily digest and a review queue, and exposes an approval/rejection CLI. The front page and research portal surface the pipeline and digest; the review queue remains an internal CLI/page, not linked from public navigation. Pipeline output is never published automatically; only items approved through `review.py` can appear as public research.
- **Phase 4:** a retrieval-only quantum tutor with 91 indexed entries and cited source links, a browser-local profile/dashboard (lesson progress, quiz/assessment history, bookmarks, recommendations, JSON export/import/reset), Phase 4 links on lessons and terms, and quiz/assessment result tracking. No server accounts, LLM endpoint, or cross-device sync; the tutor never invents answers and shows a fallback when no indexed content matches.

The site is fully static. The build step generates HTML from Python content modules and copies assets into `dist/`.

## Run locally

```bash
cd /Volumes/Kingston/quantum
python3 build.py
python3 -m http.server 8123 --bind 0.0.0.0 --directory dist
```

Open <http://localhost:8123/>.

Or use the helper:

```bash
cd /Volumes/Kingston/quantum
./serve.sh
```

The local machine is reachable on the LAN at `http://<mac-ip>:8123/` from a phone or iPad on the same network. A public temporary link would require a tunnel such as Cloudflare Tunnel; do not expose the site without a deliberate decision.

## Project structure

```text
quantum/
├── build.py                  # page generator, templates, search/sitemap output
├── research_pipeline.py      # fetch, verify, dedupe, classify, summarize, queue
├── review.py                 # editorial approve/reject CLI
├── content_core.py           # lessons + encyclopedia terms
├── content_people.py         # scientist profiles + research seed papers
├── content_phase2.py         # simulations, quizzes, paths, knowledge map data
├── content_phase4.py         # tutor suggestions, profile levels, feature copy
├── data/
│   ├── research_review_queue.json   # pending items
│   ├── research_digest.json         # latest run
│   └── research_approved.json       # approved items (created on approval)
├── .github/workflows/
│   ├── pages.yml             # build/deploy on main
│   └── research-pipeline.yml # scheduled PR, never auto-merge
├── assets/
│   ├── styles.css            # design system and responsive layout
│   ├── app.js                # navigation, search, bookmarks, knowledge map
│   ├── simulations.js        # Canvas 2D simulation logic
│   ├── quizzes.js            # quiz scoring/feedback
│   ├── assessments.js        # formal assessment submit/review flow
│   ├── tracker.js            # lightweight quiz/assessment activity log
│   ├── phase4.js             # retrieval tutor and browser-local dashboard
│   └── progress.js           # local lesson completion/path progress
├── dist/                     # generated static site (served)
├── favicon.svg
├── .gitignore
└── README.md
```

## Content notes

- Educational text is original prototype content.
- Research entries are real, peer-reviewed papers with DOIs. They are curated seed entries, not a live feed. Preprints and unverified claims are intentionally excluded from the seed set; pipeline items are labeled by source and review status.
- The Phase 3 pipeline can produce extractive summaries when no `LLM_API_KEY` is configured. It never invents claims. To enable AI-generated summaries, set `LLM_API_KEY`, optional `LLM_BASE_URL` (OpenAI-compatible) and `LLM_MODEL`; the pipeline then uses a JSON response and falls back to extractive text on failure.
- Simulations are idealized Canvas 2D models with simplified formulas and normalized/arbitrary units. They are for intuition, not precision metrology or experimental design.
- Scientist portraits are typographic placeholders; add licensed photographs when available.
- The Phase 4 tutor is retrieval-only: it searches indexed lessons, terms, scientists, simulations, quizzes, assessments, and approved research, then links to the source. It does not use an LLM and does not invent answers. When no indexed content matches, it shows an explicit fallback with suggested narrower terms.
- The dashboard is browser-local (`localStorage`) with JSON export/import/reset. It is not an account system, does not sync between devices, and is not a place to store secrets. Lesson completion, quiz saves, assessment submissions, and bookmarks are recorded locally only after the user acts.

## Verification performed

- 112 HTML pages generated (110 base pages plus the Phase 4 tutor and dashboard).
- No missing local links/scripts/styles, duplicate IDs, or missing `<h1>`/footer/main blocks in the audit. Sitemap includes tutor/dashboard; `robots.txt` disallows the internal review page; search index includes tutor/dashboard and no longer links the internal review queue.
- All JavaScript files pass `node --check`.
- Phase 3 pipeline: 20 unique pending items from a 14-day arXiv/OpenAlex window; approval moved one item into a public pipeline page and rejection moved one item out of the queue. Test approvals/rejections were reverted before committing. Reruns add only unseen items; the default 20-item cap leaves additional fetched items for later runs.
- Bulk approval: `approve-all` moved 40 pending items to 40 approved, emptied the queue, updated the digest to 20 approved items, and produced 110 HTML pages. The batch includes 33 preprints and 7 journal articles; two OpenAlex items are adjacent/non-quantum, and all summaries are extractive fallbacks.
- Browser checks confirmed: lesson completion updates path progress (2/2 for the beginner path), all 6 assessments submit, score, review, lock, and reset correctly, missing-answer submission is blocked, all 8 simulations render canvases and readouts, the digest renders 20 approved cards, the review queue shows the empty state, and mobile 390px pages have no horizontal overflow.
- Phase 4 browser checks: tutor returns 3 cited answers for “What is quantum superposition?” and for an E8/entanglement research query, shows one fallback for nonsense, and has no console errors; dashboard profile save, lesson completion, bookmark persistence across reload, quiz save, assessment submit, stats/list rendering, JSON export download, JSON import, and reset-all were exercised; missing quiz answers block saving and missing assessment answers block submission with a missing-question message; dashboard reload preserved all local data and reset showed zero counts.

Detailed Phase 4 QA notes, the test matrix, and remaining limitations are in [QA_REVIEW.md](QA_REVIEW.md).

## Phase 3: research pipeline and editorial gate

Run the pipeline locally:

```bash
cd /Volumes/Kingston/quantum
python3 research_pipeline.py --limit 20 --days 14
python3 review.py list
python3 review.py approve <id> --note "Reviewed; safe to publish"
python3 review.py approve-all --note "Approved in bulk by owner"
python3 review.py reject <id> --note "Not suitable"
python3 build.py
```

Outputs:

- `data/research_review_queue.json` — pending items, with source, DOI/URL, verification, topics, abstract, summary method, and run ID.
- `data/research_digest.json` — the latest run, suitable for the public daily digest page (labeled “Not for publication”).
- `data/research_approved.json` — approved items; build generates a public article page for each.

The daily workflow `.github/workflows/research-pipeline.yml` runs the pipeline and build, then pushes a branch and tries to open a PR. This repository's GitHub Actions permission does not allow Actions to create PRs, so the workflow warns and you create the PR manually from the pushed branch. It never merges or deploys automatically. Merge the PR only after editorial review; merging to `main` triggers the normal Pages deployment.

Limitations: the current run uses extractive summaries unless an OpenAI-compatible LLM is configured; OpenAlex can return adjacent/non-quantum candidates that require rejection; the review queue is local/CLI-based, not a hosted web console; and the site remains static, so approvals must be committed through the normal workflow.

## Phase 4: retrieval tutor and browser-local dashboard

The Phase 4 build adds `tutor.html` and `dashboard.html`, plus links on lessons, terms, and the home/learning pages.

- **Tutor:** searches 91 indexed entries (lessons, terms, scientists, simulations, quizzes, assessments, and 40 approved research items) using local token/topic matching. Answers include cited excerpts and links to the source page. It does not call an LLM and never invents content; unmatched queries show a fallback with suggested narrower terms.
- **Dashboard:** optional display name/level profile, completed lessons, saved quiz/assessment attempts, bookmarks, recommended next step, recent activity, and JSON backup export/import/reset. Data lives in `localStorage`; there are no accounts, passwords, server calls, or cross-device sync.
- **Tracking:** quizzes require all answers before “Save result”; assessments require all answers before submit and show which questions are missing. Lesson/term pages include Phase 4 ask-tutor and dashboard links, and lessons show approved research links when topics match.
- **Commands:** `python3 build.py`, then serve `dist/` as described above. Rebuild after changing `content_phase4.py`, `assets/phase4.js`, or the page templates.

Limitations: the tutor is limited by the indexed content and simple matching, not semantic search; there is no account authentication, server-side storage, encryption beyond the browser's storage, or cross-device sync; clearing browser data or using private mode removes local dashboard data; research links appear only when approved topics/keywords match; and lesson prose is not auto-edited. The pipeline still requires human approval before publication.

## Git / deployment

The project is published at <https://github.com/enqodex-svg/quantum>. Pushes to `main` run a GitHub Actions workflow that builds the site and deploys it to GitHub Pages.