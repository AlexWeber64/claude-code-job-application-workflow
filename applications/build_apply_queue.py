"""Build applications/apply-queue.html: a local-only page of the Handshake-MCP listings
still marked "Drafted" in TRACKER.md (resume made, not yet submitted). Rows added by hand
appear only if their notes contain [queue].

Run from anywhere:  python applications/build_apply_queue.py
Open the result straight from disk (file://). It is gitignored and never deployed.
build_tracker.py runs this too, so it refreshes with every tracker edit.
"""
import json
import pathlib
import re
from datetime import datetime
from urllib.parse import quote

here = pathlib.Path(__file__).parent


def file_url(path: pathlib.Path) -> str:
    # Relative to this page, so the folder can be moved without breaking links.
    return quote(path.relative_to(here).as_posix())


items = []
for line in (here / "TRACKER.md").read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if not line.startswith("|"):
        continue
    cells = [c.strip() for c in line.strip("|").split("|")]
    if len(cells) < 8 or cells[0] == "Company" or set(cells[0]) <= {"-", ":"}:
        continue
    company, role, folder, docs, deadline, status, _applied, notes = cells[:8]
    link = cells[8] if len(cells) >= 9 else ""
    if status != "Drafted":
        continue

    # Handshake listing: the notes record the job id for listings found through the MCP.
    m = re.search(r"Handshake[^()]*\(job (\d+)", notes)
    handshake = f"https://app.joinhandshake.com/jobs/{m.group(1)}" if m else ""

    # Only listings found through the Handshake MCP (a job id in the notes) belong here,
    # plus any row the user asks to add by hand, marked with [queue] in its notes.
    if not handshake and "[queue]" not in notes:
        continue

    files = []
    folder_path = here / folder
    if folder and folder_path.is_dir():
        for kind, pattern in (("Resume", "*_Resume_*"), ("Cover letter", "*_CoverLetter_*")):
            for tex in sorted(folder_path.glob(pattern + ".tex")):
                pdf = tex.with_suffix(".pdf")
                files.append({"kind": kind, "name": tex.stem, "pdf": file_url(pdf) if pdf.exists() else ""})
        jd = folder_path / "job-description.md"
        jd_url = file_url(jd) if jd.exists() else ""
    else:
        jd_url = ""

    # Email-only applications: build a mailto link from the address and subject in the notes.
    mail = ""
    em = re.search(r'by email to ([\w.+-]+@[\w.-]+)(?: with subject "([^"]+)")?', notes)
    if em and not link:
        mail = "mailto:" + em.group(1) + (("?subject=" + quote(em.group(2))) if em.group(2) else "")

    items.append({
        "company": company, "role": role, "folder": folder, "deadline": deadline,
        "notes": notes, "apply": link, "handshake": handshake, "mail": mail, "files": files, "jd": jd_url,
        "hold": "ON HOLD" in notes.upper(),
    })

data = json.dumps(items, ensure_ascii=False).replace("</", "<\\/")
html = (here / "apply_queue_template.html").read_text(encoding="utf-8")
html = html.replace("__DATA__", data).replace("__GENERATED__", datetime.now().strftime("%Y-%m-%d %H:%M"))
(here / "apply-queue.html").write_text(html, encoding="utf-8")
print(f"Wrote apply-queue.html with {len(items)} listings to apply to")
