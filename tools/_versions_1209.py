"""One-shot version check for ledgered tools (2026-12-09)."""
import json
import urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "mc/1.0", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

print("== releases ==")
for r in ["heygen-com/hyperframes", "Comfy-Org/ComfyUI", "Hao0321/Editkin",
          "OpenMontageInc/OpenMontage", "openfilm/openfilm", "jub0t/Concat"]:
    try:
        d = get(f"https://api.github.com/repos/{r}/releases/latest")
        assets = [a["name"] for a in d.get("assets", [])][:4]
        print(f"{r:35s} {d.get('tag_name'):12s} {d.get('published_at','')[:10]} {assets}")
    except Exception as e:
        print(f"{r:35s} ERR {e}")

print("== pypi ==")
for p in ["autoclip", "kinocut", "sculta-3d"]:
    try:
        d = get(f"https://pypi.org/pypi/{p}/json")
        print(f"{p:20s} {d['info']['version']}")
    except Exception as e:
        print(f"{p:20s} ERR {e}")
