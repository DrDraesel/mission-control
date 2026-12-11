"""Probe Qwen-SVG contents/licence + HarmoChrono licence files + PyPI (2026-12-11)."""
import json

import requests

H = {"User-Agent": "mission-control-research/1.0", "Accept": "application/vnd.github+json"}

r = requests.get("https://api.github.com/repos/QwenLM/Qwen-SVG/contents", headers=H, timeout=30)
print("Qwen-SVG contents:", r.status_code)
if r.status_code == 200:
    for it in r.json():
        print(f"  {it['type']:<5} {it['name']:<40} {it.get('size')}")
else:
    print(r.text[:200])

for name, url in [
    ("HarmoChrono LICENSE", "https://raw.githubusercontent.com/vovanphuc/HarmoChrono/main/LICENSE"),
    ("HarmoChrono WEIGHTS_LICENSE", "https://raw.githubusercontent.com/vovanphuc/HarmoChrono/main/WEIGHTS_LICENSE.md"),
    ("Qwen-SVG LICENSE", "https://raw.githubusercontent.com/QwenLM/Qwen-SVG/main/LICENSE"),
]:
    try:
        rr = requests.get(url, timeout=30)
        head = rr.text[:300].replace("\n", " ") if rr.status_code == 200 else rr.text[:100]
        print(f"\n{name}: HTTP {rr.status_code} ({len(rr.text)} chars) :: {head}")
    except Exception as e:
        print(f"\n{name}: ERR {e}")

for pkg in ["harmochrono", "explainer-video"]:
    rr = requests.get(f"https://pypi.org/pypi/{pkg}/json", timeout=30)
    if rr.status_code == 200:
        d = rr.json()["info"]
        print(f"\nPyPI {pkg}: {d['version']} | {d.get('license')} | releases={len(rr.json()['releases'])} | {d.get('summary')}")
    else:
        print(f"\nPyPI {pkg}: HTTP {rr.status_code}")
