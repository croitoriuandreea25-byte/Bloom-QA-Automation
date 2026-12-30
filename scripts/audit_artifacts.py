"""Scan retained artifact text for common credential patterns; images require manual review."""
import io
import json
import re
import subprocess
import os
import zipfile

repo = os.environ["GITHUB_REPOSITORY"]
pattern = re.compile(rb"github_pat_[A-Za-z0-9_]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")
def api(path):
    return subprocess.check_output(["gh", "api", path])
page = 1
archives = images = hits = 0
while True:
    batch = json.loads(api(f"repos/{repo}/actions/artifacts?per_page=100&page={page}"))["artifacts"]
    if not batch:
        break
    for artifact in batch:
        if artifact["expired"]:
            continue
        data = api(f"repos/{repo}/actions/artifacts/{artifact['id']}/zip")
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            for entry in archive.infolist():
                if entry.is_dir():
                    continue
                if entry.filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
                    images += 1
                    continue
                if pattern.search(archive.read(entry)):
                    hits += 1
        archives += 1
    page += 1
print(f"Scanned {archives} retained archives; {images} image entries require manual review; {hits} credential-pattern matches.")
if hits:
    raise SystemExit("Investigate potential credentials privately before publication.")
