import json, sys, time
import requests

REPOS = [
    "michaelrubloff/splat-walkthrough",
    "baidu/Unlimited-SVG",
    "sfumato-ai/tela",
    "tarpetos/mimvox",
    "iart-ai/motion-skills",
    "AtlasCloudAI/atlas-explainer",
    "mfortne/mcp-video-editing",
    "OpenClip-App/agent-skills",
    "social-media-skills/video-to-shorts-skill",
    "EL4CTEO/blender-skills",
]

H = {"Accept": "application/vnd.github+json", "User-Agent": "mc-research"}
out = {}
for r in REPOS:
    try:
        resp = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=25)
        if resp.status_code != 200:
            out[r] = {"status": resp.status_code, "msg": resp.text[:120]}
            print(f"{r}: HTTP {resp.status_code}")
            time.sleep(1.2)
            continue
        d = resp.json()
        rec = {
            "status": 200,
            "stars": d.get("stargazers_count"),
            "forks": d.get("forks_count"),
            "license": (d.get("license") or {}).get("spdx_id"),
            "created": (d.get("created_at") or "")[:10],
            "pushed": (d.get("pushed_at") or "")[:10],
            "lang": d.get("language"),
            "desc": (d.get("description") or "")[:220],
            "topics": d.get("topics", [])[:12],
            "archived": d.get("archived"),
            "homepage": d.get("homepage"),
        }
        try:
            rl = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=25)
            if rl.status_code == 200:
                rd = rl.json()
                rec["latest_release"] = rd.get("tag_name")
                rec["release_date"] = (rd.get("published_at") or "")[:10]
                rec["assets"] = [(a.get("name"), a.get("size")) for a in rd.get("assets", [])][:8]
            else:
                rec["latest_release"] = f"HTTP {rl.status_code}"
        except Exception as e:
            rec["latest_release"] = f"err {e}"
        out[r] = rec
        print(f"{r}: {rec['stars']}* {rec['license']} {rec['lang']} c={rec['created']} p={rec['pushed']} rel={rec['latest_release']}")
        if rec.get("assets"):
            print("    assets:", rec["assets"])
    except Exception as e:
        out[r] = {"status": "err", "msg": str(e)}
        print(f"{r}: ERR {e}")
    time.sleep(1.2)

json.dump(out, open("research/daily/2026-12-05-repo-meta.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("saved")
