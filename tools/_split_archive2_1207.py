import re
from pathlib import Path

base = Path(r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references")
arch = base / "query-yield-archive-2026-10a.md"
arch2 = base / "query-yield-archive-2026-10b.md"

def parse(text):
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
    return header, entries

h1, e1 = parse(arch.read_text(encoding="utf-8"))
h2, e2 = parse(arch2.read_text(encoding="utf-8"))
move = e1[:3]
keep = e1[3:]
# append moved to 10b (after its existing entries)
arch2.write_text("".join(h2) + "".join(x for e in (e2 + move) for x in e), encoding="utf-8")
arch.write_text("".join(h1) + "".join(x for e in keep for x in e), encoding="utf-8")
print("10a:", arch.stat().st_size, "10b:", arch2.stat().st_size)
