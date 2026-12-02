import re, os

p = r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\SKILL.md"
txt = open(p, encoding="utf-8").read()
print("current chars:", len(txt))

# split into blocks at lines starting with "- **" or "## "
lines = txt.split("\n")
blocks = []
cur = None
for ln in lines:
    if ln.startswith("- **") or ln.startswith("- `") or ln.startswith("## "):
        if cur is not None:
            blocks.append(cur)
        cur = [ln]
    elif cur is not None:
        cur.append(ln)
    else:
        cur = [ln]
if cur:
    blocks.append(cur)

rows = []
for b in blocks:
    head = b[0][:110]
    size = sum(len(x) + 1 for x in b)
    rows.append((size, head))
rows.sort(reverse=True)
for size, head in rows[:40]:
    print(size, "|", head)
