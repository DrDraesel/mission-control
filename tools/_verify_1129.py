"""Core-verify today's new candidates + Windows asset check (~12 calls)."""
import json
import time
import requests
from pathlib import Path

H = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}
REPOS = [
    "xiaoerofficial021-collab/FlowHMR-Windows",
    "RVC-Boss/GPT-SoVITS",
    "2noise/ChatTTS",
    "fishaudio/fish-speech",
    "mudler/LocalAI",
    "unslothai/unsloth",
    "mpv-player/mpv",
    "bilibili/ijkplayer",
    "leaf7684/windows-modern-media-player",
]
out = {}
for r in REPOS:
    rec = {}
    try:
        j = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=30).json()
        rec.update({
            "stars": j.get("stargazers_count"), "forks": j.get("forks_count"),
            "license": (j.get("license") or {}).get("spdx_id"), "language": j.get("language"),
            "created_at": (j.get("created_at") or "")[:10], "pushed_at": (j.get("pushed_at") or "")[:10],
            "archived": j.get("archived"), "description": (j.get("description") or "")[:160],
        })
    except Exception as e:
        rec["error"] = str(e)
    try:
        j = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=30).json()
        rec["tag"] = j.get("tag_name")
        rec["published"] = (j.get("published_at") or "")[:10]
        rec["assets"] = [a["name"] for a in (j.get("assets") or [])][:6]
    except Exception as e:
        rec["rel_error"] = str(e)
    out[r] = rec
    print(f"{r:48s} {rec.get('stars')}* {rec.get('license')} pushed {rec.get('pushed_at')} tag={rec.get('tag')}")
    print("   assets:", rec.get("assets"))
    time.sleep(1)
Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\2026-11-29-repo-meta.json").write_text(
    json.dumps(out, indent=1), encoding="utf-8")
print("saved", len(out))
