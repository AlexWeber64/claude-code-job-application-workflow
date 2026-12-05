# SETUP.md: instructions for Claude Code

You are setting up a personal job-application workspace from this template. Work
through these steps with the user, one at a time. Ask before anything that touches
their accounts or publishes anything.

## 1. Make it theirs

1. Confirm this folder is the user's own copy, not a clone still pointing at the
   template. If `git remote -v` shows the template repo, ask whether to remove `.git`
   and run `git init`, or point `origin` at their own repo (Overleaf, GitHub, GitLab).
   Never push to the template.
2. Set the local git identity for this repo (`git config user.name` and
   `user.email`) after asking which name and email the user wants on commits. Do not
   add any AI attribution lines to commits.
3. Check the toolchain: `pdflatex --version`. If missing, tell the user how to
   install TeX Live (Linux), MacTeX (macOS), or MiKTeX (Windows). Check `python3 --version`.

## 2. Interview the user and fill in the reference files

Ask short questions, a few at a time, and write the answers into:

- `profile.md`: school, degree, grad date, location, work authorization, target
  roles and companies, constraints.
- `experience.md`: every job or internship, with real workstreams, tools, numbers.
- `projects.md`: projects on and off the resume.
- `skills-and-background.md`: skills with honest levels, languages, leadership,
  certifications (completed only).

Rules: never invent or inflate anything; mark unknowns as TODO and ask. Keep the
files rougher and more detailed than the resume.

## 3. Build the master resume

Replace the placeholders in `main.tex` (header, education, experience, projects,
skills, activities) using the reference files. Keep the template's formatting:
`mathptmx`, 0.55in margins, section header style, ATS-friendly plain text, no em
dashes. Compile it and confirm **exactly one page**:

```bash
pdflatex -interaction=nonstopmode -halt-on-error -output-directory /tmp/resume-build main.tex
```

Also replace `YOUR NAME` and the contact line in `applications/_template/cover-letter.tex`.

## 4. Review CLAUDE.md with the user

Walk through the "Preferences worth confirming" section at the bottom of
`CLAUDE.md`, update it with their answers, and delete the "First-time setup"
section once `profile.md` has no TODOs left. Remove the optional parts they don't
want (Handshake, Cloudflare dashboard).

## 5. Tracker (optional hosted dashboard)

`python applications/build_tracker.py` builds `applications/tracker.html`. Open it
from disk. The Cloudflare deploy in `applications/deploy_tracker.py` is optional;
only set it up if the user asks, and only behind Cloudflare Access (the page lists
employers and application status).

## 6. Handshake search (optional)

Only if the user has a Handshake account and wants it. Walk them through the
caveats in `handshake/README.md` (ToS risk, credentials in a container) and get
an explicit yes before running `handshake/install.sh`. The login step needs the
user to sign in through their own browser; do not try to automate their SSO.

## 7. First commit

Check for em dashes in the changed files (`grep -rnP "\x{2014}" .`), commit, and push to
the user's own remote if they have one.
