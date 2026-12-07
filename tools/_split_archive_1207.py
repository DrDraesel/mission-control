import re
from pathlib import Path

base = Path(r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references")
arch = base / "query-yield-archive-2026-10a.md"
arch2 = base / "query-yield-archive-2026-10b.md"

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

move = entries[:6]
keep = entries[6:]
moved_bytes = sum(len(x) for e in move for x in e)
arch2.write_text("# Query Yield archive — 2026-10 (part b: earliest entries)\r\n\r\n" + "".join(x for e in move for x in e), encoding="utf-8")
arch.write_text("".join(header) + "".join(x for e in keep for x in e), encoding="utf-8")
print("moved entries:", len(move), "bytes:", moved_bytes)
print("10a:", arch.stat().st_size, "10b:", arch2.stat().st_size)
