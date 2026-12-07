import re, json, html
h = open('research/daily/gitnova-2026-12-07.html', encoding='utf-8', errors='replace').read()
items = re.findall(r'<li class="pitem[^"]*">\s*<span class="mag-n">([^<]*)</span>.*?href="/en/r/([^"]+)".*?<p class="pdesc">(.*?)</p>\s*<p class="pmeta">(.*?)</p>', h, re.S)
print('cards:', len(items))
d = json.load(open('research/daily/seen-repos.json', encoding='utf-8'))
ks = [k.lower() for k in d['repos']]
new = []
for mag, slug, desc, meta in items:
    desc = html.unescape(re.sub('<[^>]+>', '', desc)).strip()
    meta = re.sub('<[^>]+>', ' | ', meta)
    meta = html.unescape(re.sub(r'\s+', ' ', meta)).strip()
    is_new = slug.lower() not in ks
    if is_new:
        new.append((slug, mag, desc, meta))
print('NEW vs ledger:', len(new))
for slug, mag, desc, meta in new:
    print(f'{mag} | {slug} | {desc[:150]} | {meta[:90]}')
print('--- ALL (TOP 20 by mag) ---')
def f(x):
    try: return float(x)
    except: return 0
for slug, mag, desc, meta in sorted(items, key=lambda x: -f(x[0]))[:20]:
    print(mag, slug, '|', desc[:80])
