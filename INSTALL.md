# Install this GitHub profile

This folder is intended for the special profile repository **`rajvarshith14/rajvarshith14`**.

## Files
- `README.md` — profile content
- `assets/wordmark.svg` — custom editorial header
- `assets/activity.svg` — activity panel placeholder
- `scripts/update_activity.py` — builds the panel from public GitHub events
- `.github/workflows/profile-activity.yml` — refreshes the panel daily and manually

## Install
1. Open https://github.com/rajvarshith14/rajvarshith14. If it does not exist, create a **public** repository with the exact name `rajvarshith14`.
2. Extract this ZIP.
3. Upload the *contents* of this folder to the repository root. Do not upload the outer folder itself.
4. In **Settings → Actions → General → Workflow permissions**, allow read and write permissions if the workflow cannot push.
5. Open **Actions → Refresh profile activity → Run workflow** once. Scheduled runs may be delayed by GitHub.

## Check before publishing
- Verify the LinkedIn URL in `README.md`.
- Replace `varshith@example.com` with a public contact email, or remove the email link.
- Add real repository URLs under **Selected work** when those projects are public. No repository links or performance statistics have been invented.

## Technical notes
- GitHub profile READMEs support Markdown and a limited subset of HTML. They do not run custom JavaScript, CSS or embedded web apps. Interactions here use anchor navigation and native `<details>` disclosure elements.
- The activity graphic summarizes recent **public events returned by GitHub's Events API**. It is not a contribution counter and excludes private activity.
- The workflow uses the repository-provided `GITHUB_TOKEN`; no personal access token is needed.
- If the default branch is not `main`, update the workflow branch name.
