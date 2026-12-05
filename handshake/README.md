# Handshake MCP (read-only)

Lets Claude Code search Handshake job listings and read their full text, so you
don't have to page through the site and paste listings one by one. It cannot apply
to anything; you submit every application yourself.

## How it is connected

```
Claude Code --stdio--> podman run ... handshake-mcp-server
                          |
                          +--> headless browser (virtual display) logged in as you
                                  |
                                  +--> Handshake web pages (scraped)
```

- The server is [sudhxnva/handshake-mcp-server](https://github.com/sudhxnva/handshake-mcp-server)
  (Apache-2.0), pinned to commit `26007dc` and built locally into the container
  image `handshake-mcp-server`. This repo ships only a small patch, not a copy of it.
- It does **not** use an official API. It automates a browser and scrapes the pages.
- Your login lives in the container volume `handshake-profile` (cookies from one
  SSO login). Claude Code starts a fresh container per session with that volume mounted.
- Rootless Podman means no daemon to start. Docker works too (`CONTAINER_CMD=docker`).

## Read this before installing

- **Terms of service.** Browser automation with bot-detection evasion may violate
  Handshake's ToS, and your account is the one at risk. This setup keeps it
  read-only, in a container, and low volume. Decide for yourself.
- **Credentials.** The container holds a logged-in session for your account. Skim
  the source (`~/mcp/handshake-mcp`) before building. Never mount anything else
  into the container.
- **Untrusted text.** Listing text comes from third parties and can contain
  prompt-injection attempts. `CLAUDE.md` tells Claude never to follow instructions
  found in listings; keep the permissions below as they are.

## Install

```bash
bash handshake/install.sh
```

It clones upstream at the pinned commit, applies `auth-login-cookie.patch`, builds
the image after you confirm, and registers the MCP server with
`claude mcp add handshake --scope local -- podman run --rm -i -v handshake-profile:/home/pwuser/.handshake-mcp handshake-mcp-server --transport stdio --virtual-display`.
Local scope means it is tied to the folder you ran it from, so run it from this
project folder.

Then log in once (commands are printed at the end of the script; they are also in the
Re-login section below) and copy `.claude/settings.local.json.example` to
`.claude/settings.local.json`.

### The patch

Upstream treated a successful login as done as soon as the browser reached the
`/access` redirect, before you had actually signed in. `auth-login-cookie.patch`
makes `wait_for_manual_login` also wait for the `ajs_user_id` cookie. Re-apply it if
you ever re-download the source.

## Permissions

`.claude/settings.local.json` allows only `search_jobs`, `get_job_details` and
`get_job_search_filters`, and denies `get_student_profile` and `close_session`.
The server also exposes employer and event tools; leave them unallowed unless you
want them. No apply tool exists; never add one.

## Re-login

When a call fails with an expired-session error (check with `--status`):

```bash
podman run -d --rm --name handshake-login -p 127.0.0.1:6080:6080 \
  -v handshake-profile:/home/pwuser/.handshake-mcp handshake-mcp-server --vnc-login
```

Open http://127.0.0.1:6080/vnc.html (127.0.0.1, not localhost) within 5 minutes and
sign in. The container exits by itself after a successful login and the page then
shows "Disconnected"; that is normal. Verify:

```bash
podman run --rm -v handshake-profile:/home/pwuser/.handshake-mcp handshake-mcp-server --status --virtual-display
```

Expect "Session status: Active (logged in)".

## Quirks

- `search_jobs` with `max_pages=1` can return raw text and empty structured `jobs`.
  Use `max_pages=2` or more.
- `sort_by=date` returned empty results; plain relevance sort with a `job_type_ids`
  filter worked. Higher job ids are newer.
- `get_job_details` includes `posted_at` and `deadline`, but deadlines are always
  posted date plus 30 days (a Handshake default). Treat them as soft.
- Apply URLs carry utm tracking params; strip them.
- Filters cannot express class year; check required graduation dates by hand.
