# CodeLeague — 100 Days of Python & DSA

Static GitHub Pages portal for the KCG 100-day challenge. Plain HTML, CSS, JavaScript, JSON and LocalStorage. No npm, backend, database, Docker, credentials or third-party JavaScript dependencies.

## Deploy on GitHub Pages

1. Extract this ZIP.
2. Copy the **contents of CodeLeague_Static** (including .nojekyll and notebooks/) into a folder called `docs` at the root of your **existing public** GitHub repository. Do not overwrite existing project files or an existing docs site; if docs is already in use, create a separate public repository and copy the folder contents to its root.
3. Commit and push to main.
4. In GitHub repository **Settings → Pages**, select **Deploy from a branch**, branch **main**, folder **/docs** (or **/ (root)** for a separate repository). Save.
5. When deployment completes, GitHub provides the Pages URL. For the existing repository it should be `https://hemsush.github.io/KCG_CSE_100DaysPythonDSA/`.

Before publishing, edit batch.json to set the correct date, coordinator, team names and captain names. New cohorts should use a new batch ID so existing local records do not mix. Only publish personal names with permission.

## Run locally

From the extracted directory:

```bash
python -m http.server 8000
```

Open http://localhost:8000 in a browser. Do not double-click index.html because JSON fetches may be blocked on file://.

## Student workflow

- Open Profile & backup and enter your name, GitHub profile and assigned team.
- Open the day's notebook, solve one problem and commit the solution to GitHub.
- Record status, solution URL and notes. The dashboard and review queue update automatically.
- Export JSON regularly; CSV is convenient for Excel. Send JSON to the captain when requested. Restore JSON to transfer progress to another device.
- Record the capstone repository, demo and technical blog in Final capstone.

## Coordinator / captain 

- Coordinator tools imports multiple student JSON backups, calculates completion totals and first-50 progress by team and exports a consolidated CSV.
- Imported reports are kept only in the current tab's memory and do not sync; save the CSV before closing.
- Edit daily plan in Coordinator tools and download the changed curriculum.json, or edit that JSON directly. To publish any edits, replace the file in your GitHub repository and push. Notebook links can be HTTPS URLs or paths under notebooks/.
- Download a modified batch.json from the configuration editor, or change it directly.
- The default six teams are placeholders. Set 5–8 teams and captain names in batch.json.
- At the 50-day checkpoint manually review each team's records, code quality, participation and capstone plans. Choose four finalist teams. No automatic selection or judging is implemented.
- The coordinator console is not a protected admin login. Visitors cannot modify the published site without repository write access, but they can download their own modified JSON files.
- Back up your exported records securely. Avoid committing private student progress or notes to the public repository.

## Files

- index.html — portal shell
- style.css — responsive interface
- app.js — client-side navigation, storage, CSV/JSON import/export, curriculum and batch editing
- curriculum.json — existing 100-day plan with actual LeetCode links and notebook references
- batch.json — batch ID, start date, team and staff details
- notebooks/ — 100 practice notebooks, 10 module notebooks, 20-problem GFG workbook, and templates

## Limitations

Browser storage is specific to the browser, device, site origin and batch. Clearing browser data deletes it; use JSON backups. There is no automatic centralized tracking, identity verification, role enforcement, live leaderboards, or GitHub/LeetCode submission validation. Progress and notes are self-reported. Captain reports must be collected manually. GitHub hosts static files; updating shared content requires a commit. No private data is uploaded by the application. External links open external sites. Do not share sensitive information through exports or public configuration.
