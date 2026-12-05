# Applications

One folder per job: `applications/<company>-<role>-<yyyy-mm>/`

Each folder holds, named with a short company tag:
- `<YourName>_Resume_<Co>.tex`: tailored copy of the root `main.tex` (copied fresh when the folder is created)
- `<YourName>_CoverLetter_<Co>.tex`: from `_template/cover-letter.tex`, only when a cover letter is needed
- `job-description.md`: the full listing text (gitignored)

To start a new one, create the folder and copy the current root `main.tex` into it
under the new name. The root `main.tex` is the master resume and is never edited
for a specific job.

Compiled PDFs are ignored by git (see `.gitignore`).

## Tracker and queue

- `TRACKER.md` is the source of truth (one row per listing, any status).
- `python applications/build_tracker.py` regenerates `tracker.html` (a dashboard to
  open in a browser) and `apply-queue.html` (local only, lists Drafted rows found
  through Handshake plus any row with `[queue]` in its notes).
- `deploy_tracker.py` is optional and publishes the dashboard to Cloudflare Pages.
