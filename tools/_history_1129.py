"""Move the oldest entries (10-27..10-31) from query-yield-history.md to the archive,
then prepend today's 11-29 entry. Keeps the history file under its 100k patch limit."""
from pathlib import Path
import re

HIST = Path(r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references\query-yield-history.md")
ARCH = HIST.with_name("query-yield-archive-2026-10a.md")

text = HIST.read_text(encoding="utf-8")
lines = text.split("\n")
header = []
entries = []
for ln in lines:
    if ln.startswith("- → "):
        entries.append(ln)
    elif not entries:
        header.append(ln)
    # mid-file non-entry lines are dropped only if they are empty separators

old_dates = ("10-27", "10-28", "10-29", "10-30", "10-31")
moved, kept = [], []
for e in entries:
    m = re.match(r"- → \*\*(\d\d-\d\d)", e)
    d = m.group(1) if m else ""
    (moved if d in old_dates else kept).append(e)

print("entries:", len(entries), "moved:", len(moved), "kept:", len(kept))

arch = ARCH.read_text(encoding="utf-8")
arch = arch.rstrip("\r\n") + "\r\n\r\n" + "\r\n".join(moved) + "\r\n"
ARCH.write_text(arch, encoding="utf-8")

NEW = (
    "- → **11-29 DONE**: rotation applied per the 11-28 plan — `thumbnail-topic` parked (iOS name collision) → "
    "**`topic:ffmpeg`** + **`topic:tts`** in; `captions-topic` kept one final run. Sweep **41 queries / 486 rows / 20 raw-new → 9 after spam**; "
    "**33 of 41 = 0 new (22nd proof)**. `tts-topic` (10,683 repos) = **5 new, all famous gaps**: **`bilibili/GPT-SoVITS` 64,311★ MIT** (6,822 forks, few-shot cloning from 1 min; py3.10/3.11 + torch 2.5.1 + CUDA 12.4), "
    "**`mudler/LocalAI` 50,606★ MIT** v5.1.0 (local OpenAI/Anthropic-compatible server; Windows x64 installer **experimental**), **`2noise/ChatTTS` 40,047★ AGPL** (dormant since 04-10), "
    "**`fishaudio/fish-speech` 33,918★** (**Fish Audio Community License 1.0**, not OSI — licence review before client work), **`unslothai/unsloth` 80,482★ Apache** (TTS/audio fine-tuning; Desktop macOS/Linux only) → **KEEP one more run (page 2 unread)**. "
    "`ffmpeg-topic` (21,597 repos) = 2 new, both **players**: `mpv-player/mpv` 38,349★ v0.42.0 (Win10 1607+, libmpv mingw builds) + `bilibili/ijkplayer` 33,231★ GPL (dormant 2024-08) → **PARK (head is players, not automation)**. "
    "`captions-topic` 0 new on 2nd run → park. **THE FIND: `xiaoerofficial021-collab/FlowHMR-Windows` 845★ Apache-2.0** (created 11-09, 81 forks) = **local video→3D mocap desktop app**, v0.3.9 `FlowHMR-Windows.zip` **603.5 MB / 6,575 downloads** + SHA256SUMS + source 47.8 MB; Win10/11 x64, **16 GB RAM min, 6 GB VRAM verified (8 rec.)**, RTX 50 = CUDA 12.8 verified, CPU mode; exports **FBX (FlowHMR/Mixamo/MetaHuman/Maya), VMD, VRMA, NPZ**, camera solve, character retarget (PMX/VRM/Mixamo FBX); **23-tool local MCP** `http://127.0.0.1:60551/mcp` (import_video/select_people/jobs/prepare_camera/export_motion/characters/playback). **NOT RUN** — link measured ~80 KB/s, download aborted at 33 MB; release+README+MCP docs verified only. "
    "**Web lane**: aifilmhq **static at 11-16 (13 days)**; Trending nothing on-mandate; Trendshift video-editing = spam; ZanePoe index **113 entries (was 167, pruned)** → 23 slugs absent, 9 ledgered as EXTRA: **acquisition cluster `soimort/you-get` 56,852★ MIT** (API NOASSERTION; raw LICENSE = MIT, pushed 11-15), **`streamlink/streamlink` 12,011★ BSD-2** (live capture; pushed 11-28), **`nexmoe/VidBee` 11,231★ MIT** v2.5.0 with **Win setup+portable** (download 1000+ sites + on-device speaker-labelled transcripts), `iawia002/lux` 31,861★ MIT (**latest release 2024-05-06 = stale**); web motion/3D: `drawcall/Proton` 2,585★, `franciscop/ola` 1,943★, `jeremyckahn/shifty` 1,658★, `lume/lume` 1,625★; `HunyuanVideo-I2V` 1,858★ (dormant 2026-04). "
    "**SECURITY: crack + fake-star wave** — `DoorCaptainAdapter/opusclip-business` 429★ (**topics `opus-clip-crack-2026`/`premium-free`**, 0 forks/7 KB), `WinnerPantherTally/grabyo-studio-always-on` 415★ (0 forks/7 KB, no licence), `leaf7684/windows-modern-media-player` 1,136★ (0 forks, created+pushed in 2 min) → SPAM tuples extended with `crack`, `opusclip-business`, `grabyo-studio`, `windows-modern-media-player`, `leaf7684`. "
    "**ON MACHINE (3)**: (a) **manimgx INSTALLED** — `~/.local/opt/manimgx-venv` (py3.13.14) + shims `manimgx{,.cmd}`; shim render **2.00 s 1280×720@30 in 0.4 s**, layout clean; (b) **kinocut 2.2.0 re-probe** — new `--profile {default,ui-capture-dark,dark-grade,ui-capture-light}` + `--profile-reason`; `cycling_test.mp4` → **48.3 exit 1** naming desaturation 3.1% + no audio; near-black loop → 22.9 and still fails dark-grade on brightness 18.9/contrast 0.0%; **quirk: `--no-require-audio` still prints 'audio required' in the message**; (c) streamlink **8.6.3** + you-get **0.4.1743** exit 0 via uvx. "
    "**ComfyUI upstream v0.46.0 (11-18) vs local 0.25.0 = 21 behind (43rd run)**; no new open-weights model; nunchaku-lite-ltx-2.5 still 0 likes/0 dl. Releases: **HyperFrames v0.9.106 today** (92,409★), autoclip v1.6.3 (18,441★), Concat v0.2.13 (23,136★), openmotion v0.2.1 (17,450★), kinocut v2.2.0 (290★), manimgx 2,943★. Ledger 2,346→**2,364 (+18: 9 sweep + 9 EXTRA)**. "
    "Next (11-30): park captions+ffmpeg; **keep `tts-topic` one more run**; add **`topic:css-animation`** + **`topic:creative-coding`**; keep fresh-month-movers/fresh-ltx/manim-ecology; **download FlowHMR overnight → SHA256SUMS → example.mp4 → MCP round-trip**; A/B GPT-SoVITS vs edge-tts vs ZONOS3 on 30 s."
)
out = "\n".join(header).rstrip("\n") + "\n\n" + NEW + "\n" + "\n".join(kept) + "\n"
HIST.write_text(out, encoding="utf-8")
print("new history size:", len(out.encode("utf-8")), "archive size:", ARCH.stat().st_size)
