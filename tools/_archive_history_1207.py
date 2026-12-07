import re, io
from pathlib import Path

base = Path(r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references")
main = base / "query-yield-history.md"
arch = base / "query-yield-archive-2026-10a.md"

text = main.read_text(encoding="utf-8")
lines = text.splitlines(keepends=True)
header = []
entries = []  # (date_key, block_text)
cur = None
for ln in lines:
    if ln.startswith("- → "):
        if cur is not None:
            entries.append(cur)
        m = re.match(r"- → \*\*(\d{2}-\d{2})", ln)
        cur = [m.group(1) if m else "??", ln]
    else:
        if cur is None:
            header.append(ln)
        else:
            cur[1] += ln
if cur is not None:
    entries.append(cur)

print("entries:", len(entries))
for d, b in entries:
    print(d, len(b))

# move entries dated 11-01..11-09 (oldest mined runs) to archive
move_keys = {"11-01", "11-02", "11-03", "11-04", "11-05", "11-06", "11-07", "11-08", "11-09"}
move = [e for e in entries if e[0] in move_keys]
keep = [e for e in entries if e[0] not in move_keys]
print("moving", len(move), "keeping", len(keep), "bytes moved", sum(len(b) for _, b in move))

arch_text = arch.read_text(encoding="utf-8")
if not arch_text.endswith("\n"):
    arch_text += "\r\n" if "\r" in arch_text else "\n"
arch_text += "".join(b for _, b in move)
arch.write_text(arch_text, encoding="utf-8")

main.write_text("".join(header) + "".join(b for _, b in keep), encoding="utf-8")
print("main bytes", main.stat().st_size, "archive bytes", arch.stat().st_size)
