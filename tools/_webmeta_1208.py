import json, time, requests, re

HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "hermes-research"}
REPOS = [
    "microsoft/FreeHand",
    "andrew-babo/muse4ai",
    "machina-exm/machinas-ugc-studio",
    "VoiceStudio-Labs/VoiceStudio",
    "chingswy/unrender",
    "tarpetos/mimvox",
    "Arekejoker/sprite-turntable",
    "DominikScholz/walzer",
    "shengshu-ai/Vidu-S3",
    "onuncapca1973/patchmind-free-api-for-blender",
]
out = {}
for i, r in enumerate(REPOS):
    if i:
        time.sleep(1.5)
    try:
        j = requests.get(f"https://api.github.com/repos/{r}", headers=HEADERS, timeout=25).json()
        if "message" in j:
            print(f"{r}: {j['message']}", flush=True)
            out[r] = {"error": j["message"]}
            continue
        lic = (j.get("license") or {}).get("spdx_id")
        out[r] = {"full_name": j.get("full_name"), "stars": j.get("stargazers_count"),
                  "license": lic, "created": j.get("created_at"), "pushed": j.get("pushed_at"),
                  "forks": j.get("forks_count"), "lang": j.get("language"),
                  "desc": (j.get("description") or "")[:200], "topics": j.get("topics"),
                  "homepage": j.get("homepage"), "archived": j.get("archived")}
        print(f"{r}: {j.get('stargazers_count')}* [{lic}] created={j.get('created_at')} pushed={j.get('pushed_at')} forks={j.get('forks_count')} lang={j.get('language')}", flush=True)
        print(f"   topics={j.get('topics')}", flush=True)
        print(f"   desc={(j.get('description') or '')[:160]}", flush=True)
    except Exception as e:
        print(f"{r}: ERR {e}", flush=True)

with open("C:/Users/GAMEPOWER/projects/mission-control/research/daily/2026-12-08-webmeta.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("DONE")
