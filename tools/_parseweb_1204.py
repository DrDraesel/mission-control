import re

D = "research/daily/"
TODAY = "2026-12-04"
html = open(f"{D}trending-{TODAY}.html", encoding="utf-8", errors="replace").read()

# split by h2 blocks
blocks = re.split(r'<h2 class="h3 lh-condensed">', html)[1:]
print("TRENDING blocks:", len(blocks))
for b in blocks[:30]:
    name = re.search(r'href="/([^"]+/[^"]+)"', b)
    desc = re.search(r'<p class="col-9[^"]*">\s*(.*?)\s*</p>', b, re.S)
    stars = re.search(r'([\d,]+)\s*</span>', b)
    print(" ", name.group(1) if name else "?", "|", (stars.group(1) if stars else "?"), "|",
          (re.sub(r'<[^>]+>', '', desc.group(1))[:90] if desc else ""))

# trendshift
ts = open(f"{D}trendshift-{TODAY}.html", encoding="utf-8", errors="replace").read()
slugs = re.findall(r'github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)', ts)
seen = []
for s in slugs:
    s = s.rstrip('/).,')
    if s not in seen:
        seen.append(s)
print("\nTRENDSHIFT github slugs:", len(seen))
for s in seen[:40]:
    print(" ", s)
