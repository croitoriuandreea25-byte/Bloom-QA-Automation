"""Basic credential-pattern scan of reachable Git history; not a complete secret audit."""
import re
import subprocess

pattern = re.compile(rb"github_pat_[A-Za-z0-9_]{30,}|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")
objects = subprocess.check_output(["git", "rev-list", "--objects", "--all"]).splitlines()
hits = set()
for entry in objects:
    sha = entry.split(b" ", 1)[0].decode()
    if subprocess.check_output(["git", "cat-file", "-t", sha]).strip() != b"blob":
        continue
    if pattern.search(subprocess.check_output(["git", "cat-file", "blob", sha])):
        hits.add(sha)
if hits:
    raise SystemExit(f"Potential credentials in {len(hits)} historical blobs; investigate privately.")
print("No matches for configured credential patterns in reachable history.")
