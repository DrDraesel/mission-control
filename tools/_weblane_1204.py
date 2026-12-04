"""12-04 web lane: trending, trendshift, curated index, aifilmhq feed."""
import re
import requests

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) mission-control-research/1.0"}
D = "research/daily/"
TODAY = "2026-12-04"

jobs = [
    ("https://github.com/trending?since=daily", f"{D}trending-{TODAY}.html"),
    ("https://trendshift.io/", f"{D}trendshift-{TODAY}.html"),
    ("https://raw.githubusercontent.com/ZanePoe/awesome_ai_video_creation/main/docs/projects.md",
     f"{D}{TODAY}-curated-projects.md"),
    ("https://aifilmhq.com/feed.xml", f"{D}{TODAY}-aifilmhq.xml"),
]

for url, path in jobs:
    try:
        r = requests.get(url, headers=UA, timeout=45)
        open(path, "w", encoding="utf-8", errors="replace").write(r.text)
        print(f"{r.status_code} {len(r.text):>7} {path}")
    except Exception as e:
        print(f"ERR {url}: {e}")

# trending parse
html = open(f"{D}trending-{TODAY}.html", encoding="utf-8", errors="replace").read()
repos = re.findall(r'<h2 class="h3 lh-condensed">\s*<a href="/([^"/]+/[^"/]+)"', html)
stars = re.findall(r'<span class="d-inline-block float-sm-right">\s*([^<]+)</span>', html)
print("\nTRENDING", len(repos))
for i, r in enumerate(repos[:30]):
    s = stars[i].strip() if i < len(stars) else "?"
    print("  ", r, "|", s)
