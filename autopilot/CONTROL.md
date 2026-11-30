# GG Economics autopilot — control panel (Husain edits this; the routine obeys it)

mode: auto               # dry_run = build + queue locally, no publishing | auto = publish via Buffer | paused = do nothing
footage_policy: downloaded_as_is   # Husain's decision 2026-11-15: any YouTube source may be used; always add our narration/data/credit
platforms: [youtube_shorts, instagram_reels, tiktok]   # Buffer Free: 3 channels (all used); TikTok added 17 Nov
publish_time_utc: "23:00"   # main Short (queue/<D>)
posts_per_day: 3            # CEO 21 Nov (GROWTH.md): 3 stays after the launch window. Each Short is a ~1,000-view test; more tests = faster learning
extra_slots_utc: ["14:00", "12:00"]   # CEO 29 Nov: b 17:30→14:00 (slot rotation, CEO.md). Same single-game cost-per-hour format, 48 h+ YouTube views 23-26 Nov: 12:00 c 1,122/1,100/862/1,084 (median 1,092) vs 17:30 b 515/213/1,364/219 (median 367). Judge 6 Dec: b median >= 800.
# 30 Nov: changing a slot hour above? Also change the cron hours in .github/workflows/slot.yml (eng branch), or Instagram posts for the new slot wait up to 6 h for the monitor.
carousel_days: []   # CEO 30 Nov: E4 killed (every delivered carousel reach 0-1); was [Mon, Wed, Fri]
longform_day: Sun           # phase 2: needs the new channel's YouTube API token
focus_this_week: "Weekday mains = single-game cost-per-hour verdicts, test formats Sundays only; Cyber Monday 30 Nov; sale-end deadlines (Fallout 3 30 Nov, Ghost of Tsushima 1 Dec, Hogwarts 7 Dec); The Game Awards 10 Dec (GOTY nominees per hour 8-10 Dec, winner 11 Dec); Steam Winter Sale 17 Dec"   # CEO 29 Nov
launch_window_until: 2026-11-23   # posts_per_day is raised to 3 until this date
skip_dates: []
max_short_seconds: 35
