import json
from pathlib import Path

p = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\seen-repos.json")
d = json.loads(p.read_text(encoding="utf-8"))
repos = d["repos"]

old = "digitalsamba/claude-code-video-toolkit"
if old in repos:
    repos.pop(old)
    print("removed stale slug")

new = "digitalsamba/agent-video-toolkit"
if new in repos:
    repos[new]["first_seen"] = "2026-11-24"
    repos[new]["stars"] = 2861
    print("fixed", new, repos[new]["first_seen"], repos[new]["stars"])

d["total"] = len(repos)
p.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
print("total:", d["total"])
