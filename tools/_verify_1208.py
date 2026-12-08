import requests, json, time
H = {"Accept": "application/vnd.github+json", "User-Agent": "hermes-research"}
REPOS = [
    "shengshu-ai/Vidu-S3",
    "tnfe/FFCreator",
    "Arekejoker/sprite-turntable",
    "machina-exm/machinas-ugc-studio",
    "chingswy/unrender",
    "DominikScholz/walzer",
    "luminalmvm/Lumit",
    "hollowaykeanho/Upscaler",
    "Minireel/HGhub",
    "Forward-Future/scarlet",
    "Anil-matcha/AI-Youtube-Shorts-Generator",
    "mutonby/openshorts",
]
out = {}
for i, r in enumerate(REPOS):
    if i:
        time.sleep(1.2)
    try:
        j = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=25).json()
        if "message" in j:
            print(f"{r}: {j['message']}")
            out[r] = {"error": j["message"]}
            continue
        out[r] = {"full_name": j.get("full_name"), "stars": j.get("stargazers_count"),
                  "license": (j.get("license") or {}).get("spdx_id"),
                  "created": j.get("created_at"), "pushed": j.get("pushed_at"),
                  "forks": j.get("forks_count"), "language": j.get("language"),
                  "archived": j.get("archived"),
                  "desc": (j.get("description") or "")[:220]}
        print(f"{r}: {out[r]['stars']}* [{out[r]['license']}] created={out[r]['created'][:10]} pushed={out[r]['pushed'][:10]} forks={out[r]['forks']}")
    except Exception as e:
        print(r, "ERR", e)
json.dump(out, open(r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/2026-12-08-repo-meta.json", "w", encoding="utf-8"), indent=1)
print("DONE", len(out))
