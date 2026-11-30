from pathlib import Path
p = Path(r"C:\Users\GAMEPOWER\projects\mission-control\tools\_seen.py")
t = p.read_text(encoding="utf-8")
old = '    "digitalsamba/claude-code-video-toolkit": 2742,  # 2,742* MIT created 2025-12-09 pushed 11-23:'
new = '    "digitalsamba/agent-video-toolkit": 2861,  # 2,861* MIT (RENAMED 11-30 from claude-code-video-toolkit, 301 -> repo id 1113327297; v0.31.0 11-29; first_seen 2026-11-24 carried) created 2025-12-09 pushed 11-29:'
assert old in t, "old key not found"
t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("patched EXTRA key")
