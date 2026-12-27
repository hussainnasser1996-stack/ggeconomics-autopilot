#!/usr/bin/env python3
"""yt_unschedule.py <queue-name>: a rebuilt post must not leave its OLD video scheduled on YouTube (27 Dec: unbook.py only cleared
Buffer, and yt_upload.py then saw the same title and kept the old file). Takes the unpublished Short off the schedule and renames
it, so the rebuild uploads the new one. Nothing is deleted. Refuses (exit 1) if the Short is already public."""
import sys, json, time
from pathlib import Path
AP = Path(__file__).resolve().parents[1]; b = AP / "queue" / sys.argv[1] / "buffer_ids.json"
vid = (json.load(open(b)).get("direct") or {}).get("youtube_short") if b.exists() else None
if not vid: print(sys.argv[1], "no direct YouTube Short"); sys.exit(0)
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
yt = build("youtube", "v3", credentials=Credentials.from_authorized_user_file(str(AP / "keys/youtube-token.json")), cache_discovery=False)
it = yt.videos().list(part="snippet,status", id=vid).execute()["items"]
if not it: print(vid, "not on YouTube any more"); sys.exit(0)
sn, st = it[0]["snippet"], it[0]["status"]
if st["privacyStatus"] != "private": sys.exit(f"{vid} is already {st['privacyStatus']}: not touching it")
if not sn["title"].startswith("[replaced]"):
    yt.videos().update(part="snippet,status", body={"id": vid, "snippet": {"title": ("[replaced] " + sn["title"])[:100], "categoryId": sn["categoryId"],
        "description": sn.get("description", "")}, "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False}}).execute()
for _ in range(6):      # YouTube showed the old publishAt for a while after the update (first real use, 27 Dec)
    now = yt.videos().list(part="snippet,status", id=vid).execute()["items"][0]
    if not now["status"].get("publishAt"): break
    time.sleep(12)
if now["status"].get("publishAt") or now["status"]["privacyStatus"] != "private": sys.exit(f"{vid} is still scheduled: {now['status']}")
print(vid, "off the schedule, private:", now["snippet"]["title"])
