#!/usr/bin/env python3
"""autopick.py <D>  — choose the B-roll with no human/LLM eyes (cloud build).
Reads work/<tag>/shots.json (from shots.py) for the tag in queue/D/footage_resolved.json, the VO duration from
studio/public/vo/<id>/timeline.json, and writes spec.clips (+ carousel slide backgrounds when bg.at is null).

Rules (what the old LOOK step enforced):
- skip the first 7% and last 12% of the trailer (rating cards, logos, end slates, release-date text)
- skip black / white-flash shots and any shot with a near-black frame (start/mid/end); hook opens on a bright shot
- skip soft (blurry) shots; drop shots with heavy text (edge-dense flat areas)
- dense scan (every ~0.1 s) of each shot: a hidden hard cut ends the shot there (19b, 19 Nov: a GTA VI logo card
  flashed in the last 0.4 s of a "shot"), and big flat neon graphics in the clear middle band reject it (19c: the
  Cyberpunk trailer's giant yellow letters)
- prefer motion + sharpness; spread picks across the trailer; never two neighbouring shots back to back
- avoid shots this source already used in the last 14 days (autopilot/log/used_shots.json)
- clip length 1.2-2.4 s, total >= VO + 2 s"""
import sys, json, math, random, datetime
from pathlib import Path
import numpy as np, cv2
GN = Path(__file__).resolve().parents[2]
D = sys.argv[1]; Q = GN / "autopilot/queue" / D
src = json.load(open(Q / "footage_resolved.json")) if (Q / "footage_resolved.json").exists() else {}; tag = src.get("tag")
COUNT = "--count" in sys.argv   # 23 Nov: resolve_footage ranks trailers by THIS filter (its own rough count said 12
if COUNT:                       # usable for Terraria 1.3, autopick then found 0 and 23c failed twice)
    src = {**src, **json.loads(sys.argv[sys.argv.index("--count") + 1])}; tag = src["tag"]
else:
    script = json.load(open(Q / "script.json"))
    tl = json.load(open(GN / f"studio/public/vo/{script['id']}/timeline.json"))
    need = float(tl.get("duration") or tl["lines"][-1]["end"]) + 2.5
shots = json.load(open(GN / f"work/{tag}/shots.json"))
total = max(s["end"] for s in shots)
used_p = GN / "autopilot/log/used_shots.json"
used = json.load(open(used_p)) if used_p.exists() else {}
cut = (datetime.date.fromisoformat(D[:10]) - datetime.timedelta(days=14)).isoformat()
last_used = {}                                            # shot → most recent day it was used (within 14 days)
for d, lst in used.items():
    if d >= cut and d != D:
        for u in lst: k = (u["src_id"], round(u["start"], 1)); last_used[k] = max(last_used.get(k, ""), d)
recent = set(last_used)

cap = cv2.VideoCapture(str(GN / f"work/{tag}.mp4"))
def frame(t):
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = cap.read(); return f if ok else None
import subprocess, tempfile, os
def ocr_words(f):
    """confident words tesseract reads in the frame (title cards, logos, 'PLAY NOW', rating cards)"""
    g = cv2.cvtColor(cv2.resize(f, (960, 540)), cv2.COLOR_BGR2GRAY)
    n = 0
    small = cv2.resize(g, (480, 270))               # giant stylised words only read at a smaller scale
    for img in (g, 255 - g, small, 255 - small):    # light-on-dark and dark-on-light, two scales
        fd, p = tempfile.mkstemp(suffix=".png"); os.close(fd); cv2.imwrite(p, img)
        try:
            out = subprocess.run(["tesseract", p, "-", "--psm", "11", "tsv"], capture_output=True, text=True, timeout=30).stdout
        except Exception: out = ""
        os.remove(p)
        for row in out.splitlines()[1:]:
            c = row.split("\t")
            if len(c) == 12 and c[11].strip() and float(c[10]) > 70 and sum(ch.isalpha() for ch in c[11]) >= 3: n += 1
    return n
import re
TITLE = {"grand", "theft", "auto", "rockstar", "presents", "playstation", "xbox", "nintendo", "steam", "trailer", "available", "preorder",
         "pre-order", "order", "coming", "rated", "edition", "launch", "wishlist", "pre-load", "preload", "captured"}
TITLE |= {w for w in re.findall(r"[a-z]{5,}", src.get("label", "").lower()) if not w.startswith(("gta", "official"))}
def title_hit(f):
    """the game's own title/logo or a store card in the 9:16 crop (19b, 19 Nov: the GTA VI logo dissolving into the
    hook shot read as 'GRand ... auto' while ocr_words saw nothing confident). Any-confidence token match."""
    h, w = f.shape[:2]; cw = int(h * 9 / 16); x = (w - cw) // 2
    c = f[:, x:x + cw]; g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY)
    # chroma = strongest minus weakest channel: coloured lettering on a bright sky vanishes in grey (21b, 21 Nov: red
    # "ROCKSTAR GAMES presents" over clouds read as nothing in grey, "KSTAR GAMES" in chroma)
    ch = (c.max(2).astype(np.int16) - c.min(2)).clip(0, 255).astype(np.uint8)
    for im, sc in ((g, 540), (g, 270), (ch, 540)):
        fd, p = tempfile.mkstemp(suffix=".png"); os.close(fd); cv2.imwrite(p, cv2.resize(im, (int(cw * sc / h), sc)))
        try: out = subprocess.run(["tesseract", p, "-", "--psm", "11"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=30).stdout.decode(errors="ignore")
        except Exception: out = ""
        os.remove(p)
        toks = set(re.findall(r"[a-z-]{4,}", out.lower()))
        if toks & TITLE or any(len(k) >= 5 and len(w) >= 6 and w.startswith(k[:6]) for k in toks for w in TITLE): return True   # 'playstatic'
        if any(len(k) >= 5 and k in w for k in toks for w in TITLE): return True   # cropped logo: 'kstar' in 'rockstar'

    return False
# the game's own Steam logo.png, SIFT + RANSAC (long-form dry run 6: Slay the Spire 2's painted logo passed every OCR
# rule; logo frames scored 44-69 inliers, gameplay <= 16). Steam sources only (appid from resolve_footage).
import urllib.request
SIFT = cv2.SIFT_create(); BF = cv2.BFMatcher()
def logo_feats(appid):
    if not appid: return []
    try:
        req = urllib.request.Request(f"https://shared.steamstatic.com/store_item_assets/steam/apps/{appid}/logo.png", headers={"User-Agent": "Mozilla/5.0"})
        lg = cv2.imdecode(np.frombuffer(urllib.request.urlopen(req, timeout=20).read(), np.uint8), cv2.IMREAD_UNCHANGED)
    except Exception: return []
    if lg is None or lg.ndim < 3 or lg.shape[2] != 4: return []
    a = lg[..., 3:].astype(np.float32) / 255; rgb = lg[..., :3].astype(np.float32); out = []
    for bg in (0, 255):
        k, d = SIFT.detectAndCompute(cv2.cvtColor((rgb * a + bg * (1 - a)).astype(np.uint8), cv2.COLOR_BGR2GRAY), (lg[..., 3] > 10).astype(np.uint8) * 255)
        if d is not None and len(k) >= 20: out.append((k, d))
    return out
LOGO = logo_feats(src.get("appid"))
def logo_hit(f):
    if not LOGO: return False
    k2, d2 = SIFT.detectAndCompute(cv2.cvtColor(cv2.resize(f, (1280, 720)), cv2.COLOR_BGR2GRAY), None)
    if d2 is None or len(k2) < 8: return False
    for k1, d1 in LOGO:
        good = [m for m, n in (x for x in BF.knnMatch(d1, d2, k=2) if len(x) == 2) if m.distance < 0.75 * n.distance]
        if len(good) < 12: continue
        H, mask = cv2.findHomography(np.float32([k1[m.queryIdx].pt for m in good]), np.float32([k2[m.trainIdx].pt for m in good]), cv2.RANSAC, 6.0)
        if H is None or int(mask.sum()) < 25: continue
        # a real logo lands as a near-similarity (15 Dec, 15b: Village PV3's end logo = singular values 1.36/1.36). Dense
        # dark gameplay texture gave RANSAC 34-119 "inliers" on a DEGENERATE homography that squashes the logo onto a
        # line (singular-value ratio 0.000-0.11), so 9 gameplay shots read as "logo" and every trailer counted 0-1 clean.
        sv = np.linalg.svd(H[:2, :2], compute_uv=False)
        if np.linalg.det(H[:2, :2]) > 0 and sv[1] >= 0.3 * sv[0]: return True
    return False
def textiness(f):
    g = cv2.cvtColor(cv2.resize(f, (480, 270)), cv2.COLOR_BGR2GRAY)
    e = cv2.Canny(g, 120, 240) > 0
    flat = cv2.blur(g.astype(np.float32), (9, 9))
    # text = many sharp edges sitting on an otherwise flat/dark background
    return float((e & (flat < 60)).mean() * 100), float(e.mean() * 100)

def ad_slate(f):
    """console/brand ad card (PlayStation 'FEEL THE TENSION' slates, 18b on 18 Nov): a smooth, bright, coloured gradient.
    Measured: ad cards smooth 68-81 / brightness 160+ / sat 79-95; smooth gameplay is dark (brightness <= 53)."""
    sm = cv2.resize(f, (480, 270)); g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32)
    m = cv2.blur(np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)), (5, 5))
    sat = float(cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)[..., 1].mean())
    return (m < 6).mean() * 100 >= 60 and g.mean() >= 120 and sat >= 60

def centre_band(f):                                      # what the 9:16 crop shows in the band that must stay clear
    h, w = f.shape[:2]; cw = int(h * 9 / 16); x = (w - cw) // 2; return f[int(h * .25):int(h * .72), x:x + cw]
def graphic(f):
    """% of the middle band that is flat, saturated, bright colour = poster typography/logo art, never gameplay.
    Measured 19 Nov: Cyberpunk yellow-letter shots 4.3-30.8, every clean gameplay shot of both trailers 0.0-0.4."""
    sm = cv2.resize(centre_band(f), (160, 141)); hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32)
    grad = cv2.blur(np.hypot(cv2.Sobel(g, cv2.CV_32F, 1, 0), cv2.Sobel(g, cv2.CV_32F, 0, 1)), (5, 5))
    return float(((grad < 5) & (hsv[..., 1] > 150) & (hsv[..., 2] > 150)).mean() * 100)
def hist(f):
    h = cv2.calcHist([cv2.cvtColor(cv2.resize(f, (160, 90)), cv2.COLOR_BGR2HSV)], [0, 1], None, [30, 16], [0, 180, 0, 256])
    return cv2.normalize(h, h).flatten()
FPS = cap.get(cv2.CAP_PROP_FPS) or 30
def scan(a, b):
    """read [a, b] sequentially (~10 samples/s); split it at hard cuts. Returns [(seg_start, seg_end, max graphic score)]"""
    cap.set(cv2.CAP_PROP_POS_MSEC, a * 1000); prev, gmax, seg0, segs = None, 0.0, a, []
    step = max(1, round(FPS / 10)); n = int((b - a) * FPS)
    for i in range(n):
        ok, f = cap.read()
        if not ok: break
        if i % step: continue
        t = a + i / FPS; hh = hist(f)
        hgt, wid = f.shape[:2]; cw = int(hgt * 9 / 16)
        cg = cv2.cvtColor(f[:, (wid - cw) // 2:(wid + cw) // 2], cv2.COLOR_BGR2GRAY)
        if cg.mean() < 20 and cg.std() < 8:   # fade-to-black dip = dark AND flat (23c, 23 Nov: Terraria's dark cave
            # gameplay averages < 20 but has std up to 40; the old dark-only test cut it into 165 slivers -> 0 clean shots)
            segs.append((seg0, t - 0.15, gmax)); seg0, gmax, prev = t + 0.25, 0.0, None   # = a cut (21b, 21 Nov: 0.2 s
            continue                                                                        # black inside a "lit" shot)
        if prev is not None and cv2.compareHist(prev, hh, cv2.HISTCMP_CORREL) < 0.5:
            segs.append((seg0, t - 0.08, gmax)); seg0, gmax = t + 0.25, 0.0   # pad: dissolves span frames
        gmax = max(gmax, graphic(f)); prev = hh
    segs.append((seg0, b, gmax)); return segs

cands = []
# official Steam screenshots (resolve_footage's reel): no rating/end slates to trim and no title cards, so the two text
# heuristics built for trailers are off; their HUD numbers + dark caves read as "text" (23c Terraria: 2 of 14 kept).
# Logo, title-word, ad-card, poster-type and black checks still apply.
STILLS = str(src.get("id", "")).startswith("steamshots:")
# a trailer mix (resolve_footage.mix, 5 Dec) already had each trailer's first 7% / last 12% cut before joining
MIX = str(src.get("id", "")).startswith("steammix:")
# a mix may end with the game's stills reel (24 Dec, FF7 Remake: one trailer): shots from stills_from on get the stills rules
SF = src.get("stills_from") if MIX else None
for s0 in shots:
    STILLS = str(src.get("id", "")).startswith("steamshots:") or (SF is not None and s0["start"] >= SF - 0.3)
    if not (STILLS or MIX) and (s0["start"] < total * 0.07 or s0["end"] > total * 0.88): continue
    if s0["dur"] < 1.35 or not ((18 if STILLS else 28) <= s0["bright"] <= 225) or s0["sharp"] < 120: continue
    # grey logo slates / frozen holds. Not for stills (3 Dec: Silent Hill 2's fog stills are sat 17-18 and the reel's slow
    # Ken Burns push measures motion 2.4-3.0, so 12-03c's 10 official screenshots counted 0 and the build failed twice;
    # logo/title/ad-card/poster checks below still catch slates)
    if not STILLS and (s0["sat"] < 22 or s0["motion"] < 3): continue
    segs = scan(s0["start"] + 0.1, s0["end"] - 0.05)
    for k, (a, b, gmax) in enumerate(segs):                # each piece between hidden cuts is judged on its own
        s = {**s0, "start": round(a - 0.12, 2), "end": round(b + 0.05, 2), "dur": round(b - a + 0.17, 2)}   # clip starts at start+0.12 = a
        if len(segs) > 1: s["id"] = round(s0["id"] + k / 100, 2)   # sub-shot id stays next to its parent
        if s["dur"] < 1.35 or gmax >= 2.5: continue        # too short / poster typography or logo art in the clear middle
        key = (src["id"], round(s["start"], 1))
        mid = frame((s["start"] + s["end"]) / 2)
        if mid is None: continue
        t_dark, t_all = textiness(mid)
        if t_dark > 2.2 and not STILLS: continue                  # title/rating card: white type on black
        ends = [fr for fr in (mid, frame(s["start"] + 0.15), frame(s["end"] - 0.15)) if fr is not None]
        lum = [float(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).mean()) for fr in ends]
        if min(lum) < 14: continue                 # truly black moments never
        if any(ad_slate(fr) for fr in ends): continue      # brand/console ad cards inside "gameplay" files
        if not STILLS and any(ocr_words(fr) >= 2 for fr in ends): continue
        fs = [fr for fr in (frame(t) for t in np.arange(s["start"] + 0.12, s["end"] - 0.05, 0.4)) if fr is not None]
        if any(title_hit(fr) or logo_hit(fr) for fr in fs): continue
        score = (s["motion"] + 2) * math.log10(s["sharp"] + 10) * (0.7 + min(s["sat"], 140) / 200)
        cands.append({**s, "score": score, "lum": min(lum), "used": last_used.get(key, "")})
# near-black moments read as a dead frame on a phone (17c, 16 Nov): drop shots with a frame under 38 brightness, but a
# dark game (Elden Ring) may have few bright shots, so keep at least the 10 brightest rather than failing the build
lit = [c for c in cands if c["lum"] >= 38]
cands = lit if len(lit) >= 10 else sorted(cands, key=lambda c: -c["lum"])[: max(10, len(lit))]
fresh = [c for c in cands if not c["used"]]
# fresh shots first; if the trailer is running dry (several posts a day on one game), add back the shots used longest ago
cands = fresh if len(fresh) >= 10 else fresh + sorted([c for c in cands if c["used"]], key=lambda c: c["used"])[: max(0, 14 - len(fresh))]
if COUNT: print(f"CLEAN {len(cands)}"); sys.exit(0)
if len(cands) < 6: sys.exit(f"autopick: only {len(cands)} clean shots in this trailer (need 6+)")
if not cands: sys.exit("autopick: no usable shots")

rng = random.Random(D)
cands.sort(key=lambda s: -s["score"])
pool = cands[: max(14, int(len(cands) * 0.7))]
picked, t = [], 0.0
regions = 8
by_region = [[s for s in pool if int(s["start"] / total * regions) == r] for r in range(regions)]
order = []
while any(by_region):
    for r in rng.sample(range(regions), regions):
        if by_region[r]: order.append(by_region[r].pop(0))
order += [s for s in cands if s not in pool]             # then every other clean shot before any reuse
_pace = json.load(open(Q / "spec.json"))["spec"].get("pace")   # 27 Dec: seconds per shot, set per format (story slower, quiz faster)
CAP = (min(3.4, max(1.4, float(_pace))) if _pace else 2.2) if len(cands) >= 8 else 3.4   # thin trailer (21b, 21 Nov: 6 clean shots): longer clips beat replaying one
for s in order:                          # explosion 3x, which reads as a glitch
    if t >= need: break
    a = s["start"] + 0.12; dur = round(min(CAP, s["end"] - 0.08 - a, max(1.2, need - t)), 2)
    if dur < 1.2: continue
    picked.append({"src": tag, "from": round(a, 2), "dur": dur, "shot": s["id"]}); t += dur
for s in sorted(cands, key=lambda s: -s["dur"]):          # long shots: use their second half too
    if t >= need: break
    if s["dur"] >= 3.2 and any(p["shot"] == s["id"] for p in picked):
        a = s["start"] + s["dur"] / 2 + 0.1; dur = round(min(2.0, s["end"] - 0.08 - a), 2)
        if dur >= 1.2: picked.append({"src": tag, "from": round(a, 2), "dur": dur, "shot": s["id"]}); t += dur
firsts = list(picked)
while t < need and picked:                                # still short: reuse the LEAST-used shot (the old index formula
    n_used = {}                                           # replayed 21b's explosion 4x), shifted 0.3 s, kept inside it
    for p in picked: n_used[p["shot"]] = n_used.get(p["shot"], 0) + 1
    s = dict(min(firsts, key=lambda c: (n_used[c["shot"]], -c["dur"])))
    s["from"] = round(s["from"] + 0.3, 2); s["dur"] = max(1.2, s["dur"] - 0.3)
    sh = next((c for c in cands if c["id"] == s["shot"]), None)
    if sh and s["from"] + s["dur"] > sh["end"] - 0.08:     # never run past the shot into a fade/cut
        s["from"] = round(max(sh["start"] + 0.12, sh["end"] - 0.08 - s["dur"]), 2)
        s["dur"] = round(min(s["dur"], sh["end"] - 0.08 - s["from"]), 2)
    picked.append(s); t += s["dur"]
# hook first: the single highest-scoring shot opens the video
info = {x["id"]: x for x in cands}
bright = [c for c in picked if info.get(c["shot"], {}).get("lum", 0) >= 60]   # the hook frame must read instantly
def clear(c):
    """27 Dec: 'bright' also let a shot open the video that white smoke swallowed (79% pure white), followed by one a black wing
    covered (77% black). Share of the vertical crop's clear band that is blown out / crushed at the clip's WORST moment;
    good shots measured under 0.3 on both."""
    if "clear" not in c:
        w = b = 0.0
        for i in range(7):
            f = frame(c["from"] + 0.05 + max(0.1, c["dur"] - 0.15) * i / 6)
            if f is None: continue
            h, wd = f.shape[:2]; half = int(h * 9 / 32); m = f[int(h * .3):int(h * .65), max(0, wd // 2 - half):wd // 2 + half]
            w = max(w, float((m.min(2) >= 240).mean())); b = max(b, float((m.max(2) <= 24).mean()))
        c["clear"] = w <= 0.35 and b <= 0.45
    return c["clear"]
score = lambda c: info[c["shot"]]["score"] if c["shot"] in info else 0
best = max([c for c in bright if clear(c)] or [c for c in picked if clear(c)] or bright or picked, key=score)
picked.remove(best); picked.insert(0, best)
for i in range(1, len(picked) - 1):                       # no neighbouring shot ids back to back
    if abs(picked[i]["shot"] - picked[i - 1]["shot"]) <= 1:
        j = next((k for k in range(i + 1, len(picked)) if abs(picked[k]["shot"] - picked[i - 1]["shot"]) > 1), None)
        if j: picked[i], picked[j] = picked[j], picked[i]
if len(picked) > 2 and not clear(picked[1]):              # the second shot is still inside the first 3 seconds
    j = next((k for k in range(2, len(picked)) if clear(picked[k]) and abs(picked[k]["shot"] - picked[0]["shot"]) > 1), None)
    if j: picked[1], picked[j] = picked[j], picked[1]
print("opening shots clear:", [clear(c) for c in picked[:2]])
for c in picked: c.pop("clear", None)

sp = json.load(open(Q / "spec.json")); sp["spec"]["clips"] = picked
json.dump(sp, open(Q / "spec.json", "w"), indent=1)
json.dump(picked, open(Q / "clips.json", "w"), indent=1)
# carousel backgrounds
cp = Q / "carousel.json"
if cp.exists():
    c = json.load(open(cp)); bgs = sorted(picked, key=lambda x: -x["dur"])
    for i, sl in enumerate(c.get("slides", [])):
        bg = sl.setdefault("bg", {})
        if bg.get("at") is None: bg["src"] = tag; bg["at"] = round(bgs[i % len(bgs)]["from"] + 0.4, 2)
    json.dump(c, open(cp, "w"), indent=1)
used[D] = [{"src_id": src["id"], "start": round(info[p["shot"]]["start"], 1)} for p in picked]
json.dump(used, open(used_p, "w"), indent=1)
print(f"autopick: {len(picked)} clips, {t:.1f}s for {need:.1f}s needed, from {len(cands)} usable shots")
