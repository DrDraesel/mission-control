import json, time, requests
H = {"User-Agent": "mission-control/1.0", "Accept": "application/vnd.github+json"}
S = "https://api.github.com/search/repositories"

def q(query):
    r = requests.get(S, headers=H, params={"q": query, "sort": "stars", "order": "desc", "per_page": 5}, timeout=30)
    if r.status_code != 200:
        return f"HTTP {r.status_code}"
    d = r.json()
    return d.get("total_count"), [(i["full_name"], i["stargazers_count"]) for i in d.get("items", [])[:5]]

for t in ["topic:subtitle", "topic:advertising-video", "topic:demo-video", "topic:font",
          "topic:social-media-management", "topic:media-assets"]:
    print(t, "->", q(t))
    time.sleep(7)

j = requests.get("https://api.github.com/repos/Comfy-Org/ComfyUI/releases/latest", headers=H, timeout=30).json()
print("\nComfyUI upstream latest:", j.get("tag_name"), j.get("published_at"))
j2 = requests.get("https://api.github.com/repos/Comfy-Org/ComfyUI", headers=H, timeout=30).json()
print("ComfyUI stars:", j2.get("stargazers_count"), "pushed:", j2.get("pushed_at"))
