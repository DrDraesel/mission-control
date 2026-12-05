import json, time
import requests

REPOS = [
    "mromidev/claude-animated-shorts",
    "img2threejs/img2threejs",
    "Forward-Future/scarlet",
    "Steller-Chen/VideoRSI-code",
    "k2-fsa/OmniVoice",
    "PramaLLC/BEN3",
    "feitangyuan/onetake",
    "artemnovitckii/claude-animation-skills",
    "Moh4696/cinematic-skill",
    "BobClawblaw/torqwave",
    "higurashi-ai/Haru",
]
H = {"Accept": "application/vnd.github+json", "User-Agent": "mc-research"}
out = {}
for r in REPOS:
    try:
        resp = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=25)
        if resp.status_code != 200:
            print(f"{r}: HTTP {resp.status_code}")
            out[r] = {"status": resp.status_code}
            time.sleep(1.2)
            continue
        d = resp.json()
        rec = {
            "status": 200, "stars": d.get("stargazers_count"), "forks": d.get("forks_count"),
            "license": (d.get("license") or {}).get("spdx_id"),
            "created": (d.get("created_at") or "")[:10], "pushed": (d.get("pushed_at") or "")[:10],
            "lang": d.get("language"), "desc": (d.get("description") or "")[:200],
            "archived": d.get("archived"), "homepage": d.get("homepage"),
        }
        try:
            rl = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=25)
            if rl.status_code == 200:
                rd = rl.json()
                rec["latest_release"] = rd.get("tag_name")
                rec["assets"] = [(a.get("name"), a.get("size")) for a in rd.get("assets", [])][:6]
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

p = "research/daily/2026-12-05-repo-meta.json"
prev = json.load(open(p, encoding="utf-8"))
prev.update(out)
json.dump(prev, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("saved", len(prev))
