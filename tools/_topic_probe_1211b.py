"""Live-probe candidate TOPIC forms before spending a sweep slot (2026-12-11, round 2)."""
import json
import time

import requests

HEADERS = {
    "User-Agent": "mission-control-research/1.0",
    "Accept": "application/vnd.github+json",
}

QUERIES = [
    ("topic:logo-animation", "topic:logo-animation"),
    ("topic:infographic", "topic:infographic"),
    ("topic:super-resolution", "topic:super-resolution"),
]

out = {}
for i, (slug, q) in enumerate(QUERIES):
    if i:
        time.sleep(8)
    url = "https://api.github.com/search/repositories"
    params = {"q": q, "sort": "stars", "order": "desc", "per_page": 12}
    r = requests.get(url, headers=HEADERS, params=params, timeout=30)
    print(f"== {slug}: HTTP {r.status_code} total={r.json().get('total_count') if r.status_code==200 else '?'}")
    if r.status_code == 200:
        rows = []
        for it in r.json().get("items", []):
            row = {
                "full_name": it["full_name"],
                "stars": it["stargazers_count"],
                "license": (it.get("license") or {}).get("spdx_id"),
                "language": it.get("language"),
                "created_at": it["created_at"][:10],
                "pushed_at": it["pushed_at"][:10],
                "forks": it["forks_count"],
                "archived": it.get("archived", False),
                "description": (it.get("description") or "")[:140],
                "topics": it.get("topics", [])[:8],
            }
            rows.append(row)
            print(f"  {row['stars']:>7}* {row['full_name']:<48} {str(row['license']):<14} {str(row['language']):<12} pushed {row['pushed_at']} c {row['created_at']} | {row['description'][:100]}")
        out[slug] = {"total": r.json().get("total_count"), "rows": rows}
    else:
        print(r.text[:300])

with open(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\topic-probe-2026-12-11b.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("saved topic-probe-2026-12-11b.json")
