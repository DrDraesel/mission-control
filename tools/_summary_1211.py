"""Summarise today's sweep + new candidates (2026-12-11)."""
import json
from pathlib import Path

D = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily")
raw = json.loads((D / "2026-12-11-github.json").read_text(encoding="utf-8"))
new = json.loads((D / "2026-12-11-new-candidates.json").read_text(encoding="utf-8"))

print("queries:", len(raw["queries"]), "rows:", sum(len(q["items"]) for q in raw["queries"].values()))
per = {}
for it in new:
    for q in it.get("slugs", []):
        per[q] = per.get(q, 0) + 1
print("new total:", len(new))
print("per query:", json.dumps(per, indent=1))
zero = [s for s in raw["queries"] if per.get(s, 0) == 0]
print("queries with 0 new:", len(zero), "of", len(raw["queries"]))
print("zero list:", zero)
