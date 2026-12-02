import re, json, sys

# --- trending ---
html = open('research/daily/trending-2026-12-02.html', encoding='utf-8', errors='replace').read()
repos = re.findall(r'<h2 class="h3 lh-condensed">\s*<a href="/([^"/]+/[^"/]+)"', html)
stars = re.findall(r'<span class="d-inline-block float-sm-right">\s*([^<]+)</span>', html)
print("TRENDING", len(repos))
for i, r in enumerate(repos[:30]):
    s = stars[i].strip() if i < len(stars) else '?'
    print(" ", r, "|", s)

# --- curated index diff ---
def slugs(path):
    txt = open(path, encoding='utf-8', errors='replace').read()
    found = re.findall(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)', txt)
    out = []
    for f in found:
        f = f.rstrip(').,*/')
        if f not in out:
            out.append(f)
    return out

new = slugs('research/daily/2026-12-02-curated-projects.md')
old = slugs('research/daily/2026-12-01-curated-projects.md')
print("\nCURATED", len(new), "slugs | added:", [s for s in new if s not in old], "| removed:", [s for s in old if s not in new])
