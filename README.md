# Claude Code Job Application Workflow

A working setup for applying to internships and jobs with Claude Code: one master
LaTeX resume, a tailored one-page resume and optional cover letter per listing, a
tracker with a dashboard, and an optional read-only Handshake search server.

It is a template. Every personal detail is a placeholder; Claude Code fills them in
by interviewing you.

## What you get

| Piece | What it does |
| --- | --- |
| `CLAUDE.md` | The rules Claude follows: read reference files before writing bullets, never edit the master resume to tailor, one page, ATS-friendly, no em dashes, duplicate check, fit check, commit after every edit |
| `main.tex` | Master resume (Times-like font, one page, plain text for ATS parsers) |
| `profile.md`, `experience.md`, `projects.md`, `skills-and-background.md` | Source material Claude draws bullets from, so it never invents anything |
| `applications/` | One folder per job (tailored resume, optional cover letter, saved listing text), `TRACKER.md`, and scripts that build a dashboard (`tracker.html`) and a local apply queue |
| `handshake/` | Optional: build and register a read-only Handshake MCP server in a container, plus the one patch it needs |
| `SETUP.md` | Step-by-step instructions that Claude Code follows to personalise everything |

## Quick start (hand this repo to Claude Code)

1. Install [Claude Code](https://claude.com/claude-code), a TeX distribution
   (`pdflatex`), and Python 3. For Handshake also install Podman (or Docker).
2. Copy the template into your own folder (do not push to this repo):

   ```bash
   git clone https://github.com/AlexWeber64/claude-code-job-application-workflow my-applications
   cd my-applications
   rm -rf .git && git init
   claude
   ```

3. Tell Claude: **"Follow SETUP.md to set this up for me."** It will interview you,
   fill in the reference files, build your resume, and (only if you say yes) set up
   Handshake.

## Daily use

- Paste a listing: Claude checks for duplicates and fit, saves the text, copies the
  master resume into `applications/<company>-<role>-<yyyy-mm>/`, tailors it from
  your reference files, compiles it, and adds a tracker row.
- Tell Claude when you submitted something; it marks the row "Applied" with a timestamp.
- With Handshake set up: "search Handshake for summer 2027 security internships."
  Claude reports new, fitting listings; you pick which to pursue.
- Open `applications/tracker.html` (and `applications/apply-queue.html`) from disk.

## Things worth knowing

- Claude never claims skills, tools or certifications that are not in your reference
  files, and lists unmet requirements in its reply instead of padding.
- Saved listing text (`job-description*.md`) is gitignored on purpose: it is
  third-party text.
- Handshake access works by browser automation and may violate Handshake's terms of
  service. Read `handshake/README.md` and decide for yourself.
- The hosted dashboard (Cloudflare Pages) is optional. If you use it, put it behind
  Cloudflare Access; it lists employers and your application status.
