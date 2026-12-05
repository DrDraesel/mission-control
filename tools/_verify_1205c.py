import json, time
import requests

H = {"Accept": "application/vnd.github+json", "User-Agent": "mc-research"}
REPOS = ["postmill-ai/postmill-app", "Shaitrish/37studio", "lumizone/postsider", "zhw2590582/ArtPlayer", "kaegi/alass", "AustinZ21/cinematic-skills", "BobClawblaw/torqwave"]
out = {}
for r in REPOS:
    resp = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=25)
    if resp.status_code != 200:
        print(r, "HTTP", resp.status_code)
        time.sleep(1.2)
        continue
    d = resp.json()
    rec = {"stars": d["stargazers_count"], "forks": d["forks_count"],
           "license": (d.get("license") or {}).get("spdx_id"),
           "created": d["created_at"][:10], "pushed": d["pushed_at"][:10],
           "lang": d.get("language"), "desc": (d.get("description") or "")[:200]}
    rl = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=25)
    if rl.status_code == 200:
        rd = rl.json()
        rec["release"] = rd.get("tag_name")
        rec["assets"] = [(a["name"], a["size"]) for a in rd.get("assets", [])][:6]
    else:
        rec["release"] = f"HTTP {rl.status_code}"
    out[r] = rec
    print(f"{r}: {rec['stars']}* {rec['license']} {rec['lang']} c={rec['created']} p={rec['pushed']} rel={rec['release']}")
    if rec.get("assets"):
        print("   ", rec["assets"])
    time.sleep(1.2)

p = "research/daily/2026-12-05-repo-meta.json"
prev = json.load(open(p, encoding="utf-8"))
prev.update(out)
json.dump(prev, open(p, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("saved", len(prev))
