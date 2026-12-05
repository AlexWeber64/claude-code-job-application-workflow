"""OPTIONAL: rebuild tracker.html and publish it to a Cloudflare Pages project.

Run from anywhere:  python applications/deploy_tracker.py

Skip this file entirely if you only want to open tracker.html locally.

Setup (once):
  1. npm i -g wrangler   (or rely on npx), then `npx wrangler login`
  2. Create a Pages project, e.g. `npx wrangler pages project create my-tracker`
  3. Put the site behind Cloudflare Access in the Cloudflare dashboard. The tracker
     lists employers and application status, so do NOT leave it public.
  4. Set TRACKER_PROJECT to the project name (default below).

Deploying only replaces the page contents; it never touches the access policy.
"""
import os
import pathlib
import shutil
import subprocess
import sys

here = pathlib.Path(__file__).parent
site = here / "_site"
project = os.environ.get("TRACKER_PROJECT", "my-tracker")

subprocess.run([sys.executable, str(here / "build_tracker.py")], check=True)

site.mkdir(exist_ok=True)
shutil.copy(here / "tracker.html", site / "index.html")
(site / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n", encoding="utf-8")

subprocess.run(
    ["npx", "wrangler", "pages", "deploy", str(site),
     "--project-name", project, "--branch", "main", "--commit-dirty=true"],
    # shell=True is only needed on Windows (npx is a .cmd file); on Linux and macOS a
    # list with shell=True would run bare "npx" and silently skip the deploy.
    check=True, shell=(os.name == "nt"),
)
