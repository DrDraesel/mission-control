import json, time, sys
import requests

HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "hermes-research"}

CANDIDATES = [
    ("topic:short-video", "topic:short-video"),
    ("topic:3d-web", "topic:3d-web"),
    ("topic:video-upscaling", "topic:video-upscaling"),
    ("topic:digital-human", "topic:digital-human"),
    ("topic:reels", "topic:reels"),
    ("topic:carousel", "topic:carousel"),
    ("topic:podcast", "topic:podcast"),
    ("topic:web-animation", "topic:web-animation"),
]

out = {}
for i, (slug, q) in enumerate(CANDIDATES):
    if i:
        time.sleep(7)
    url = "https://api.github.com/search/repositories"
    params = {"q": q, "sort": "stars", "order": "desc", "per_page": 12}
    try:
        r = requests.get(url, headers=HEADERS, params=params, timeout=30)
        if r.status_code != 200:
            print(f"{slug}: HTTP {r.status_code} {r.text[:200]}", flush=True)
            continue
        d = r.json()
        items = [{"full_name": it["full_name"], "stars": it["stargazers_count"],
                  "desc": (it.get("description") or "")[:110],
                  "created": it.get("created_at"), "pushed": it.get("pushed_at"),
                  "license": (it.get("license") or {}).get("spdx_id")} for it in d.get("items", [])]
        out[slug] = {"total": d.get("total_count"), "items": items}
        print(f"\n=== {slug} total={d.get('total_count')}", flush=True)
        for it in items:
            print(f"  {it['full_name']} {it['stars']}* [{it['license']}] {it['desc']}", flush=True)
    except Exception as e:
        print(f"{slug}: ERR {e}", flush=True)

with open(r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/topic-probe-2026-12-08.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("\nDONE")
