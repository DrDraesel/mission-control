"""API-verify key repos for 2026-12-11 (core REST, ~1 req/s)."""
import json
import time

import requests

HEADERS = {
    "User-Agent": "mission-control-research/1.0",
    "Accept": "application/vnd.github+json",
}

REPOS = [
    "QwenLM/Qwen-SVG",
    "vovanphuc/HarmoChrono",
    "TaobaoTmall-AlgorithmProducts/wearact",
    "KevinXu02/aha-3d",
    "kaomei/explainer-video",
    "dyfcalid/code-any-shape",
    "Kruk2/jasna",
    "chanlyccc/VibeFilming",
    "xikhar/terrabanana",
    "social-media-skills/video-to-shorts-skill",
    "social-media-skills/video-editing-skill",
    "AtlasCloudAI/atlas-explainer",
    "OpenClip-App/agent-skills",
    "mfortne/mcp-video-editing",
    "10291124jcjc-dotcom/guiji-wedding-mv",
    "systms-ai/ComfyUI-SYSTMS-Pose",
    "Misakago/langcore-live2d-studio",
    "maobao-ai/banana3-25d-parallax",
    "haskaomni/koma-rig",
]

out = {}
for i, n in enumerate(REPOS):
    if i:
        time.sleep(1.0)
    r = requests.get(f"https://api.github.com/repos/{n}", headers=HEADERS, timeout=30)
    if r.status_code != 200:
        print(f"{n:<52} HTTP {r.status_code}")
        out[n] = {"error": r.status_code}
        continue
    d = r.json()
    rec = {
        "full_name": d["full_name"],
        "stars": d["stargazers_count"],
        "forks": d["forks_count"],
        "license": (d.get("license") or {}).get("spdx_id"),
        "language": d.get("language"),
        "created_at": d["created_at"][:10],
        "pushed_at": d["pushed_at"][:10],
        "archived": d.get("archived"),
        "size_kb": d.get("size"),
        "default_branch": d.get("default_branch"),
        "homepage": d.get("homepage"),
        "description": (d.get("description") or "")[:200],
        "topics": (d.get("topics") or [])[:12],
    }
    out[n] = rec
    print(f"{n:<52} {rec['stars']:>7}* {str(rec['license']):<14} {str(rec['language']):<12} c {rec['created_at']} p {rec['pushed_at']} forks {rec['forks']}")

with open(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\2026-12-11-repo-meta.json", "w", encoding="utf-8") as f:
    json.dump(out, f, indent=1)
print("saved 2026-12-11-repo-meta.json")
