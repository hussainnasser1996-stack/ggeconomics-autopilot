#!/usr/bin/env python3
"""yt_after.py — after Buffer publishes a Short (called by monitor.py): file it into its series playlist and post the
engagement question as the channel's first comment. Idempotent via autopilot/log/yt_done.json. Verifies via the API."""
import json, re, sys, os, urllib.request
from pathlib import Path
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
AP = Path(__file__).resolve().parents[1]; cfg = json.load(open(AP / "config.json"))
done_p = AP / "log/yt_done.json"; done = json.load(open(done_p)) if done_p.exists() else {}
yt = build("youtube", "v3", credentials=Credentials.from_authorized_user_file(str(AP / "keys/youtube-token.json")), cache_discovery=False)
PL = cfg["youtube_playlists"]
def series(q):
    p = json.load(open(q / "post.json")); s = p.get("series")
    if s in PL: return s
    tag = json.load(open(q / "spec.json"))["spec"].get("tag", "").upper(); title = p["title"].upper()
    if "COST PER HOUR" in tag or "/HR" in title or "PER HOUR" in title: return "cost_per_hour"
    if "TOP 5" in tag or "TOP 5" in title: return "top5"
    if "RUMOUR" in tag or "RUMOR" in title or "REAL OR" in title: return "real_or_rumour"
    if "SCOREBOARD" in tag: return "scoreboard"
    if "GTA" in tag or "GTA" in title: return "gta6"
    return "news"
def music_of(q):                              # "game" (trailer soundtrack) | "library" (CC-BY track) | "none"
    if (q / "music.json").exists(): return "game" if json.load(open(q / "music.json")).get("game") else "library"
    return "none"
for k, r in done.items():                     # backfill records written before music was tracked
    if r.get("music") not in ("game", "library", "none") and (AP / "queue" / k).exists(): r["music"] = music_of(AP / "queue" / k)
out = []; items = json.load(sys.stdin)        # [{"queue": name, "link": url, "due": iso}] from monitor.py
for item in items:
    q = AP / "queue" / item["queue"]; m = re.search(r"(?:shorts/|v=|youtu\.be/)([\w-]{11})", item["link"] or "")
    if not m or item["queue"] in done: continue
    vid = m.group(1); s = series(q); rec = {"video": vid, "series": s}
    try:
        have = {i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=PL[s], maxResults=50).execute().get("items", [])}
        if vid not in have: yt.playlistItems().insert(part="snippet", body={"snippet": {"playlistId": PL[s], "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
        rec["playlist"] = "ok"
    except Exception as e: rec["playlist"] = f"error: {e}"[:200]
    try:   # copyright blocks show up as regionRestriction: record them so the CEO can judge the music policy on data
        cd = yt.videos().list(part="contentDetails,status", id=vid).execute()["items"][0]
        rr = cd["contentDetails"].get("regionRestriction") or {}
        rec["blocked_in"] = len(rr.get("blocked", [])); rec["allowed_only"] = len(rr.get("allowed", [])) if rr.get("allowed") else None
        rec["music"] = music_of(q)
    except Exception as e: rec["blocked_in"] = f"error: {e}"[:120]
    loc = json.load(open(q / "post.json")).get("localized") or {}
    if loc:                                   # titles/descriptions in other languages: found by + shown to non-English viewers
        try:
            v = yt.videos().list(part="snippet,localizations", id=vid).execute()["items"][0]
            sn = v["snippet"]; sn["defaultLanguage"] = "en"
            L = v.get("localizations", {}) | {k: {"title": x["title"][:100], "description": (x.get("description") or sn["description"])[:4900]}
                                             for k, x in loc.items() if x.get("title")}
            yt.videos().update(part="snippet,localizations", body={"id": vid, "snippet": {k: sn[k] for k in
                ("title", "description", "categoryId", "tags", "defaultLanguage") if k in sn}, "localizations": L}).execute()
            rec["localized"] = sorted(L)
        except Exception as e: rec["localized"] = f"error: {e}"[:200]
    cap = json.load(open(q / "post.json"))["caption"]
    question = next((l.strip() for l in cap.splitlines() if l.strip().endswith("?")), None)
    if question and cfg.get("youtube_comment_enabled"):   # needs the youtube.force-ssl scope (token lacks it); question stays in the caption
        try:
            yt.commentThreads().insert(part="snippet", body={"snippet": {"videoId": vid, "topLevelComment": {"snippet": {"textOriginal": question + " 👇"}}}}).execute()
            rec["comment"] = "ok"
        except Exception as e: rec["comment"] = f"error: {e}"[:200]
    done[item["queue"]] = rec; out.append(f"{item['queue']}: {rec}")
json.dump(done, open(done_p, "w"), indent=1); print("\n".join(out) or "yt_after: nothing new")
# 6 Dec CEO request 3: 5b (Cyberpunk) had 4 views 10 h after its slot. For a Short under 20 views 6-48 h after its slot, read
# what YouTube says about it (processing, privacy, region blocks, rejection) so "stuck/restricted" is told apart from
# "not recommended". One videos.list call (1 quota unit) per monitor run. monitor.py puts the VISIBILITY lines in delivery.md.
import datetime
now = datetime.datetime.now(datetime.timezone.utc); chk = {}
for item in items:
    m = re.search(r"(?:shorts/|v=|youtu\.be/)([\w-]{11})", item.get("link") or "")
    try: due = datetime.datetime.fromisoformat(str(item.get("due", "")).replace("Z", "+00:00"))
    except ValueError: continue
    if m and datetime.timedelta(hours=6) <= now - due <= datetime.timedelta(hours=48): chk[m.group(1)] = (item["queue"], now - due)
if chk:
    try:
        for v in yt.videos().list(part="statistics,status,contentDetails", id=",".join(list(chk)[:50])).execute().get("items", []):
            views = int(v.get("statistics", {}).get("viewCount", 0))
            if views >= 20: continue
            st = v.get("status", {}); rr = v.get("contentDetails", {}).get("regionRestriction") or {}
            q, age = chk[v["id"]]
            odd = [f"{k}={st[k]}" for k, ok in (("uploadStatus", "processed"), ("privacyStatus", "public")) if st.get(k) != ok]
            odd += [f"{k}={st[k]}" for k in ("rejectionReason", "failureReason") if st.get(k)]
            if st.get("madeForKids"): odd.append("madeForKids=true")
            if rr.get("blocked"): odd.append(f"blocked in {len(rr['blocked'])} regions")
            if rr.get("allowed"): odd.append(f"allowed only in {len(rr['allowed'])} regions")
            print(f"VISIBILITY {q}: {views} views {age.total_seconds() / 3600:.0f} h after slot · upload {st.get('uploadStatus')} · "
                  f"privacy {st.get('privacyStatus')} · regionRestriction {'none' if not rr else 'yes'} · "
                  + (("RESTRICTED/STUCK: " + ", ".join(odd)) if odd else "status normal = not being recommended"))
    except Exception as e: print(f"VISIBILITY check failed: {e}"[:200])
