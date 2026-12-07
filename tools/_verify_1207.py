"""12-07 verification: core /repos API for today's candidates (60/hr bucket, separate from search)."""
import sys, json, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import requests

OUT = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily")
today = "2026-12-07"
HEADERS = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}

REPOS = [
    "wrong-nebula/jolteon",
    "gokayfem/image-to-sculpt",
    "limin112/paperX",
    "sakuraoxo-clio/weiyu-vibevideo-skills",
    "suyash-singh101/fast-dpdfnet",
    "Supra-3D/SUPRA-Tex",
    "synvia-corp/Open-Higgsfield",
    "dqev/rustorizer",
    "Maliot100X/CodeReel-Studio",
    "antgroup/echomimic_v2",
    "antgroup/echomimic",
    "GVCLab/PersonaLive",
    "Huanshere/VideoLingo",
    "krillinai/OpenCreator",
    "Shrey-55/3b1b-explainer",
    "mallahyari/tiny-ava",
    "xuliang2024/video-watermark-remover",
    "chenyme/Chenyme-AAVT",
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
            print(f"OK {repo}: {meta[repo]['stars']}* lic={meta[repo]['license']} created={meta[repo]['created_at']} pushed={meta[repo]['pushed_at']} lang={meta[repo]['language']}")
        else:
            print(f"HTTP {r.status_code} {repo}")
    except Exception as e:
        print("err", repo, e)
    time.sleep(1)

(OUT / f"{today}-repo-meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
print(f"saved meta for {len(meta)} repos")
