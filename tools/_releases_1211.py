"""Release/momentum check for key ledgered repos (2026-12-11)."""
import json
import time

import requests

H = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}

REPOS = [
    "Comfy-Org/ComfyUI",
    "heygen-com/hyperframes",
    "jub0t/Concat",
    "zhouxiaoka/autoclip",
    "OpenMontageInc/OpenMontage",
    "KyaniteLabs/kinocut",
]

out = {}
for i, n in enumerate(REPOS):
    if i:
        time.sleep(1.0)
    r = requests.get(f"https://api.github.com/repos/{n}/releases/latest", headers=H, timeout=30)
    if r.status_code == 200:
        d = r.json()
        assets = [a["name"] for a in d.get("assets", [])][:6]
        print(f"{n:<34} {d.get('tag_name'):<14} {d.get('published_at','')[:10]}  assets={assets}")
        out[n] = {"tag": d.get("tag_name"), "published": d.get("published_at", "")[:10], "assets": assets}
    else:
        print(f"{n:<34} HTTP {r.status_code}")
        out[n] = {"error": r.status_code}

# star counts via core API for momentum
for i, n in enumerate(REPOS):
    time.sleep(1.0)
    r = requests.get(f"https://api.github.com/repos/{n}", headers=H, timeout=30)
    if r.status_code == 200:
        d = r.json()
        print(f"{n:<34} stars={d['stargazers_count']}")
        out[n]["stars"] = d["stargazers_count"]

with open(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\2026-12-11-releases.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("saved")
