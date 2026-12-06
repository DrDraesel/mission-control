"""Extract repo slugs from a markdown/HTML blob and report ledger membership."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(r"C:\Users\GAMEPOWER\projects\mission-control")
LED = json.load(open(ROOT / "research" / "daily" / "seen-repos.json"))
repos = {k.lower(): v for k, v in LED["repos"].items()}

text = Path(sys.argv[1]).read_text(encoding="utf-8", errors="ignore")
slugs = []
for pat in (
    r"api\.github\.com/repos/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)",
    r"(?<!api\.)github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)",
):
    for owner, repo in re.findall(pat, text):
        s = f"{owner}/{repo}".rstrip(").,")
        if s.lower() not in [x.lower() for x in slugs]:
            slugs.append(s)
new = [s for s in slugs if s.lower() not in repos]
print(f"total unique slugs: {len(slugs)}  absent from ledger: {len(new)}")
for s in new:
    print("  NEW", s)
