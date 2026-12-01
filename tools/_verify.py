"""Verify key repos of today via GitHub REST API (stars/license/pushed_at). Only report verified numbers."""
import json
import time
from datetime import date
from pathlib import Path

import requests

OUT = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily")
today = date.today().isoformat()
HEADERS = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}

REPOS = [
    # --- 12-01 topic:whiteboard-animation debut (the day's productive lane) ---
    "geeklee/srt-whiteboard-animation",
    "ChenShuo2004/cs-board",
    "letuandat131/whiteboard-animation-vi",
    "molly554/whiteboard-ai-tutor",
    "haiderfarooq3/khan-explainer",
    "JamesDimachkie/make-the-film",
    "eynalliomer/vidbucks",
    "Rsverma/OpenDoodler",
    "SpeedPainterOrg/explainer-video",
    "ToBeWin/HandDraw-Skill",
    "nutllwhy/whiteboard-book-video-skill",
    "makesynt/seqvio",
    # --- 12-01 web lane (agent skills, on-mandate) ---
    "OneMoh/html-explainer",
    "AbubakrChan/product-launch-motion",
    # --- 12-01 topic:instagram-reels debut ---
    "Vibha-Ramprakash/claude-video-effects",
    "jipraks/yt-short-clipper",
    "gyoridavid/short-video-maker",
    "mutonby/shortcast",
    "hoaianle/Instagram-Downloader",
    # --- 12-01 topic:data-visualization debut (famous gaps, chart pipeline) ---
    "d3/d3",
    "apache/echarts",
    # --- 12-01 stragglers ---
    "Xiangyu-CAS/ReaCut",
    # --- momentum refresh ---
    "heygen-com/hyperframes",
    "OpenMontageInc/OpenMontage",
    "nexu-io/openmotion",
    "zhouxiaoka/autoclip",
    "jub0t/Concat",
    "KyaniteLabs/kinocut",
    "academa-labs/manimgx",
    "digitalsamba/agent-video-toolkit",
    "ACE-Music/ACE-Step-1.5",
    "Vincentwei1021/video-shotcraft",
    "iamajmeena/neonclipping",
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
            }
            print(f"OK {repo}: {meta[repo]['stars']}* lic={meta[repo]['license']} created={meta[repo]['created_at']} pushed={meta[repo]['pushed_at']} lang={meta[repo]['language']}")
        else:
            print(f"HTTP {r.status_code} {repo}")
    except Exception as e:
        print("err", repo, e)
    time.sleep(1)

(OUT / f"{today}-repo-meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"saved meta for {len(meta)} repos")
