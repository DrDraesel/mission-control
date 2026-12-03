"""Verify 2026-12-03 key repos via GitHub REST API."""
import json
import time
from datetime import date
from pathlib import Path

import requests

OUT = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily")
today = date.today().isoformat()
HEADERS = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}

REPOS = [
    # --- trendshift today ---
    "wrong-nebula/forma",
    "dmtrKovalenko/fframes",
    # --- topic:svg-animation debut ---
    "rullerzhou-afk/clawd-on-desk",
    "nolangz/pixel2motion",
    "jeremy-prt/bloub",
    "JDhruv14/line-art-animation",
    # --- topic:youtube-automation debut ---
    "kaomei/stickman-video-director",
    "darkzOGx/youtube-automation-agent",
    "naqashafzal/AI-Content-Studio",
    "hassancs91/claude-youtube-editor",
    # --- typography-animation sibling (probed, not added) ---
    "gkurt/tegaki",
    # --- momentum refresh ---
    "heygen-com/hyperframes",
    "OpenMontageInc/OpenMontage",
    "zhouxiaoka/autoclip",
    "KyaniteLabs/kinocut",
    "academa-labs/manimgx",
]

meta = {}
for repo in REPOS:
    try:
        r = requests.get(f"https://api.github.com/repos/{repo}", headers=HEADERS, timeout=20)
        if r.status_code == 200:
            d = r.json()
            meta[repo] = {
                "stars": d.get("stargazers_count"),
                "forks": d.get("forks_count"),
                "license": (d.get("license") or {}).get("spdx_id"),
                "language": d.get("language"),
                "created_at": (d.get("created_at") or "")[:10],
                "pushed_at": (d.get("pushed_at") or "")[:10],
                "description": (d.get("description") or "")[:200],
                "topics": d.get("topics", []),
                "homepage": d.get("homepage"),
                "archived": d.get("archived"),
            }
            m = meta[repo]
            print(f"OK {repo}: {m['stars']}* lic={m['license']} created={m['created_at']} pushed={m['pushed_at']} lang={m['language']} forks={m['forks']}")
        elif r.status_code in (301, 404):
            print(f"HTTP {r.status_code} {repo}")
        else:
            print(f"HTTP {r.status_code} {repo} {r.text[:120]}")
    except Exception as e:
        print("err", repo, e)
    time.sleep(1)

(OUT / f"{today}-repo-meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"saved meta for {len(meta)} repos")
