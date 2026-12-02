import os

p = r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\SKILL.md"
arch = r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references\known-state-archive-2026-12.md"
txt = open(p, encoding="utf-8").read()
before = len(txt)

PREFIXES = [
    "- **`veedstudio/open-edit` 1,779★",
    "- **`0xS4N4TG/kinetograph` 475★",
    "- **`SubtitleEdit` 5.4.0",
    "- **ArtCraft suite (10-12, doubled 10-13)**",
    "- **A 93★ desktop NLE shipped the best headless renderer found all quarter (11-04)**",
    "- **`maskin25/captions.js` npm 1.10.0",
    "- **`kane50613/takumi` 3,189★ MIT/Apache-2.0**",
    "- **`AcademySoftwareFoundation/OpenTimelineIO` 0.18.1",
    "- **`meta/astryx` 0.7.11",
]

archived = []
for pref in PREFIXES:
    i = txt.find(pref)
    if i < 0:
        print("NOT FOUND:", pref[:60])
        continue
    # end = next bullet or section heading after i
    nxt_candidates = [j for j in (txt.find("\n- **", i + 10), txt.find("\n- `", i + 10), txt.find("\n## ", i + 10)) if j > 0]
    j = min(nxt_candidates) if nxt_candidates else len(txt)
    block = txt[i:j].rstrip() + "\n"
    archived.append(block)
    txt = txt[:i] + txt[j + 1:]
    print(f"removed {len(block):5d} chars: {pref[:64]}")

header = """# Known-state archive — bullets moved out of SKILL.md on 2026-12-02

SKILL.md hit the 100,000-char write limit (107,573 chars), which blocks ALL skill_manage patches.
These nine verified bullets (all 2026-11-04 .. 11-11, each independent of the current pipeline) were
moved here verbatim to restore editability. Load this file when you need the older measurements:

"""
open(arch, "w", encoding="utf-8").write(header + "\n".join(archived))
open(p, "w", encoding="utf-8", newline="\n").write(txt)
print("SKILL.md:", before, "->", len(txt))
print("archive:", os.path.getsize(arch), "bytes")
