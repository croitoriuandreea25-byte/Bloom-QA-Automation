"""Publish aggregate JUnit evidence to the private website branch, never raw logs."""
import base64
import json
import os
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

def summarize(path):
    result = dict(total=0, passed=0, failed=0, skipped=0, seconds=0.0, groups={})
    if not Path(path).exists():
        return result
    root = ET.parse(path).getroot()
    for case in root.iter("testcase"):
        group = case.get("classname", "").split(".")[-1]
        g = result["groups"].setdefault(group, dict(total=0, passed=0, failed=0, skipped=0))
        state = "failed" if case.find("failure") is not None or case.find("error") is not None else "skipped" if case.find("skipped") is not None else "passed"
        for x in (result, g):
            x["total"] += 1
            x[state] += 1
        result["seconds"] += float(case.get("time", 0))
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    if suites:
        result["seconds"] = sum(float(s.get("time", 0)) for s in suites)
    return result

def main():
    token = os.environ.get("BLOOM_REPORT_TOKEN")
    if not token:
        raise SystemExit("BLOOM_REPORT_TOKEN missing; dashboard publication failed")
    endpoint = "https://api.github.com/repos/croitoriuandreea25-byte/BloomCreativeStudio/contents/qa-results.json"
    def request(method, url, payload=None):
        req = urllib.request.Request(url, data=json.dumps(payload).encode() if payload else None, method=method, headers={"Authorization":"Bearer "+token,"Accept":"application/vnd.github+json","Content-Type":"application/json"})
        with urllib.request.urlopen(req, timeout=30) as res:
            return json.load(res)
    try:
        request("GET", "https://api.github.com/repos/croitoriuandreea25-byte/BloomCreativeStudio")
        request("GET", "https://api.github.com/repos/croitoriuandreea25-byte/BloomCreativeStudio/branches/v6-redesign")
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"Publisher access check failed (HTTP {exc.code}). Verify BLOOM_REPORT_TOKEN repository selection, Contents read/write permission, and expiration.") from None
    b, u = summarize("reports/junit.xml"), summarize("reports/unit.xml")
    target = urlsplit(os.environ.get("BLOOM_BASE_URL",""))
    safe_target = target.scheme + "://" + (target.hostname or "") + (":" + str(target.port) if target.port else "")
    run = dict(id=int(os.environ["GITHUB_RUN_ID"]), number=int(os.environ["GITHUB_RUN_NUMBER"]), attempt=int(os.environ["GITHUB_RUN_ATTEMPT"]), timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"), sha=os.environ["GITHUB_SHA"], target=safe_target, browser=b, unit=u, status="incomplete" if b["total"] != 88 or u["total"] != 12 or b["skipped"] or u["skipped"] else "failed" if b["failed"] or u["failed"] else "completed")
    for _ in range(4):
        sha = None
        try:
            old = request("GET", endpoint+"?ref=v6-redesign")
            sha = old["sha"]
            history = json.loads(base64.b64decode(old["content"]))["history"]
        except urllib.error.HTTPError as exc:
            if exc.code != 404: raise
            history = []
        history = [x for x in history if (x["number"],x["attempt"]) != (run["number"],run["attempt"])] + [run]
        history.sort(key=lambda x:(x["number"],x["attempt"]), reverse=True)
        payload = dict(message="Publish QA evidence for run "+str(run["id"]), branch="v6-redesign", content=base64.b64encode(json.dumps(dict(latest=history[0],history=history[:20]),indent=2).encode()).decode())
        if sha: payload["sha"]=sha
        try:
            request("PUT",endpoint,payload)
            return
        except urllib.error.HTTPError as exc:
            if exc.code in (403,404):
                raise SystemExit(f"Report write denied (HTTP {exc.code}). Verify Contents read/write permission on BloomCreativeStudio and branch restrictions.") from None
            if exc.code not in (409,422): raise
    raise RuntimeError("Concurrent publication could not be resolved")

if __name__ == "__main__":
    main()
