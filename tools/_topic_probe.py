"""Probe GitHub TOPIC candidates before spending a sweep rotation slot.

Usage: python tools/_topic_probe.py topic:whiteboard-animation topic:talking-head ...
Prints total_count + top 6 (stars/created/licence/description) for each topic.
Unauthenticated search API = 10 req/min; spaces calls 7 s.
"""
import sys, time
import requests

HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "hermes-research"}
CANDIDATES = sys.argv[1:] or ["topic:whiteboard-animation"]
for i, q in enumerate(CANDIDATES):
    if i:
        time.sleep(7)
    try:
        r = requests.get(
            "https://api.github.com/search/repositories",
            headers=HEADERS,
            params={"q": q, "sort": "stars", "order": "desc", "per_page": 5},
            timeout=30,
        )
        if r.status_code != 200:
            print(q, "HTTP", r.status_code, r.text[:100])
            continue
        d = r.json()
        print(f"\n{q}: total={d.get('total_count')}")
        for it in d.get("items", [])[:5]:
            print(f"   {it['full_name']} {it['stargazers_count']}* created={it['created_at'][:10]} lic={(it.get('license') or {}).get('spdx_id')} :: {(it.get('description') or '')[:70]}")
    except Exception as e:
        print(q, "ERR", e)
