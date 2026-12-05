import json, re, sys

CUR = "research/daily/2026-12-05-curated-projects.md"
LEDGER = "research/daily/seen-repos.json"

d = json.load(open(LEDGER, encoding="utf-8"))
repos = d["repos"]
keys = list(repos.keys())

text = open(CUR, encoding="utf-8").read()
# headings look like: ## [Name](https://github.com/owner/repo)
slugs = re.findall(r"##\s*\[[^\]]*\]\(https://github\.com/([^/)]+/[^/)]+)\)", text)
print("curated slugs:", len(slugs))

seen_lower = set(k.lower() for k in keys)
absent = []
for s in slugs:
    if s.lower() not in seen_lower:
        absent.append(s)

print("absent from ledger:", len(absent))
for s in absent:
    print("  ABSENT", s)

# also list the newest-looking ones present, for context
print("\n-- sample ledger keys --")
print(keys[:3], len(keys))
