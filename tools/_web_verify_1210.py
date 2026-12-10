import json, time
import requests

LED = r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/seen-repos.json"
led = json.load(open(LED, encoding="utf-8"))
keys = {k.lower(): k for k in led["repos"]}

SLUGS = [
    "Misakago/langcore-live2d-studio",
    "maobao-ai/banana3-25d-parallax",
    "haskaomni/koma-rig",
    "egoist/motionscript",
    "tarpetos/mimvox",
    "zahT3/china",
    "baidu/Unlimited-SVG",
    "chingswy/unrender",
    "PramaLLC/BEN3",
    "kota-zo/Orpheon",
    "sarpstar/cinecode",
    "XiaoyeCodes/code-animation-prompts",
    "social-media-skills/video-to-shorts-skill",
    "mfortne/mcp-video-editing",
    "OpenClip-App/agent-skills",
]

HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "hermes-research"}
out = {}
for i, s in enumerate(SLUGS):
    inledger = keys.get(s.lower())
    try:
        if i:
            time.sleep(1.2)
        r = requests.get(f"https://api.github.com/repos/{s}", headers=HEADERS, timeout=30)
        if r.status_code == 200:
            d = r.json()
            lic = (d.get("license") or {}).get("spdx_id")
            info = f"{d['stargazers_count']}* created={d['created_at'][:10]} pushed={d['pushed_at'][:10]} lic={lic} forks={d['forks_count']} lang={d.get('language')}"
            out[s] = d
        else:
            info = f"HTTP {r.status_code}"
    except Exception as e:
        info = f"ERR {e}"
    tag = f"LEDGER({inledger})" if inledger else "NEW"
    print(f"{tag:10} {s:45} {info}")

json.dump({k: {"stargazers_count": v.get("stargazers_count"), "license": (v.get("license") or {}).get("spdx_id"),
               "pushed_at": v.get("pushed_at"), "created_at": v.get("created_at"), "forks_count": v.get("forks_count"),
               "description": v.get("description")} for k, v in out.items()},
          open(r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/2026-12-10-web-meta.json", "w", encoding="utf-8"), indent=1)
print("saved 2026-12-10-web-meta.json")
