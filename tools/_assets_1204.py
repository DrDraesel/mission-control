import json, requests
H = {"User-Agent": "mission-control/1.0", "Accept": "application/vnd.github+json"}
for r in ["sanskarIN/frametrellis", "lumtekvn/lumreels", "GuanYixuan/pyJianYingDraft", "Ebony-Vinyl/EAC-design-world"]:
    j = requests.get(f"https://api.github.com/repos/{r}/releases/latest", headers=H, timeout=30).json()
    print(f"== {r}: {j.get('tag_name')} {j.get('published_at')}")
    for a in (j.get("assets") or [])[:8]:
        print(f"   {a['name']}  {a['size']/1e6:.1f} MB  dl={a['download_count']}")
for p in ["pyJianYingDraft", "pycapcut", "lumreels"]:
    try:
        j = requests.get(f"https://pypi.org/pypi/{p}/json", timeout=30).json()
        rel = j["releases"]
        print(f"PyPI {p}: {j['info']['version']} | {len(rel)} releases | {j['info'].get('license')} | {j['info'].get('requires_python')}")
        print("   last upload:", max((f["upload_time"] for v in rel.values() for f in v), default="?"))
    except Exception as e:
        print(f"PyPI {p}: ERR {e}")
