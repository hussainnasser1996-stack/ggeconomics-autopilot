#!/usr/bin/env python3
"""pick_music.py <D>  — choose today's music bed and where it starts.
Rotates assets/music/lib (Kevin MacLeod / incompetech.com, CC BY 4.0: credit goes into the caption automatically),
never repeats any of the last 4 posts' tracks, and starts the track at its first big energy rise (the "drop") so the
hook lands on impact, not an intro. Writes queue/D/music.json {file, start, credit}."""
import sys, json, random, glob
from pathlib import Path
import numpy as np, librosa
GN = Path(__file__).resolve().parents[2]; D = sys.argv[1]; Q = GN / "autopilot/queue" / D
lib = sorted(glob.glob(str(GN / "assets/music/lib/*.m4a")))
recent = []
for q in sorted((GN / "autopilot/queue").iterdir(), reverse=True):
    if q.name != D and (q / "music.json").exists(): recent.append(json.load(open(q / "music.json"))["file"])
    if len(recent) >= 4: break
post = json.load(open(Q / "post.json")) if (Q / "post.json").exists() else {}
# 27 Dec (owner: "different music"): every library track was the same epic/rock mood. post.json music_mood = quiz | lounge | retro | story
mood = sorted(glob.glob(str(GN / f"assets/music/lib/{post.get('music_mood') or '_'}/*.m4a")))
lib = mood or lib
if mood:   # a mood has 4-5 tracks: skip the 3 used last IN THIS MOOD
    names = {Path(f).name for f in mood}; recent = []
    for q in sorted((GN / "autopilot/queue").iterdir(), reverse=True):
        if q.name != D and not (q / "dry").exists() and (q / "music.json").exists():
            n = json.load(open(q / "music.json"))["file"]
            if n in names: recent.append(n)
        if len(recent) >= min(3, len(mood) - 1): break
pool = [f for f in lib if Path(f).name not in recent] or lib
fr = json.load(open(Q / "footage_resolved.json")) if (Q / "footage_resolved.json").exists() else {}
is_edit = (Q / "script.json").exists() and json.load(open(Q / "script.json")).get("mode") == "edit"
GAME = bool((post.get("music") == "game" or (is_edit and post.get("music") != "library")) and fr)   # edits default to the game's soundtrack
why = []   # 6 Dec CEO: 6 of 17 posts with music "game" got a library track and nobody saw why; every reason is now kept
# how long the bed must run = the video length (timeline) + tail
tlp = GN / f"studio/public/vo/{json.load(open(Q / 'script.json'))['id']}/timeline.json" if (Q / "script.json").exists() else None
need = (json.load(open(tlp))["duration"] + 3) if tlp and tlp.exists() else 30
win = int(2.0 * 22050 / 512)
def energy(y, sr):
    rms = librosa.feature.rms(y=y, hop_length=512)[0]; t = librosa.frames_to_time(np.arange(len(rms)), sr=sr, hop_length=512)
    e = np.convolve(rms, np.ones(win) / win, mode="same"); _, beats = librosa.beat.beat_track(y=y, sr=sr)
    return t, e, np.diff(e, prepend=e[0]), librosa.frames_to_time(beats, sr=sr)
def sources():
    """game-audio sources, best first: the footage itself (unless it is the silent stills reel), the game's other trailers
    downloaded by resolve_footage, then the game's Steam trailers fetched audio-only (1c/3c were stills reels = silent,
    30/1/5c had too much dialogue in the one trailer that was tried)."""
    sid = str(fr.get("id", ""))
    if not sid.startswith("steamshots:"): yield "footage", GN / f"work/{fr['tag']}.mp4"
    else: why.append("footage is the silent Steam-screenshot reel")
    appid = fr.get("appid")
    if not appid: return
    for p in sorted((GN / "work/mix" / str(appid)).glob("src*.mp4")): yield f"trailer {p.stem}", p
    try:
        import urllib.request
        d = json.loads(urllib.request.urlopen(urllib.request.Request(
            f"https://store.steampowered.com/api/appdetails?appids={appid}&filters=movies&cc=us&l=english",
            headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()).get(str(appid), {})
        bad = ("pegi", "esrb", "dlc", "soundtrack", "(kr)", "(jp)", "(de)", "(fr)", "(es)", "(br)", "(ru)", "(cn)")
        ms = [m for m in ((d.get("data") or {}).get("movies") or []) if m.get("hls_h264") and not any(b in m.get("name", "").lower() for b in bad)]
    except Exception as ex:
        why.append(f"Steam trailer list failed: {ex}"); return
    for m in ms[:4]:
        if f"steam:{m['id']}" != sid: yield f"steam:{m['id']} {m.get('name', '')}", m["hls_h264"]
def try_game():
    """first source with audible sound and a speech-free window of `need` s -> (file, start, label); None if none"""
    import subprocess
    from faster_whisper import WhisperModel
    wm = None; out = str(GN / f"work/{fr['tag']}_music.m4a")
    for n, (label, src) in enumerate(sources()):
        if n >= 6: why.append("stopped after 6 sources"); break
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-t", "300", "-vn", "-c:a", "aac", "-b:a", "192k", out],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=300)
        if r.returncode or not Path(out).exists() or Path(out).stat().st_size < 10000:
            why.append(f"{label}: no audio track"); continue
        y, sr = librosa.load(out, sr=22050, mono=True)
        if len(y) < sr * (need + 1): why.append(f"{label}: audio {len(y) / sr:.0f}s < {need:.0f}s"); continue
        if float(np.sqrt(np.mean(y ** 2))) < 0.005: why.append(f"{label}: near-silent"); continue
        # game audio can contain dialogue/narration: find speech so the bed window avoids it
        wm = wm or WhisperModel("base.en", device="cpu", compute_type="int8")
        segs, _ = wm.transcribe(librosa.resample(y, orig_sr=sr, target_sr=16000), vad_filter=True)
        speech = [(x.start, x.end) for x in segs]
        def overlap(a, b): return sum(max(0, min(b, e2) - max(a, s2)) for s2, e2 in speech)
        t, e, rise, bt = energy(y, sr)
        # candidate starts on beats; must leave `need` seconds; score = energy rise, heavy penalty for speech in the window
        cands = [b for b in bt if b + need <= t[-1]] or [0.0]
        def sc(b):
            k = int(np.searchsorted(t, b)); return float(rise[min(k, len(rise) - 1)] + e[min(k, len(e) - 1)]) - 10 * overlap(b, b + need) / need
        start = max(cands, key=sc); ov = overlap(start, start + need) / need
        if ov > 0.15: why.append(f"{label}: speech in {ov:.0%} of the best window"); continue
        keep = str(GN / f"work/{fr['tag']}_music_{n}.m4a"); Path(out).replace(keep)   # a later source must not overwrite it
        return keep, start, label
    return None
start = None
if GAME:   # the trailer's own score/song (owner's call 16 Nov: reach > monetization; credit it). monitor checks for blocks.
    got = try_game()
    if got: f, start, glabel = got
    else: GAME = False
if not GAME:
    f = random.Random(D).choice(pool)
    if post.get("music") == "game" or is_edit: print("music: game audio unusable, library bed instead:", "; ".join(why) or "no footage record")
    y, sr = librosa.load(f, sr=22050, mono=True, duration=100)
    t, e, rise, bt = energy(y, sr); lim = t < max(10, t[-1] - 40)                # leave >= 40 s of music after the start
if not GAME:
    i = int(np.argmax(np.where(lim & (e > np.percentile(e, 60)), rise, -1)))
    start = float(bt[bt <= t[i]][-1]) if len(bt[bt <= t[i]]) else float(t[i])       # snap to a beat
title = Path(f).stem.replace("_", " ").title()
alabel = (fr.get('label', '') if not GAME or glabel == "footage" else fr.get('label', '').split(' — ')[0] + " trailer")
credit = (f"Music: official trailer audio ({alabel.replace('.mp4', '').replace('_', ' ')}){' · ' + fr['credit'].replace('GAMEPLAY: ', '') if fr.get('credit') else ''}"
          if GAME else f'Music: "{title}" by Kevin MacLeod (incompetech.com), CC BY 4.0')
out = {"file": Path(f).name, "path": str(Path(f).relative_to(GN)), "start": round(max(0.0, start - 0.25), 2), "credit": credit, "game": bool(GAME),
       **({"source": glabel} if GAME else {}), **({"fallback": "; ".join(why) or "no footage record"} if not GAME and (post.get("music") == "game" or is_edit) else {})}
json.dump(out, open(Q / "music.json", "w"), indent=1); print("music:", out)
