"""Append the 12-04 rotation entry to query-yield-history.md, archiving the oldest entries if over budget."""
import io
import re

REF = r"C:\Users\GAMEPOWER\AppData\Local\hermes\skills\research\mission-control-daily-research\references"
HIST = REF + r"\query-yield-history.md"
ARCH = REF + r"\query-yield-archive-2026-10a.md"

ENTRY = ("- \u2192 **12-04 DONE**: rotation applied per the 12-03 plan \u2014 `svg-animation-topic` + `youtube-automation-topic` parked; "
"**`topic:video-production`** (863 repos) + **`topic:shorts`** (996) in. Sweep **41 queries / 486 rows / 7 raw-new**; "
"**34 of 41 = 0 new (26th proof)**, and the two new topics produced 5 of the 7. `video-production-topic` = 3 new, all usable: "
"**`GuanYixuan/pyJianYingDraft` 5,158\u2605 Apache-2.0** (MEASURED \u2014 see below), `Ebony-Vinyl/EAC-design-world` 2,019\u2605 AGPL "
"(DeepSeek-Harness plugin + standalone local workbench: timeline, Windows gdigrab recording, SAPI/GPT-SoVITS narration, beat-driven speed ramps, H.264 export, needs FFmpeg \u22657), "
"`GML-MMGroup/AdCraft` 1,014\u2605 NOASSERTION (agentic ad platform, Cutia timeline \u2014 licence undeclared, not a clean dependency) + `GuanYixuan/pyCapCut` 797\u2605 no licence. "
"`shorts-topic` = 3 new: `eat-pray-ai/yutu` 743\u2605 Apache (YouTube CLI + MCP, winget package), `artbyjazi/autoclip` 632\u2605 MIT (**NAME COLLISION** with the ledgered 19.9k\u2605 `zhouxiaoka/autoclip`; dormant since 08-01), "
"`alamshafil/auto-shorts` 342\u2605 MIT (dormant 2024). **MEASURED ON BOX: pyJianYingDraft 0.3.1** (PyPI, 19 releases) \u2014 `DraftFolder.create_draft('mc_probe_1204',1080,1920)` ~10 ms, `append_track(TrackSpec(...))` + `add_segment(..., track=ref)`, `save()` <1 ms \u2192 `draft_content.json` 13,331 B + `draft_meta_info.json` 1,440 B, canvas 1080\u00d71920, version 360000, tracks video/text/audio \u00d71, materials audios/speeds/texts/videos. "
"**PITFALLS: `add_track()` is GONE in 0.3.x (use `append_track`); `AudioSegment(<mp4>)` raises `\u97f3\u9891\u7d20\u6750\u4e0d\u5e94\u5305\u542b\u89c6\u9891\u8f68\u9053` \u2014 extract a .wav first.** JianYing/CapCut is NOT installed here, so draft CREATION is proven and draft rendering is not. "
"**THE REAL FIND came from the curated index + `topic` probe, not the sweep:** `lumtekvn/lumreels` 0.3.0 **515\u2605 MIT** (created 11-27, release 12-03 `LumReels-Setup.cmd` 107 dl) \u2014 text+style \u2192 agent-coded HTML/SVG/WebGL scene per shot \u2192 1080\u00d71920 MP4 with music/SFX/VO (local Kokoro EN + VieNeu VI, \u221214 LUFS), 100+ styles, batch 12, **MCP + CLI + REST**, hyperframes 0.9.102 pinned; needs an Anthropic key (or Claude Code) for scene writing. "
"Second: `sanskarIN/frametrellis` 1.6.0 **5\u2605 GPL-3.0** = a real Windows NLE (C++20/Qt6/MLT/FFmpeg; setup 82.6 MB, portable zip 121.1 MB) with SRT/VTT, caption burn-in, EDL, keyframes, Creator 4K presets \u2014 headless only `frametrellis-render --inspect-project` (read-only), so GUI, not a pipeline stage. "
"Curated-index ledger gaps (all API-verified): **whisperX 26,480\u2605 BSD-2**, **librosa 9,529\u2605 ISC**, openverse 945\u2605 MIT (CC media API), react-postprocessing 1,898\u2605 MIT, three.quarks 1,406\u2605 MIT, VideoCaptioner 16,707\u2605 GPL (dormant 09-12), Easel 5,114\u2605 Apache. "
"Rejected: `nihui/h3-ncnn-vulkan` 1,738\u2605 (H3 weights US-excluded, 128\u2013206 GB download), `matlegault/lumae` (macOS-only, proprietary), `serkanstewart/invideo-ai-pro` (star-pattern spam). "
"**SOURCE HEALTH: aifilmhq.com feed AND /new are frozen at 11-16** \u2192 replacement `gitnova.dev` (`/en/c/gen_media`, magnitude cards, 30-min refresh). "
"ComfyUI upstream **v0.47.0 (12-02) vs local 0.25.0 = 22 behind (48th run)**. Ledger 2,460\u2192**2,477 (+17: 7 sweep + 10 web)**. "
"Next (12-05): park both topics; add **`topic:subtitle`** (1,155 repos \u2014 VideoCaptioner 16.7k, youtube-transcript-api 8.7k, ffsubsync 7.98k, SmartSub 6.26k) and **`topic:social-media-management`** (178 \u2014 Easel 5.1k ABSENT, brightbean 2.7k, trypost 1.6k); `topic:advertising-video` measured at **3 repos = dead, never add**.\r\n")

hist = io.open(HIST, encoding="utf-8").read()
arch = io.open(ARCH, encoding="utf-8").read()

# split header (everything before the first entry) and entries
m = re.search(r"^- \u2192 ", hist, re.M)
header, body = hist[:m.start()], hist[m.start():]
entries = re.split(r"(?=^- \u2192 )", body, flags=re.M)
entries = [e for e in entries if e.strip()]

entries.insert(0, ENTRY)
moved = []
while len(header) + sum(len(e) for e in entries) > 98000 and len(entries) > 10:
    moved.append(entries.pop())  # oldest = last

if moved:
    arch = arch.rstrip() + "\r\n\r\n" + "\r\n".join(x.rstrip("\r\n") + "\r" for x in reversed(moved))
    io.open(ARCH, "w", encoding="utf-8", newline="").write(arch)

out = header + "".join(entries)
io.open(HIST, "w", encoding="utf-8", newline="").write(out)
print("history chars:", len(out), "| archived entries:", len(moved))
for x in moved:
    print("  moved:", x[:40])
