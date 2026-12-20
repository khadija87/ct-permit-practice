# CT Permit Practice

An unofficial, offline-capable practice app for the Connecticut learner's permit knowledge test. 148 original multiple-choice questions written from the *Connecticut Driver's Manual* (Revised March 2023), each with an explanation and the manual page it came from. No backend, no accounts, no analytics — it's a static site plus a Progressive Web App (PWA) shell so it installs to a home screen and works with no connection.

**Not affiliated with or endorsed by the Connecticut DMV.** Always confirm against the current manual at [portal.ct.gov/dmv](https://portal.ct.gov/dmv) before your exam.

## What's in this repo

```
index.html              the whole app (styles + logic), fetches questions.json at runtime
questions.json           148 original questions — the content, see below
assets/signs.js           27 original MUTCD-style road-sign/signal SVG illustrations
privacy.html              the privacy page linked from the app's footer
manifest.webmanifest      PWA manifest (name, icons, colors)
sw.js                     service worker — offline caching, no analytics
icons/                    app icons (16/32/180/192/512 px) + icons/icon-source.svg
verification.md           the fact-check report: every question's source page, and the
                           two citation corrections found while verifying
build_questions.py        the script that generated questions.json (kept for provenance —
                           every question's wording, options, and explanation are original,
                           written by hand from the manual; nothing here is copy-pasted
                           from the manual itself)
AGENTS.md                 notes for an AI agent (or person) continuing the build
```

Two files are deliberately **not** committed (see `.gitignore`): `ct-drivers-manual.pdf` and the raw text extraction (`manual_pages.json`, `manual_annotated.txt`) used while writing questions. Those were source material for research, not something meant to be redistributed from this repo — the site only ever ships the original question wording plus a page citation.

## Content: how it was written and checked

1. Read the full manual once, page by page.
2. Wrote 148 original multiple-choice questions from scratch, in proportion to how much of the manual each topic occupies (rules of the road, right-of-way, signs/signals/pavement markings, parking, sharing the road, adverse conditions, emergencies, alcohol & drugs, and CT-specific GDL/cell-phone/school-bus law).
3. Did a second, independent pass: re-checked every correct answer and every number (fees, distances, ages, percentages) against the exact cited page. Two page-citation errors were found and fixed; **no answer was found to be wrong**. Full detail, and the two things worth your own judgment call, are in [`verification.md`](verification.md).

## Run it locally

No build step. Any static file server works, e.g.:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`. (Opening `index.html` directly via `file://` won't work — the app `fetch()`s `questions.json`, which browsers block from `file://` origins.)

## Deploy — GitHub Pages

1. Create a new GitHub repository and push this folder to it:
   ```bash
   cd "CT Permit Practice"
   git init   # skip if already a repo
   git add .
   git commit -m "CT Permit Practice"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   git push -u origin main
   ```
2. On GitHub: **Settings → Pages**.
3. Under **Build and deployment → Source**, choose **Deploy from a branch**.
4. Branch: `main`, folder: `/ (root)`. Save.
5. Wait a minute or two, then your site is live at `https://<your-username>.github.io/<repo-name>/`.
6. **Re-check the manifest scope if your repo name isn't the site root.** GitHub Pages project sites are served from a subpath (`/repo-name/`), which this app's relative paths (`./index.html`, `icons/...`, etc.) already handle correctly — no changes needed.
7. Every future `git push` to `main` redeploys automatically.

## Deploy — Netlify

**Option A — drag and drop (fastest, no git needed):**
1. Go to [app.netlify.com/drop](https://app.netlify.com/drop).
2. Drag the whole `CT Permit Practice` folder onto the page.
3. Netlify gives you a live URL immediately (something like `random-name-123.netlify.app`); rename it under **Site settings → Change site name**.

**Option B — connected to git (auto-deploys on push):**
1. Push this folder to a GitHub/GitLab/Bitbucket repo (see the git steps above).
2. In Netlify: **Add new site → Import an existing project**, pick the repo.
3. Build command: leave blank (it's static). Publish directory: `.` (repo root).
4. Deploy. Every push to your main branch redeploys automatically.

Both hosts serve over HTTPS automatically, which the service worker requires (`localhost` is the one exception browsers allow over plain HTTP, for local testing).

## After deploying: verify the PWA install + offline behavior

The Browser pane used to build this could not fully exercise Service Worker registration (it's sandboxed and blocks that API), so this step needs a real browser once the site is live:

1. Open the deployed URL in Chrome or Edge on desktop, or Safari/Chrome on a phone.
2. Open DevTools → **Application** tab → **Service Workers** — confirm one is registered and activated for your domain.
3. Still in DevTools → **Application** → **Manifest** — confirm it loads with no errors and the icons preview correctly.
4. On a phone: use the browser's "Add to Home Screen" / install prompt, confirm the app icon and name look right, and that it opens full-screen (no browser chrome).
5. Turn on airplane mode (after opening the app once while online) and confirm the app still loads and a quiz still runs.

## Accessibility notes

- Full keyboard support: `Tab` to move between answers, `A`–`D` to answer, `Enter`/`Space` to advance. A skip-link jumps past the header to the question.
- Answer options are exposed as an ARIA `radiogroup`/`radio` set labelled by the question heading; score updates announce via an ARIA live region.
- Every sign/signal illustration has a `role="img"`, an `aria-label`, and an SVG `<title>` describing what it shows — nothing is conveyed by color or shape alone in the accompanying question text.
- Both a dark and a light color scheme are defined and respond to the OS/browser preference; contrast was chosen to stay comfortably readable in both.
- Tested down to a 375px-wide viewport (iPhone SE-class) with no horizontal scrolling or clipped content.

## Wrapping this as an iOS / Android app later (prep only — not done here)

This is a fully static PWA, which [Capacitor](https://capacitorjs.com/) can wrap into a native iOS/Android shell with minimal changes, once you're ready:

```bash
npm init -y
npm install @capacitor/core @capacitor/cli @capacitor/ios @capacitor/android
npx cap init "CT Permit Practice" "com.yourname.ctpermitpractice" --web-dir "."
npx cap add ios
npx cap add android
npx cap sync
```

Then open `ios/App/App.xcworkspace` in Xcode, or `android/` in Android Studio, to build, run on a device/simulator, and eventually archive for release. A few things worth knowing going in:

- **Apple**: you need a paid Apple Developer Program account ($99/year) to submit to the App Store (Xcode Simulator testing is free). Budget time for App Review, and make sure the app's "unofficial / not affiliated with the DMV" framing is clear in the listing and in-app, since Apple scrutinizes government-adjacent apps for exactly that.
- **Google**: a one-time $25 Google Play Developer account fee. **If this is a new personal Google Play developer account, Google now requires a closed testing track with at least 12 testers who opt in and use the app continuously for 14 days before you can request production/public release** — plan for that lead time before submitting.
- **App icons**: Capacitor/each platform wants its own icon sizes generated from a single source image — `icons/icon-source.svg` in this repo is that source. Tools like `npx @capacitor/assets generate` (the `@capacitor/assets` package) can generate the full icon and splash-screen set from it automatically.
- **Screenshots**: both stores require screenshots per device size class (e.g., a 6.7" iPhone and a 6.5"/tablet size for Apple; phone + optional tablet for Google Play). Capture these from the Simulator/emulator once the wrapped app runs, at each required resolution — this repo doesn't include any yet.
- **Native permissions**: this app requests none (no camera, location, notifications), which simplifies both review processes — keep it that way unless you add a feature that needs one.

## Draft store listing copy

Use as a starting point; store character limits and guidelines change, so double-check current limits before submitting.

**App name:** CT Permit Practice

**Subtitle / short description** (Apple subtitle ≤30 chars; Google short description ≤80 chars):
> Practice for the CT permit test

**Longer one-liner** (if a platform wants something in between):
> Unofficial CT learner's permit practice questions, offline and free.

**Full description:**

> Get ready for the Connecticut learner's permit knowledge test with 148 original practice questions written directly from the official Connecticut Driver's Manual.
>
> • Based on CT Driver's Manual mode: 25 random questions with shuffled answer choices, scored in the same 20-of-25 (80%) format as Connecticut's actual knowledge test.
> • Study mode: work through the entire question bank at your own pace, with an explanation and the manual page cited for every answer.
> • Illustrated road-sign and signal questions, drawn to match standard sign shapes and colors.
> • Works fully offline once loaded — study on the bus, in a waiting room, anywhere.
> • No account, no ads, no tracking. Your progress is saved only on your own device.
>
> This app is an independent study tool and is not affiliated with, endorsed by, or produced by the Connecticut DMV. Always review the current official Connecticut Driver's Manual before your exam — available at portal.ct.gov/dmv.

**Keywords** (Apple keyword field is comma-separated, ≤100 chars total; use the rest as general ASO terms for Google Play's description):
> CT permit, Connecticut DMV, driver's permit test, learner's permit, driving test, DMV practice test, road signs, driving exam, teen driver

## License / content note

The question wording, explanations, code, and illustrations in this repo are original. They are *informed by* the Connecticut Driver's Manual but do not reproduce its text. The manual itself is Connecticut DMV material — refer to `ct.gov/dmv` for its official terms and the current edition.
