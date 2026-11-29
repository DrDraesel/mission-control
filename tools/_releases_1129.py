"""Releases + momentum check for the standing watchlist (core API, ~8 calls)."""
import json
import requests
from datetime import datetime

H = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}
REPOS = [
    "heygen-com/hyperframes",
    "Comfy-Org/ComfyUI",
    "zhouxiaoka/autoclip",
    "jub0t/Concat",
    "nexu-io/openmotion",
    "academa-labs/manimgx",
    "KyaniteLabs/kinocut",
    "ed-asriyan/lottie-converter",
]
out = {}
for r in REPOS:
    rec = {}
    try:
        j = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=30).json()
        rec["stars"] = j.get("stargazers_count")
        rec["pushed_at"] = (j.get("pushed_at") or "")[:10]
        rec["archived"] = j.get("archived")
        rec["license"] = (j.get("license") or {}).get("spdx_id")
    except Exception as e:
        rec["error"] = str(e)
    try:
        j = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=30).json()
        if j.get("tag_name"):
            rec["latest_tag"] = j["tag_name"]
            rec["published"] = (j.get("published_at") or "")[:10]
            assets = j.get("assets") or []
            rec["assets"] = [a["name"] for a in assets][:8]
            rec["asset_count"] = len(assets)
        else:
            rec["latest_tag"] = None
            rec["rel_msg"] = j.get("message")
    except Exception as e:
        rec["rel_error"] = str(e)
    out[r] = rec
    print(r, json.dumps(rec, ensure_ascii=False))
open(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\2026-11-29-releases.json", "w", encoding="utf-8").write(json.dumps(out, indent=1))
