import re
from pathlib import Path

base = Path(r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references")
arch = base / "query-yield-archive-2026-10a.md"
text = arch.read_text(encoding="utf-8")
lines = text.splitlines(keepends=True)
header, entries, cur = [], [], None
for ln in lines:
    if ln.startswith("- → "):
        if cur is not None:
            entries.append(cur)
        cur = [ln]
    else:
        if cur is None:
            header.append(ln)
        else:
            cur.append(ln)
if cur is not None:
    entries.append(cur)
print("archive entries:", len(entries))
sizes = [sum(len(x) for x in e) for e in entries]
print("sizes:", sizes)
# keep the newest (last) entries in 10a; move the oldest to 10b until 10a < 90k
total = sum(sizes) + sum(len(h) for h in header)
cut = 0
acc = 0
# entries appear newest-first or oldest-first? print first line of each
for e in entries:
    print(e[0].strip()[:70])
