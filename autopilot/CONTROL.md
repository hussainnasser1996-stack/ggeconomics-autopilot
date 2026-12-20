# GG Economics autopilot — control panel (Husain edits this; the routine obeys it)

mode: auto               # dry_run = build + queue locally, no publishing | auto = publish via Buffer | paused = do nothing
footage_policy: downloaded_as_is   # Husain's decision 2026-11-15: any YouTube source may be used; always add our narration/data/credit
platforms: [youtube_shorts, instagram_reels, tiktok]   # Buffer Free: 3 channels (all used); TikTok added 17 Nov
publish_time_utc: "23:00"   # main Short (queue/<D>)
posts_per_day: 3            # CEO 21 Nov (GROWTH.md): 3 stays after the launch window. Each Short is a ~1,000-view test; more tests = faster learning
extra_slots_utc: ["14:00", "12:00"]   # CEO 29 Nov: b 17:30→14:00 (slot rotation, CEO.md). Same single-game cost-per-hour format, 48 h+ YouTube views 23-26 Nov: 12:00 c 1,122/1,100/862/1,084 (median 1,092) vs 17:30 b 515/213/1,364/219 (median 367). Judged 6 Dec: b 14:00 median 205 (30b 326, 1b 133, 2b 166, 3b 687, 4b 205) missed 800, but c 12:00 fell too (median 344) and non-GTA mains to 161 in the same channel-wide drop, so the hour is not the cause; b stays at 14:00 (no evidence for a better hour, and a move needs a slot.yml change). CEO 20 Dec: 14-17 Dec b median 451 (689/996/213/139) vs c 430 (227/659/125/632), so the 30 Nov-11 Dec gap (217 vs 420) did not repeat; the 18:00 move request is withdrawn. Re-raise only if b < 0.6x c again over 20-26 Dec.
# 30 Nov: changing a slot hour above? Also change the cron hours in .github/workflows/slot.yml (eng branch), or Instagram posts for the new slot wait up to 6 h for the monitor.
carousel_days: []   # CEO 30 Nov: E4 killed (every delivered carousel reach 0-1); was [Mon, Wed, Fri]
longform_day: Sun           # phase 2: needs the new channel's YouTube API token
focus_this_week: "21-27 Dec: main = GTA 6 versus (E11 default) with a Winter Sale partner at or under $1.60/h not used as a partner in 14 days (topics.md list); a single-angle Day-N main only with a NEW number (e.g. HLTB main crosses 60 h). b/c = famous Winter Sale verdicts at or under $1.60/h; every Winter Sale discount ends 4 Jan 18:00 UTC, so no deadline line until 3-4 Jan. 21 Dec: Terraria (promised in 20c comment); E12 closes. 22 Dec: last Steam Awards Hall of Fame nominee not yet priced at sale price (RDR2 or GTA V Enhanced). 23-25 Dec: gift verdict hook 'Gift it for $X. They get Y hours.' (one game per slot, still a single verdict). 26-27 Dec: gift-card verdict ('Got a $20 gift card?' one game under $20). E13 alternates b/c to 31 Dec; every B comment names a game already reserved in topics.md for the next day."   # CEO 20 Dec
launch_window_until: 2026-11-23   # posts_per_day is raised to 3 until this date
skip_dates: []
max_short_seconds: 35
