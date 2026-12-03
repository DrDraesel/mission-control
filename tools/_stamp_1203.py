"""Refresh stars for tools API-verified today but absent from today's raw sweep."""
import json
from pathlib import Path

p = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\seen-repos.json")
d = json.loads(p.read_text(encoding="utf-8"))
repos = d["repos"]
updates = {"friction2d/friction": 2148, "dmtrKovalenko/fframes": 4555}
for name, stars in updates.items():
    if name in repos:
        print(f"{name}: {repos[name].get('stars')} -> {stars}")
        repos[name]["stars"] = stars
        repos[name]["stars_verified"] = "2026-12-03"
    else:
        print("MISSING", name)
d["updated"] = "2026-12-03"
d["total"] = len(repos)
p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
print("total", len(repos))
