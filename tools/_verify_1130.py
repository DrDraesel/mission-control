"""Verify key repos of 2026-11-30 via GitHub REST API (stars/license/pushed_at)."""
import json
import time
from datetime import date
from pathlib import Path

import requests

OUT = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily")
today = date.today().isoformat()
HEADERS = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}

REPOS = [
    # --- 11-30 creative-coding topic debut (7 raw-new, the day's productive lane) ---
    "processing/p5.js",
    "terkelg/awesome-creative-coding",
    "openframeworks/openFrameworks",
    "nannou-org/nannou",
    "css-doodle/css-doodle",
    "cocopon/tweakpane",
    "nateherkai/scroll-craft",
    # --- 11-30 music-generation gap ---
    "ACE-Music/ACE-Step-1.5",
    "ACE-Music/ACE-Step",
    # --- 11-30 css-animation topic: usable tail ---
    "iart-ai/web-animation-skills",
    "KumarSashank/motiscope",
    "codedbytahir/motionforge",
    # --- 11-30 curated-index new entries ---
    "jtydhr88/ComfyReel",
    "digitalsamba/agent-video-toolkit",
    "lixiaoxiao9888-create/manju-laoli-skill",
    "CreateJS/TweenJS",
    "mattdesl/gifenc",
    # --- 11-30 web/trendshift lane ---
    "clipy-recorder/clipy",
    "sol1560/Captae",
    "VUILabsAI/Luna-Translator",
    # --- 11-30 suspected fake-star installer wave ---
    "Nebula4207/av1-video-encoder-gui",
    "perl564/ltx-director-id-lora-portable",
    "yogurttern/ltx-image-to-video-with-stg-fp8",
    "martha90340/ltx-video-cuda-x64",
    "nileshgroup1991/krea-ai-pro",
    # --- 11-30 momentum refresh ---
    "heygen-com/hyperframes",
    "OpenMontageInc/OpenMontage",
    "zhouxiaoka/autoclip",
    "jub0t/Concat",
    "nexu-io/openmotion",
    "KyaniteLabs/kinocut",
    "iamajmeena/neonclipping",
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
            }
            print(f"OK {repo}: {meta[repo]['stars']}* lic={meta[repo]['license']} created={meta[repo]['created_at']} pushed={meta[repo]['pushed_at']} lang={meta[repo]['language']}")
        else:
            print(f"HTTP {r.status_code} {repo}")
    except Exception as e:
        print("err", repo, e)
    time.sleep(1)

(OUT / f"{today}-repo-meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"saved meta for {len(meta)} repos")
