import json, re, os

D = "research/daily/"

def slugs(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    found = re.findall(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)', txt)
    out = []
    for f in found:
        f = f.rstrip(').,*/')
        if f not in out:
            out.append(f)
    return out

new = slugs(f"{D}2026-12-04-curated-projects.md")
old = slugs(f"{D}2026-12-02-curated-projects.md")
added = [s for s in new if s not in old]
removed = [s for s in old if s not in new]
print("CURATED new file:", len(new), "slugs")
print("ADDED:", added)
print("REMOVED:", removed)

led = json.load(open(f"{D}seen-repos.json", encoding="utf-8"))["repos"]
low = {k.lower(): k for k in led}
print("\nADDED not in ledger:")
for s in added:
    print("  ", s, "-> LEDGERED" if s.lower() in low else "ABSENT")
