"""API-verify curated-index ledger gaps (core endpoint, ~18 calls of the 60/hr bucket)."""
import json
import time
import requests
from pathlib import Path

H = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}
REPOS = [
    "Tencent-Hunyuan/HunyuanVideo-I2V",
    "drawcall/Proton",
    "lume/lume",
    "mfortne/mcp-video-editing",
    "OpenClip-App/agent-skills",
    "social-media-skills/video-to-shorts-skill",
    "social-media-skills/video-editing-skill",
    "AtlasCloudAI/atlas-explainer",
    "adobe-research/EditVerse",
    "streamlink/streamlink",
    "iawia002/lux",
    "soimort/you-get",
    "nexmoe/VidBee",
    "mattdesl/gifenc",
    "jeremyckahn/shifty",
    "franciscop/ola",
    "CreateJS/TweenJS",
    "AlibabaResearch/cut-craft-bench",
]
out = {}
for r in REPOS:
    try:
        j = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=30)
        if j.status_code != 200:
            out[r] = {"http": j.status_code, "msg": j.json().get("message")}
            print(r, "HTTP", j.status_code, out[r].get("msg"))
            time.sleep(1)
            continue
        j = j.json()
        rec = {
            "stars": j.get("stargazers_count"),
            "forks": j.get("forks_count"),
            "license": (j.get("license") or {}).get("spdx_id"),
            "language": j.get("language"),
            "created_at": (j.get("created_at") or "")[:10],
            "pushed_at": (j.get("pushed_at") or "")[:10],
            "archived": j.get("archived"),
            "description": (j.get("description") or "")[:180],
        }
        out[r] = rec
        print(f"{r:45s} {rec['stars']:>7}* {str(rec['license']):20s} pushed {rec['pushed_at']} {rec['language']}")
    except Exception as e:
        out[r] = {"error": str(e)}
        print(r, "ERR", e)
    time.sleep(1)
Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\2026-11-29-curated-meta.json").write_text(
    json.dumps(out, indent=1), encoding="utf-8")
print("saved", len(out))
