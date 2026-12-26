# V4 installation

Target repository: **`rajvarshith14/rajvarshith14`** (public profile repository).

## Install
1. Download and extract this package.
2. Open `https://github.com/rajvarshith14/rajvarshith14`.
3. Upload the *contents* of this folder to the repository root. Do not upload the outer folder.
4. Commit to `main` (or change the workflow branch filter if your default branch differs).
5. Open **Settings → Actions → General → Workflow permissions** and enable read/write access if the workflow cannot push.
6. Open **Actions → Refresh profile activity → Run workflow** once.

## Included
- `README.md` — profile layout, navigation, project details and toolkit.
- `assets/hero.svg` — custom editorial header with restrained SVG motion.
- `assets/*.svg` — four matching project cards and activity graphic.
- `scripts/update_activity.py` — regenerates the recent public activity graphic.
- `.github/workflows/profile-activity.yml` — daily and manual refresh.

## Before publishing
- Confirm project descriptions and links are still accurate.
- Check the LinkedIn and email links.
- Remove any project that is not ready to be shown publicly, or mark its status honestly.

## Limitations
GitHub profile READMEs do not run arbitrary JavaScript or custom CSS. Interactions use anchor links and native `<details>` elements. SVG animation support can vary by client, so the design remains complete even if motion is not rendered.

The activity graphic reports events returned by GitHub's public Events API over the recent 14-day window. It is not the contribution graph, does not include private activity, and the API only exposes limited recent history. Scheduled Actions may be delayed by GitHub.
