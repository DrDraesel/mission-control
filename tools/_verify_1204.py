import json, time, requests

REPOS = [
    "lumtekvn/lumreels",
    "sanskarIN/frametrellis",
    "hyyyyyyz/dramai",
    "librosa/librosa",
    "m-bain/whisperX",
    "pmndrs/react-postprocessing",
    "Alchemist0823/three.quarks",
    "WordPress/openverse",
    "GuanYixuan/pyJianYingDraft",
    "social-media-skills/skills",
    "nihui/h3-ncnn-vulkan",
]
H = {"User-Agent": "mission-control/1.0", "Accept": "application/vnd.github+json"}
out = {}
for r in REPOS:
    try:
        j = requests.get(f"https://api.github.com/repos/{r}", headers=H, timeout=30).json()
        out[r] = {
            "stars": j.get("stargazers_count"), "forks": j.get("forks_count"),
            "license": (j.get("license") or {}).get("spdx_id"),
            "created": (j.get("created_at") or "")[:10], "pushed": (j.get("pushed_at") or "")[:10],
            "archived": j.get("archived"), "lang": j.get("language"),
            "desc": (j.get("description") or "")[:160], "homepage": j.get("homepage"),
            "open_issues": j.get("open_issues_count"),
        }
        print(r, "|", out[r]["stars"], "|", out[r]["license"], "|", out[r]["created"], "->", out[r]["pushed"], "|", out[r]["lang"])
    except Exception as e:
        print("ERR", r, e)
    time.sleep(1.2)
json.dump(out, open("research/daily/2026-12-04-repo-meta.json", "w", encoding="utf-8"), indent=1)
