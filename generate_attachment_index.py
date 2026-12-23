from pathlib import Path
import json
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
ATTACHMENTS = ROOT / "attachments"
OUT = ROOT / "data" / "attachments.json"

manifest = {}
if not ATTACHMENTS.exists():
    raise SystemExit("Could not find the attachments folder beside index.html.")

for folder in sorted(p for p in ATTACHMENTS.iterdir() if p.is_dir()):
    prefix = folder.name.split("_", 1)[0]
    if not prefix.isdigit():
        continue
    job_id = f"job-{int(prefix):03d}"
    files = []
    for pdf in sorted(folder.rglob("*")):
        if pdf.is_file() and pdf.suffix.lower() == ".pdf":
            rel = pdf.relative_to(ROOT).as_posix()
            files.append({"name": pdf.name, "path": "/".join(quote(part) for part in rel.split("/"))})
    if files:
        manifest[job_id] = files

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Created {OUT.relative_to(ROOT)}")
print(f"Mapped PDFs for {len(manifest)} of 62 postings; {sum(map(len, manifest.values()))} PDF file(s) found.")
for job_id, files in manifest.items():
    print(f"{job_id}: {len(files)} PDF(s)")
