# Enqodex Quantum

Phase 1–2 interactive static build for a quantum physics learning and research platform.

**Live site:** <https://enqodex-svg.github.io/quantum/>

This build includes:

- **Phase 1:** homepage, learning hub, 6 core lessons, 10 encyclopedia terms, 9 scientist profiles, 6 peer-reviewed research seed entries, universal search, applications, and static legal/about pages.
- **Phase 2:** 8 interactive simulations, 3 learning paths, 6 self-check quizzes, 6 formal assessments with submit/review/70% pass mark, local lesson completion and path progress, and an interactive 14-node knowledge map with kind filters and an accessible list view.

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
├── content_core.py           # lessons + encyclopedia terms
├── content_people.py         # scientist profiles + research seed papers
├── content_phase2.py         # simulations, quizzes, paths, knowledge map data
├── assets/
│   ├── styles.css            # design system and responsive layout
│   ├── app.js                # navigation, search, bookmarks, knowledge map
│   ├── simulations.js        # Canvas 2D simulation logic
│   ├── quizzes.js            # quiz scoring/feedback
│   ├── assessments.js        # formal assessment submit/review flow
│   └── progress.js           # local lesson completion/path progress
├── dist/                     # generated static site (served)
├── favicon.svg
├── .gitignore
└── README.md
```

## Content notes

- Educational text is original prototype content.
- Research entries are real, peer-reviewed papers with DOIs. They are curated seed entries, not a live feed. Preprints and unverified claims are intentionally excluded from this build.
- Simulations are idealized Canvas 2D models with simplified formulas and normalized/arbitrary units. They are for intuition, not precision metrology or experimental design.
- Scientist portraits are typographic placeholders; add licensed photographs when available.
- The AI tutor, automated arXiv/Crossref ingestion, editorial workflow, daily digests, accounts, and personalization are Phase 3–4 and are not wired into this static prototype.

## Verification performed

- 68 HTML pages generated.
- No missing local links/scripts/styles in the audit.
- All JavaScript files pass `node --check`.
- Browser checks confirmed: lesson completion updates path progress (2/2 for the beginner path), all 6 assessments submit, score, review, lock, and reset correctly, missing-answer submission is blocked, all 8 simulations render canvases and readouts, and mobile 390px pages have no horizontal overflow.

## Git / deployment

The project is published at <https://github.com/enqodex-svg/quantum>. Pushes to `main` run a GitHub Actions workflow that builds the site and deploys it to GitHub Pages.