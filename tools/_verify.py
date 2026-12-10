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
    # --- 12-10 web-lane wave (created 12-09) ---
    "Misakago/langcore-live2d-studio",
    "haskaomni/koma-rig",
    "maobao-ai/banana3-25d-parallax",
    "egoist/motionscript",
    # --- 12-10 sweep finds ---
    "finnmckenty/NTSCRT",
    "gkurt/tegaki",
    "sczhou/ProPainter",
    "lixiaowen-xw/DiffuEraser",
    "zllrunning/video-object-removal",
    "HypoX64/DeepMosaics",
    "researchmm/STTN",
    "hitachinsk/FGT",
    "TencentARC/VideoPainter",
    "MCG-NKU/E2FGVI",
    "dyne/frei0r",
    "fand/vfx-js",
    "oubenruing/svg-text-animate",
    "Akascape/Datamosher-Pro",
    "XiaoyeCodes/code-animation-prompts",
    "zahT3/china",
    # --- momentum refresh ---
    "heygen-com/hyperframes",
    "OpenMontageInc/OpenMontage",
    "nexu-io/openmotion",
    "zhouxiaoka/autoclip",
    "jub0t/Concat",
    "b-editor/beutl",
    "KyaniteLabs/kinocut",
    "academa-labs/manimgx",
    "Vincentwei1021/video-shotcraft",
    "iamajmeena/neonclipping",
    "ACE-Music/ACE-Step-1.5",
    "deepbeepmeep/WanGP",
    "Lightricks/LTX-Video",
    "Lightricks/LTX-2",
    "Comfy-Org/ComfyUI",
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
