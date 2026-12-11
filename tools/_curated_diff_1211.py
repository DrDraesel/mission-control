"""Diff curated index + gitnova candidates against the ledger (2026-12-11)."""
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\GAMEPOWER\projects\mission-control")
ledger = json.loads((ROOT / "research/daily/seen-repos.json").read_text(encoding="utf-8"))["repos"]
low = {k.lower() for k in ledger}

# --- curated index (ZanePoe projects.md, cached by web_extract) ---
cache = Path(r"C:\Users\GAMEPOWER\AppData\Local\hermes\cache\web\raw.githubusercontent.com-8ba40173ec.md")
text = cache.read_text(encoding="utf-8", errors="replace")
links = re.findall(r"https://github\.com/([\w.\-]+/[\w.\-]+)", text)
seen = []
for full in links:
    full = re.sub(r"/(blob|tree|issues|releases)/.*$", "", full)
    full = full.strip("/")
    if full.count("/") != 1:
        continue
    if full.lower() in low:
        continue
    if full not in seen:
        seen.append(full)
print(f"curated-index entries={len(set(l.lower() for l in links))} ABSENT-from-ledger:")
for s in seen:
    print("  ", s)
print(f"  ({len(seen)} absent)")

# --- gitnova / web candidates ---
names = [
    "QwenLM/Qwen-SVG", "baidu/Unlimited-SVG", "vovanphuc/HarmoChrono",
    "TaobaoTmall-AlgorithmProducts/wearact", "xikhar/terrabanana", "KevinXu02/aha-3d",
    "10291124jcjc-dotcom/guiji-wedding-mv", "kaomei/explainer-video",
    "dyfcalid/code-any-shape", "tarpetos/mimvox", "sfumato-ai/tela",
    "Forward-Future/scarlet", "Kruk2/jasna", "machina-exm/machinas-ugc-studio",
    "chanlyccc/VibeFilming", "ThinkFlowLab/OpenDirector", "MakeMyClip/editor",
    "Aepzie/cutline", "LudwigKienle/ai-video-production-editor", "Tencent/WeVisCut",
    "Misakago/langcore-live2d-studio", "maobao-ai/banana3-25d-parallax", "haskaomni/koma-rig",
    "DominikScholz/walzer", "systms-ai/ComfyUI-SYSTMS-Pose",
]
print("\ngitnova/web candidates:")
for n in names:
    print(f"  {n:<50} {'LEDGERED' if n.lower() in low else 'ABSENT'}")
