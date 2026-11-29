"""Fetch the ZanePoe curated index, diff repo slugs against the ledger, save today's copy."""
import json
import re
import requests
from pathlib import Path

ROOT = Path(r"C:\Users\GAMEPOWER\projects\mission-control")
OUT = ROOT / "research" / "daily" / "2026-11-29-curated-projects.md"
URL = "https://raw.githubusercontent.com/ZanePoe/awesome_ai_video_creation/main/docs/projects.md"

r = requests.get(URL, timeout=60)
r.raise_for_status()
OUT.write_text(r.text, encoding="utf-8")
print("fetched", len(r.text), "chars")

ledger = json.loads((ROOT / "research" / "daily" / "seen-repos.json").read_text(encoding="utf-8"))["repos"]
keys = {k.lower(): k for k in ledger}

# headings look like: ## [Name](https://github.com/owner/repo)
slugs = re.findall(r"## \[[^\]]+\]\(https://github\.com/([^/)]+/[^/)]+)\)", r.text)
print("entries:", len(slugs))
new = []
for s in slugs:
    if s.lower() not in keys:
        new.append(s)
print("NEW vs ledger:", len(new))
for s in new:
    print("  ", s)
