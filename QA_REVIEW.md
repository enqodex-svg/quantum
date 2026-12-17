# Enqodex Quantum — Phase 4 QA / review notes

Date: 2026-12-18 (local prototype build)

## Scope

Tested the complete static build after Phase 4: 112 HTML pages, 6 lessons, 10 terms, 9 scientist profiles, 6 research seed papers, 8 simulations, 6 quizzes, 6 assessments, 3 paths, the Phase 3 research portal/digest/review page, the Phase 4 tutor, dashboard, search, knowledge map, and all shared navigation/styles/scripts.

## Test matrix and results

| Area | Check | Result |
|---|---|---|
| Build | `python3 build.py` | 112 HTML pages; 6 lessons, 10 terms, 9 scientists, 6 research seeds, 8 simulations, 6 quizzes, 3 paths |
| Static audit | Every page: title, one `<h1>`, main/footer, CSS/JS, local links, duplicate IDs | 0 problems across 112 pages |
| JS syntax | `node --check` on app, phase4, tracker, quizzes, assessments | Pass |
| Browser smoke | All 112 pages loaded in headless Chromium with console/pageerror hook | 0 pages with console errors; 0 pages missing title or with non-single `<h1>` |
| Research | `research.html` cards/links | 46 cards, 46 unique hrefs (6 seeds + 40 approved pipeline items) |
| Digest | `research-digest.html` | 20 cards, 20 approved, no pending/unpublished links |
| Review | `research-review.html` | Empty state, 0 public review cards; page is `noindex` and disallowed in robots |
| Home | Approved/pending counts and Phase 4 section | “40 approved pipeline items”, “0 pending review”, Phase 4 live section present |
| Tutor | Superposition query | 3 cited answers, source links to lessons/terms/research; no console errors |
| Tutor | E8/entanglement query | 3 answers including the approved E8/entanglement research page |
| Tutor | Nonsense query (`zzzzqqq`) | One fallback panel, 0 invented answers, suggested narrower terms |
| Dashboard | Profile save/load | Display name/level saved in `localStorage`, shown in identity |
| Dashboard | Lesson complete/bookmark | Lesson marked complete; bookmark toggles to “Bookmarked” and survives reload |
| Dashboard | Quiz save / assessment submit | Saved attempts appear in stats, activity, lessons/bookmarks/assessments; reload preserves them |
| Dashboard | Import/export | JSON download contains profile/progress/activity/bookmarks; importing a backup restores all sections |
| Dashboard | Reset | Reset profile, reset activity, reset all all work; reset-all leaves zero counts and empty states |
| Quiz/assessment guards | Missing answers | Quiz “Save result” blocked; assessment submit blocked with “Missing question(s): …”; no activity record |
| Responsive | 390, 768, 1280, 1440 | No horizontal overflow; mobile menu opens/closes with 11 links; desktop nav visible at 1280+ and menu hidden |
| Search | Search for “dashboard” / “tutor” | Results include the dashboard/tutor pages; no console errors |
| Links | Public pages | No links to the internal review queue, no empty `href="#"`, no pending-review labels on public pages |

## Issues found and fixed

1. **Duplicate approved research cards (earlier Phase 3 bug):** `research.html` rendered the pipeline section twice, producing 92 DOM cards for 46 unique items. Fixed by emitting the section once; verified 46 cards / 46 unique hrefs.
2. **Bookmark toggle could duplicate entries:** `assets/app.js` compared a bookmark title against stored URLs, so a second click added a duplicate instead of removing the bookmark. Replaced with an `isActive()` check by title or current path and verified toggle/remove/reload.
3. **Public exposure of the internal review queue:** public pages/digest linked to `research-review.html`. Removed public links; pending digest items are now rendered as “Not published” without a link. The review page remains internal, `noindex`, and disallowed by `robots.txt`.
4. **Research links on lessons were sparse:** only one lesson had an approved item with an exact topic match. Added a broad topic map (e.g. qubits → quantum information/quantum computing, measurement/decoherence/interpretations → foundations, wave/particle → quantum optics) and relabeled the block “Related approved research.” All six lessons now show related approved research cards, with a clear note that lesson prose is not auto-edited.
5. **Stale cached assets after deploy:** added version query strings (`?v=20261218b`) to CSS/JS so GitHub Pages/browser caches pick up the Phase 4 build.
6. **Quiz/assessment tracking:** added `assets/tracker.js`, a “Save result” flow for quizzes, missing-answer guards, and activity logging for assessments; dashboard counts/lists were verified against real quiz/assessment submissions.
7. **Dashboard robustness:** verified JSON export/import, profile/activity/progress/bookmark resets, and reload persistence. Import restores profile, progress, activity, and bookmarks; export downloads a valid JSON file.
8. **Navigation/search/sitemap coverage:** added Tutor and dashboard access (header icon + nav/menu), added both to search and sitemap, removed the internal review queue from public search, and kept the review page disallowed.

## Remaining limitations / deliberate decisions

- The tutor is retrieval-only with simple token/topic matching, not semantic/LLM search. It is constrained by indexed content and shows a fallback when nothing matches.
- There are no server accounts, authentication, server-side storage, encryption, or cross-device sync. Dashboard data is browser-local and disappears when browser data is cleared or private mode is used.
- Lesson prose is not auto-edited by the research pipeline; approved items are linked as related reading only.
- Research links require approved topics/keywords; the pipeline still requires human approval before publication.
- The review queue is a local CLI/page workflow, not a hosted web console. GitHub Actions cannot create PRs in this repository’s current token permissions, so the scheduled workflow pushes a branch and warns; a manual PR is required. Merging the PR is what deploys content.
- The site remains static; “accounts/personalization” are deliberately implemented as local profiles rather than a backend.

## Reproduction

```bash
cd /Volumes/Kingston/quantum
python3 build.py
python3 -m http.server 8123 --bind 0.0.0.0 --directory dist
```

Then open `http://localhost:8123/` (or the LAN IP) and exercise `/tutor.html`, `/dashboard.html`, `/research.html`, `/research-digest.html`, a lesson, a quiz, and an assessment.