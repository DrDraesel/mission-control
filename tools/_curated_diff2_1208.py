import json, re

md = open(r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/2026-12-08-curated-projects.md", encoding="utf-8", errors="replace").read()
# project headers only: ## [Name](https://github.com/owner/repo)
heads = re.findall(r"^## \[([^\]]+)\]\(https://github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)\)", md, re.M)
print(f"project headers: {len(heads)}")
led = json.load(open(r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/seen-repos.json", encoding="utf-8"))
keys = {k.lower(): k for k in led["repos"]}
absent = [(n, s) for n, s in heads if s.lower() not in keys]
print(f"absent from ledger: {len(absent)}")
for n, s in absent:
    print(f"   {s}  ({n})")
