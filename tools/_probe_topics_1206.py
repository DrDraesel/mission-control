"""Measure candidate TOPIC forms against the current ledger (12-06 rotation)."""
import json
import time
from pathlib import Path

import requests

ROOT = Path(r"C:\Users\GAMEPOWER\projects\mission-control")
HEADERS = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}
LED = json.load(open(ROOT / "research" / "daily" / "seen-repos.json"))
repos = {k.lower() for k in LED["repos"]}

CANDIDATES = [
    "topic:instagram-carousel",
    "topic:motion-graphics",
    "topic:video-templates",
    "topic:landing-page",
    "topic:prompt-to-video",
]

out = {}
for q in CANDIDATES:
    r = requests.get(
        "https://api.github.com/search/repositories",
        headers=HEADERS,
        params={"q": q, "sort": "stars", "order": "desc", "per_page": 12},
        timeout=30,
    )
    if r.status_code != 200:
        print(f"== {q}: HTTP {r.status_code} {r.text[:150]}")
        time.sleep(7)
        continue
    d = r.json()
    print(f"\n== {q}  total={d.get('total_count')}")
    rows = []
    for it in d.get("items", []):
        fn = it["full_name"]
        absent = fn.lower() not in repos
        rows.append({
            "full_name": fn,
            "stars": it["stargazers_count"],
            "license": (it.get("license") or {}).get("spdx_id"),
            "created": (it.get("created_at") or "")[:10],
            "pushed": (it.get("pushed_at") or "")[:10],
            "absent": absent,
            "desc": (it.get("description") or "")[:120],
        })
        print(f"  {'NEW ' if absent else 'old '}{it['stargazers_count']:>7} {fn}  [{rows[-1]['license']}] {rows[-1]['pushed']}  {rows[-1]['desc']}")
    out[q] = {"total": d.get("total_count"), "rows": rows}
    time.sleep(7)

json.dump(out, open(ROOT / "research" / "daily" / "2026-12-06-topic-probe.json", "w"), indent=1)
print("\nwrote 2026-12-06-topic-probe.json")
