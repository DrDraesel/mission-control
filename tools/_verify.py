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
    # --- 12-12 web lane / gitnova / trendshift ---
    "ACE-Music/ACE-Music-V1-Flash",
    "petergpt/cpp-3d-styles",
    "baidu/Unlimited-SVG",
    "microsoft/TRELLIS.2",
    "maobao-ai/banana3-3d-poster",
    "Kanvis-chen/kanvis-studio-3.0",
    "sfumato-ai/tela",
    "MrNeRF/LichtFeld-Studio",
    "livliv-dev/player",
    "alchaincyf/huashu-art-motion",
    "mromidev/claude-animated-shorts",
    "Anil-matcha/AI-Youtube-Shorts-Generator",
    "sarpstar/cinecode",
    "feitangyuan/onetake",
    # --- 12-12 topic debuts (top-12 absences) ---
    "jberg/butterchurn",
    "milkdrop2077/MilkDrop3",
    "Nyankomintsu/world-execute-me-lyric-mv",
    "wish-motion/skills",
    "enraidev/lyricsenrai",
    "ahkamboh/agent-caption",
    # --- momentum refresh ---
    "heygen-com/hyperframes",
    "OpenMontageInc/OpenMontage",
    "zhouxiaoka/autoclip",
    "jub0t/Concat",
    "Comfy-Org/ComfyUI",
    "ACE-Music/ACE-Step-1.5",
    "KyaniteLabs/kinocut",
    "kaomei/explainer-video",
    "vovanphuc/HarmoChrono",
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
