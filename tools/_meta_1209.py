"""API-verify key repos for 2026-12-09 report -> research/daily/2026-12-09-repo-meta.json"""
import json
import urllib.request
from pathlib import Path

OUT = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\2026-12-09-repo-meta.json")
REPOS = [
    "wrong-nebula/sculta",
    "b-editor/beutl",
    "blotato/contentskills",
    "HerRei/local-upscale",
    "tensorforger/ComfyUI-Steppe",
    "AlLHHH/ALH-Pro",
    "kiselas/every-frame-is-code",
    "Gaurox/FrameShift",
    "Garionhk/RTX-VSR-Studio",
    "Kizzuwatnaa/DLSS5-Autopilot",
    "OpenShot/openshot-qt",
    "jub0t/Concat",
    "openfilm/openfilm",
    "heygen-com/hyperframes",
    "Forward-Future/scarlet",
]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "mc/1.0", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

meta = {}
for r in REPOS:
    try:
        d = get(f"https://api.github.com/repos/{r}")
        meta[r] = {
            "stars": d.get("stargazers_count"),
            "forks": d.get("forks_count"),
            "license": (d.get("license") or {}).get("spdx_id"),
            "language": d.get("language"),
            "created_at": d.get("created_at"),
            "pushed_at": d.get("pushed_at"),
            "archived": d.get("archived"),
            "description": (d.get("description") or "")[:200],
            "verified": "2026-12-09",
        }
        print(f"{r:35s} {meta[r]['stars']:>6} {meta[r]['license']} {meta[r]['pushed_at']}")
    except Exception as e:
        print(f"{r:35s} ERR {e}")

OUT.write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
print("wrote", OUT, len(meta))
