# AGENTS.md

Notes for an AI agent (or person) continuing work on CT Permit Practice. Read `README.md` for the product overview and `verification.md` for how the question bank was checked.

## What this is

A static, offline-capable PWA for practicing the Connecticut learner's permit knowledge test. No backend, no build step, no dependencies, no accounts, no analytics.

- Live site: https://khadija87.github.io/ct-permit-practice/
- Hosting: GitHub Pages, deployed from branch `main`, folder `/` (root)
- **Every push to `main` goes live within a minute or two.** Work on a branch and open a pull request unless the owner says otherwise.

## Files

| File | Role |
|---|---|
| `index.html` | The whole app: CSS tokens and styles in `<style>`, all logic in one `<script>` |
| `questions.json` | The 148 questions. Generated, do not hand-edit (see below) |
| `build_questions.py` | Source of truth for the questions. Run it to regenerate `questions.json` |
| `assets/signs.js` | Defines a global `SIGNS` object: sign key to inline SVG string |
| `assets/fonts/*.woff2` | Self-hosted Lato (700, 900) and Karla (regular, italic) |
| `sw.js` | Service worker: network-first, falls back to cache when offline |
| `manifest.webmanifest`, `icons/` | PWA install metadata and icons |
| `privacy.html` | Privacy page linked from the footer |

Not in the repo on purpose (listed in `.gitignore`, never commit them): `ct-drivers-manual.pdf`, `manual_pages.json`, `manual_annotated.txt`, `verify_report.*`. The manual is public at https://portal.ct.gov/dmv if you need to check a fact.

## Run locally

```bash
python3 -m http.server 8000
```

Open http://localhost:8000. Opening `index.html` from `file://` will not work, because the app fetches `questions.json`.

## Question bank

- Edit `build_questions.py`, then run `python3 build_questions.py` to rewrite `questions.json`. Commit both.
- Each question is one `add(question, options, correct, explanation, section, page, sign=None)` call. It must have exactly 4 options, `A` to `D`, and `correct` must be one of them (the script asserts this).
- `sign` is optional and must be a key that exists in `SIGNS` in `assets/signs.js`.
- Question numbers (`n`) are assigned in order, so inserting or removing a question renumbers everything after it. Saved progress refers to questions by `n`, so if you renumber, bump `STORE_KEY` in `index.html` (currently `ctpermit-progress-v3`).
- Content rules: wording must be original (never copy the manual's text), every answer must cite the manual page it comes from, and any new or changed fact should be checked against that page and noted in `verification.md`.
- Test settings live at the top of the script in `index.html`: `TEST_SIZE = 25`, `PASS_NEEDED = 20`, matching the real CT knowledge test.

## Rules to keep

1. **No external requests.** No CDNs, Google Fonts, analytics or third-party scripts. Everything the app loads comes from this site. The privacy page promises this.
2. **Bump the service worker cache.** After changing any file the app loads, bump `CACHE_VERSION` in `sw.js` (currently `ctpermit-v4`) so old caches are cleared. If you add a new file the app needs offline, add it to `PRECACHE` too.
3. **Use relative paths** (`assets/...`, `icons/...`). The site is served from the `/ct-permit-practice/` subpath, so root-relative paths like `/assets/...` break.
4. **Keep the colors as tokens.** Colors are CSS custom properties in `:root` at the top of `index.html` (and repeated in `privacy.html`). Change the tokens, not individual rules.
5. **Keep the disclaimer.** The app is unofficial and not affiliated with the Connecticut DMV; that text stays on the home screen, footer and privacy page.

## Before you push

- The home screen loads, a quiz question can be answered, and the explanation and page citation show.
- The browser's Network tab shows no requests to any other site.
- The service worker registers (DevTools, Application, Service Workers), and the app still loads with the network set to offline after one visit.
