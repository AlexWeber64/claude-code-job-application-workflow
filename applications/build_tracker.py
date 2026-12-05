"""Build applications/tracker.html from applications/TRACKER.md.

Run from anywhere:  python applications/build_tracker.py
"""
import json
import pathlib
from datetime import datetime

here = pathlib.Path(__file__).parent
rows = []
for line in (here / "TRACKER.md").read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line.startswith("|"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    if len(cells) < 7 or cells[0] in ("Company",) or set(cells[0]) <= {"-", ":"}:
        continue
    link = cells[8] if len(cells) >= 9 else ""
    if len(cells) >= 8:
        company, role, folder, docs, deadline, status, applied_on, notes = cells[:8]
    else:
        company, role, folder, docs, deadline, status, notes = cells[:7]
        applied_on = ""
    rows.append({
        "company": company, "role": role, "folder": folder, "docs": docs,
        "deadline": deadline, "status": status, "applied": applied_on, "notes": notes, "link": link,
        "order": len(rows),
    })

data = json.dumps(rows, ensure_ascii=False).replace("</", "<\\/")
html = (here / "tracker_template.html").read_text(encoding="utf-8")
html = html.replace("__DATA__", data).replace("__GENERATED__", datetime.now().strftime("%Y-%m-%d %H:%M"))
(here / "tracker.html").write_text(html, encoding="utf-8")
print(f"Wrote tracker.html with {len(rows)} rows")

# Also refresh the local-only apply queue (Drafted rows), which is never deployed.
import subprocess
import sys
subprocess.run([sys.executable, str(here / "build_apply_queue.py")], check=True)
