import requests, json, time
H = {"Accept": "application/vnd.github+json", "User-Agent": "hermes"}
REPOS = ["heygen-com/hyperframes", "jub0t/Concat", "KyaniteLabs/kinocut", "zhouxiaoka/autoclip",
         "Hao0321/Editkin", "OpenMontageInc/OpenMontage", "nexu-io/openmotion", "academa-labs/manimgx",
         "iamajmeena/neonclipping", "Remocn/remocn"]
out = {}
for i, r in enumerate(REPOS):
    if i:
        time.sleep(1.2)
    try:
        j = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=25).json()
        if "message" in j:
            print(f"{r}: {j['message']}")
            out[r] = j["message"]
            continue
        out[r] = {"tag": j.get("tag_name"), "published": j.get("published_at"),
                  "assets": [a["name"] for a in j.get("assets", [])][:6]}
        print(f"{r}: {j.get('tag_name')} {j.get('published_at')} assets={len(j.get('assets', []))}")
        for a in j.get("assets", [])[:4]:
            print("   ", a["name"], a["size"])
    except Exception as e:
        print(r, "ERR", e)
json.dump(out, open(r"C:/Users/GAMEPOWER/projects/mission-control/research/daily/2026-12-08-release-check.json", "w"), indent=1)
print("DONE")
