# Setup (about 15 minutes, all in the browser)

This repository **is** your profile README repo (`Faizan-2419/Faizan-2419`). Back up your current README first.

## 1. Upload
Unzip this package, then in the repo choose **Add file > Upload files** and drag in **everything inside** the `Faizan-2419` folder
(`README.md`, `assets`, `data`, `scripts`, `site`, `tests`, `.gitignore`).
The `.github` folder is hidden on some systems. If it did not upload, use **Add file > Create new file**, type
`.github/workflows/update.yml` as the name, paste the contents from this package, commit, and repeat for `pages.yml`.

## 2. Allow the workflows to write
Settings > Actions > General > Workflow permissions > **Read and write permissions** > Save.

## 3. Turn on the 3D lab
Settings > Pages > Source: **GitHub Actions**.

## 4. Run both workflows once
Actions tab > **Update intelligence assets** > Run workflow. When it finishes, **Deploy 3D lab** starts by itself.
After it passes, your lab is at `https://faizan-2419.github.io/Faizan-2419/` (check the exact URL under Settings > Pages).

## 5. Optional: private contributions
Contributions from private repositories only appear if you enable **Profile settings > Contributions & activity >
Private contributions**. No token is needed for anything else.

## Change things later
* Projects shown in the lab: `data/projects.json` (set `"visible": true` on `nexaops` when you want it public).
* Colours, fonts and layout of the static graphics: `scripts/static_assets.py` and `scripts/lib.py`; then run
  `pip install fonttools brotli && python scripts/static_assets.py && python scripts/render.py`.
* Local preview of the lab: `cd site && npm install && npm run dev`.

## What is verified and what is not
Verified here: the data collector parsed your real public calendar (129 contributions, 25 active days, best day 41 on 5 Apr 2026)
and 12 public repositories; 3 Python tests and 6 JavaScript tests pass (the JS tests build the real Three.js scenes in Node);
`vite build` succeeds; all SVGs render.
Not verified: WebGL rendering and interaction in a real browser, SMIL animation playback, GitHub's rendering of the README,
and the two GitHub Actions workflows (no network access to run them). First-run problems, if any, will show in the Actions tab.
