"""Ledger membership check for candidate TOPIC probe finds (2026-12-11)."""
import json
from pathlib import Path

p = Path(r"C:\Users\GAMEPOWER\projects\mission-control\research\daily\seen-repos.json")
d = json.loads(p.read_text(encoding="utf-8"))
repos = d["repos"]

names = [
    "mesh-avatar-studio", "langcore-live2d", "reelmimic", "stykanimate", "slate",
    "spine-animation-ai", "rigby2d", "creator-generalist", "puppetloom", "frameweaver",
    "liquid-logo", "motion-design-skills", "motionboard", "logo-intro", "3d-logo-skill",
    "motion-skill", "logo-to-ai-loading-icon", "pixel2motion",
    "huashu-design", "antvis/infographic", "live-panel-skill", "article2media",
    "ip-diagram-creator", "reimagine-it", "skillstead",
    "real-esrgan", "gfpgan", "waifu2x", "anime4k", "codeformer", "waifu2x-extension",
    "magpie", "basicsr", "paddlegan", "mmagic", "final2x", "inpaint-web",
    "cozyclay", "godot-ndi",
]
for n in names:
    hits = [k for k in repos if n in k.lower()]
    print(f"{n:<24} {'FOUND  ' + ', '.join(hits[:3]) if hits else 'ABSENT'}")
