# GG Economics autopilot — control panel (Husain edits this; the routine obeys it)

mode: auto               # dry_run = build + queue locally, no publishing | auto = publish via Buffer | paused = do nothing
footage_policy: downloaded_as_is   # Husain's decision 2026-11-15: any YouTube source may be used; always add our narration/data/credit
platforms: [youtube_shorts, instagram_reels, tiktok]   # Buffer Free: 3 channels (all used); TikTok added 17 Nov
publish_time_utc: "23:00"   # main Short (queue/<D>)
posts_per_day: 3            # CEO 21 Nov (GROWTH.md): 3 stays after the launch window. Each Short is a ~1,000-view test; more tests = faster learning
extra_slots_utc: ["14:00", "12:00"]   # CEO 29 Nov: b 17:30→14:00 (slot rotation, CEO.md). Same single-game cost-per-hour format, 48 h+ YouTube views 23-26 Nov: 12:00 c 1,122/1,100/862/1,084 (median 1,092) vs 17:30 b 515/213/1,364/219 (median 367). Judged 6 Dec: b 14:00 median 205 (30b 326, 1b 133, 2b 166, 3b 687, 4b 205) missed 800, but c 12:00 fell too (median 344) and non-GTA mains to 161 in the same channel-wide drop, so the hour is not the cause; b stays at 14:00 (no evidence for a better hour, and a move needs a slot.yml change). CEO 20 Dec: 14-17 Dec b median 451 (689/996/213/139) vs c 430 (227/659/125/632), so the 30 Nov-11 Dec gap (217 vs 420) did not repeat; the 18:00 move request is withdrawn. Re-raise only if b < 0.6x c again over 20-26 Dec. CEO 27 Dec: 20-24 Dec b median 352 vs c 547 = 0.64x, above the line; b stays at 14:00.
# 30 Nov: changing a slot hour above? Also change the cron hours in .github/workflows/slot.yml (eng branch), or Instagram posts for the new slot wait up to 6 h for the monitor.
carousel_days: []   # CEO 30 Nov: E4 killed (every delivered carousel reach 0-1); was [Mon, Wed, Fri]
longform_day: Sun           # phase 2: needs the new channel's YouTube API token
focus_this_week: "28 Dec-11 Jan: E15 FIVE FORMATS (owner, 27 Dec; GROWTH.md): cost, guess, receipt, story, thennow; 3 different ones a day, slots per the E15 table. E14 withdrawn. COST topics already promised or dated: 28 Dec AC Origins; 31 Dec cheapest hour of 2026; 2 Jan Steam Awards Hall of Fame winner; prefer ≤ 20¢/h. Steam sale ends 4 Jan 18:00 UTC: E8 deadline line only on the 3 Jan COST post."   # owner 27 Dec
launch_window_until: 2026-11-23   # posts_per_day is raised to 3 until this date
skip_dates: []
max_short_seconds: 35
