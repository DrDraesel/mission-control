"""Measure pyJianYingDraft: build a CapCut/JianYing draft folder from Python on Windows."""
import json
import os
import time
import pyJianYingDraft as draft

OUT = r"C:\Users\GAMEPOWER\AppData\Local\hermes\cache\scratch\jyd-drafts"
os.makedirs(OUT, exist_ok=True)
fold = draft.DraftFolder(OUT)

t0 = time.time()
script = fold.create_draft("mc_probe_1204", 1080, 1920, allow_replace=True)
create_ms = (time.time() - t0) * 1000

vtrack = script.append_track(draft.TrackSpec(draft.TrackType.video))
ttrack = script.append_track(draft.TrackSpec(draft.TrackType.text))
atrack = script.append_track(draft.TrackSpec(draft.TrackType.audio))

clip = r"C:\Users\GAMEPOWER\projects\runtrack\assets\test_run.mp4"
wav = os.path.join(OUT, "probe_audio.wav")
if not os.path.exists(wav):
    import subprocess
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", clip, "-vn", "-ac", "1", "-ar", "48000", wav], check=True)
script.add_segment(
    draft.VideoSegment(clip, draft.trange("0s", "5s"), source_timerange=draft.trange("0s", "5s")),
    track=vtrack,
)
style = draft.TextStyle(size=8, color=(1.0, 1.0, 1.0), align=1)
script.add_segment(
    draft.TextSegment("MC PROBE 1204", draft.trange("0.5s", "3.5s"), style=style),
    track=ttrack,
)
script.add_segment(
    draft.AudioSegment(wav, draft.trange("0s", "5s"), volume=0.35),
    track=atrack,
)

t1 = time.time()
script.save()
save_ms = (time.time() - t1) * 1000

folder = os.path.join(OUT, "mc_probe_1204")
files = sorted(os.listdir(folder))
print("draft folder:", folder)
print("create %.0f ms, save %.0f ms, allow_replace flag ok" % (create_ms, save_ms))
print("files:", files)
for f in files:
    p = os.path.join(folder, f)
    print(f"  {f}: {os.path.getsize(p)} B")

dc = json.load(open(os.path.join(folder, "draft_content.json"), encoding="utf-8"))
print("draft_content.json version:", dc.get("version"), "| canvas:", dc.get("canvas_config"))
print("tracks:", [(t.get("type"), len(t.get("segments", []))) for t in dc.get("tracks", [])])
print("materials:", {k: len(v) for k, v in dc.get("materials", {}).items() if isinstance(v, list) and v})
