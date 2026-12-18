# GG Economics autopilot — control panel (Husain edits this; the routine obeys it)

mode: auto               # dry_run = build + queue locally, no publishing | auto = publish via Buffer | paused = do nothing
footage_policy: downloaded_as_is   # Husain's decision 2026-11-15: any YouTube source may be used; always add our narration/data/credit
platforms: [youtube_shorts, instagram_reels, tiktok]   # Buffer Free: 3 channels (all used); TikTok added 17 Nov
publish_time_utc: "23:00"   # main Short (queue/<D>)
posts_per_day: 3            # CEO 21 Nov (GROWTH.md): 3 stays after the launch window. Each Short is a ~1,000-view test; more tests = faster learning
extra_slots_utc: ["14:00", "12:00"]   # CEO 29 Nov: b 17:30→14:00 (slot rotation, CEO.md). Same single-game cost-per-hour format, 48 h+ YouTube views 23-26 Nov: 12:00 c 1,122/1,100/862/1,084 (median 1,092) vs 17:30 b 515/213/1,364/219 (median 367). Judged 6 Dec: b 14:00 median 205 (30b 326, 1b 133, 2b 166, 3b 687, 4b 205) missed 800, but c 12:00 fell too (median 344) and non-GTA mains to 161 in the same channel-wide drop, so the hour is not the cause; b stays at 14:00 (no evidence for a better hour, and a move needs a slot.yml change).
# 30 Nov: changing a slot hour above? Also change the cron hours in .github/workflows/slot.yml (eng branch), or Instagram posts for the new slot wait up to 6 h for the monitor.
carousel_days: []   # CEO 30 Nov: E4 killed (every delivered carousel reach 0-1); was [Mon, Wed, Fri]
longform_day: Sun           # phase 2: needs the new channel's YouTube API token
focus_this_week: "14-20 Dec: b/c = famous single-game verdicts at $1.60/h or less (BRAIN price ceiling, CEO 13 Dec), Steam sale deals first, deadline line when a countdown ends within 48 h (most Steam deals end 17 Dec 18:00 UTC). Main = GTA VI every day (E9), E11 alternates to 18 Dec; versus partner also <= $1.60/h. Winter Sale starts 17 Dec 18:00 UTC (Steamworks): 16 Dec preview, 17 Dec 23:00 main + 18 Dec b/c = first Winter Sale verdicts. Steam Awards nominees (incl. the Hall of Fame past-GOTY vote) revealed 17 Dec: price them 18-20 Dec. 15 Dec 18:24 UTC: TikTok back, first TikTok = the week's best Short. 18 Dec: E11 ADOPTED (versus main), E12 extended to 21 Dec, E13 (subscriber conversion) starts 19 Dec on b/c (GROWTH.md)."   # CEO 13 Dec
launch_window_until: 2026-11-23   # posts_per_day is raised to 3 until this date
skip_dates: []
max_short_seconds: 35
