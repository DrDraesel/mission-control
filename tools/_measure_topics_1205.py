import json, time
import requests

H = {"Accept": "application/vnd.github+json", "User-Agent": "mc-research"}
led = json.load(open("research/daily/seen-repos.json", encoding="utf-8"))["repos"]
low = {k.lower() for k in led}

TOPICS = ["topic:threejs", "topic:blender-addon", "topic:3d-website",
          "topic:web-animation", "topic:video-ads", "topic:content-automation"]

for t in TOPICS:
    r = requests.get("https://api.github.com/search/repositories", headers=H,
                     params={"q": t, "sort": "stars", "order": "desc", "per_page": 12}, timeout=30)
    if r.status_code != 200:
        print(t, "HTTP", r.status_code)
        time.sleep(7)
        continue
    d = r.json()
    items = d.get("items", [])
    absent = [i for i in items if i["full_name"].lower() not in low]
    print(f"\n{t}  total={d.get('total_count')}  absent_in_top12={len(absent)}")
    for i in items:
        mark = "NEW " if i["full_name"].lower() not in low else "old "
        print(f"  {mark}{i['stargazers_count']:>7} {(i.get('license') or {}).get('spdx_id') or '-':<12} {i['full_name']}  {(i['description'] or '')[:70]}")
    time.sleep(7)
