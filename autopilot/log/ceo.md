# CEO log (newest first; written by the weekly CEO review, autopilot/CEO.md)

## For the owner
- Optional, only you can do these (each unlocks something real; none is needed for daily posting):
  0. ✅ DONE 19 Nov: Buffer's Instagram login refreshed; Instagram Graph token added as the fallback when Buffer fails (publish.py --direct).
  1. ✅ DONE 17 Nov: TikTok @ggeconomics created + connected in Buffer; publish.py books every Short there.
  2. ✅ DONE 17 Nov: YouTube Analytics API enabled; token has `youtube.force-ssl`.
  3. ✅ DONE 19 Nov: Meta app "GG Economics Publisher" + IG token. Trial Reels stay locked until 1,000 followers (API error 2207081).
  5. 🔴 STILL OPEN 21 Nov: TikTok shows 0 plays on every video (public, not secret, checked 21 Nov 09:30 UTC). In the TikTok app as @ggeconomics:
     open any video → is there an "Ineligible for For You feed" / "Not eligible for recommendation" note? Also Settings → Account → Account status.
     If it says unoriginal content: TikTok is treating trailer footage as a re-upload, and the fix is more of OUR graphics per frame there.
     If it says nothing: 10 min/day of normal use on the phone for 2-3 days (watch, like, follow gaming creators).
  6. 🔴 TOP, 3 Dec (brain): the reach drop is now channel-wide (30b/30c 294/389 at 72 h; 1 Dec Shorts 88-226), and the library-music probe (2b, 17 views) rules out the game soundtrack as the cause. Please do the Studio check below; if a Short shows "Limited" or a claim, say which.
     (2 Dec, brain): YouTube reach fell on every slot from 29 Nov (29b 150, 29c 89 at 48 h+, vs 600-1,400 for the same format a week earlier). 2 minutes in YouTube Studio → Content → Shorts: do any of the 29 Nov-1 Dec Shorts show a copyright claim, "Restrictions" or "Limited"? If yes, reply with which ones (the game-soundtrack edits are the suspect). If none, nothing to do.
  7. 🔴 NEW 7 Dec (brain): the last two 14:00 Shorts are near zero on YouTube while the same days' 12:00 and 23:00 Shorts are not: 5b Cyberpunk (vBBgdi5ugtI) 10 views at ~34 h, 6b Dark Souls 3 (4OP-ZecVf8g) 6 views at ~10 h, vs 5c 962 / 6c 171. yt_done.json says both uploaded, playlist ok, not blocked. In YouTube Studio → Content: are those two Public, or stuck Private/Scheduled, or marked "Limited"/claimed? Reply with what you see.
     (8 Dec, brain): 7b Witcher 3 (o14BkxLQY-8) makes it 3 in a row on the 14:00 slot: 23 views at ~10 h vs 589 for 7c two hours earlier. Please check that one too.
     (11 Dec, brain): REACH ALARM, 8 Dec main GTA 6 vs RE Requiem (WNHIcpawJd0): 43 views at ~48 h. Monitor's low-reach check shows no status problem, so please look for a "Limited" label or a claim on that one in Studio.
     (12 Dec, brain): REACH ALARM on 10b The Last of Us 2 (LNX-iHJW9bQ): 47 views after 24 h, Reel only 16. Probably the weak $2.17/h topic, but please glance at it in Studio with the others.
  8. ENGINEERING (8 Dec, brain, not an owner task): move the b slot from 14:00 to 18:00 UTC or later (CONTROL.md extra_slots_utc + .github/workflows/slot.yml cron together). 5b/6b/7b got 13/45/23 YouTube views vs 1,014/187/589 for the 12:00 Shorts uploaded 2 h before them; 5c went out late at 17:19 and reached 1,014. Hypothesis: a second Short within ~2 h of the first is held back. Measure: b-slot 48 h YouTube views for 4 days after the move.
  4. Keymailer, Terminals.io, Steam Curator page, Ubisoft Creators Program → free game keys. See PARTNERSHIPS.md. No milestone reached yet (6 Dec: 17 YouTube subscribers, Instagram 0 followers per Graph API, log/metrics/2026-12-06.json), so nothing new. These need no follower count: signing up early costs nothing.

## Engineering backlog (from the 16 Nov tools scout; the engineering routine works top-down, measures each change)
-2. [FIXED 30 Nov: dedupe guard + duplicates deleted; 29 main IG Reel is live, 18114725642350894] (30 Nov brain) Instagram via the Graph fallback works again from 28 Nov, but: (a) 29 main's instagram_reel failed on the Buffer 429 and got no `direct` retry (queue/2026-11-29/buffer_ids.json), so check the retry path for the 23:00 slot; (b) scoreboard.md's Instagram table shows Celeste, Persona 5 Royal and Mass Effect each posted TWICE on 29 Nov. That looks like a double publish from the fallback/retry. Make the direct publish idempotent (skip if `direct.instagram_reel` is set) and delete the duplicates if they're real.
-1. [FIXED 30 Nov: see the 30 Nov fixes entry] (26 Nov brain, URGENT; 29 Nov CEO: still failing on EVERY post 24-29 Nov, 18 of 18 Reels + 18 TikToks lost; see the 29 Nov review for the exact fix) Instagram + TikTok got nothing since 24 Nov: every post's buffer_ids.json shows `failed: Buffer call failed: HTTP Error 429` for instagram_reel/tiktok_video (24, 24b, 24c, 25, 25b, 25c, plus the 25 carousel). YouTube only went out through the direct API. Fix: on a Buffer 429, retry with backoff and fall back to the IG Graph token (publish.py --direct); make fixer.md/triage count a `failed` entry in buffer_ids.json as an open failure (it reported "no open failures" all of 25 Nov). (27 Nov brain: still happening. All 3 of the 26 Nov posts failed the same way, and fixer still logs "no open failures" through 26 Nov 22:25. That is 9 Reels + 1 carousel lost.)
0. (21 Nov review) Top tag chip: a long game name ("BALDUR'S GATE 3 · COST PER HOUR", 18c) wraps to 2 lines and crowds the GG ECONOMICS pill. Shrink or shorten the tag to one line (e.g. "BG3 · COST/HR") and add a gate check for a wrapped chip.
1. Hook frame: score 20–30 candidate frames (aesthetic predictor v2.5 or LAION, + sharpness, no text) and open on the best; time it on the 2-core runner first (budget < 60 s).
2. TransNetV2 (transnetv2-pytorch, MIT) in front of OpenCV shot scoring: cleaner shot boundaries, catches dissolves; pin device=cpu.
3. Beat grid per library track (Beat This!, MIT; compute once offline → assets/music/lib/*.beats.json); snap clip cuts to beats in autopick.
4. Saliency 9:16 reframe (OpenCV spectral-residual + MediaPipe faces) instead of centre crop; smooth the crop path.
5. Chatterbox Turbo voice trial vs Kokoro: adopt only if a 30 s VO renders < 3 min on the runner AND gates VO similarity ≥ 0.9.

## 2026-12-06 · weekly CEO review (week 30 Nov-6 Dec)

**What happened (evidence: metrics/2026-12-06.json read ~00:30 UTC, scoreboard.md 6 Dec, delivery.md 5 Dec 21:09, queue/*/buffer_ids.json, yt_done.json, review.md 30 Nov-6 Dec)**
- Delivery: all 18 Shorts 30 Nov-5 Dec reached YouTube (direct API) and 18 of 18 reached Instagram as Reels through the Graph fallback (5 main's Reel 18652861786031488 posted after the 21:09 monitor read). 5c went out late (17:19 instead of 12:00). TikTok: 0 posts, paused until the Buffer reset on 15 Dec 18:24 UTC. Fixer logged no open failures. Actions minutes ~835 this month (public repo, no cap).
- Channel: 34,842 views and 17 subscribers vs 28,087 / 13 on 29 Nov, so +6,755 views and +4 subs (**0.59 subs per 1k views**; benchmark 1.5-2). Per-post analytics show 0 subs on every Short this week. Instagram: 0 followers, 51 media (Graph API), Reels 51-164 views each.
- Reach is still down across the channel. Mature Shorts (30 Nov-4 Dec) median YouTube views by slot: 23:00 main 214 (214/341/58/117/916), 14:00 b 215 (326/136/166/687/215), 12:00 c 366 (395/122/576/175/366). The week before, the same format reached 860-1,400. The non-GTA median for 29b-4c is ~195 over 16 Shorts. The 4 Dec GTA 6 $1.52 main, at 916, is the only one near the old level.
- Watch: 5b Cyberpunk 69¢ had 4 views about 10.5 h after its 14:00 slot, while 5c Red Dead 2 had 899 about 7 h after its 17:19 upload. 5b is public (YouTube oEmbed 200 today). It is the first repeat of a game with the same title template (19c Cyberpunk $2.31). One data point, so no rule yet. 5 Dec main GTA 6 Ultimate: 9 views at ~1.5 h, too young to judge.
- Formats and pillars: every post was a single-game cost-per-hour edit, except the 29 Nov multi-game scoreboard (159, 0.10 vs similar). That gives no edit-vs-narrated comparison, and the format ranking from 29 Nov stands. Top third: GTA 6 916, Space Marine 2 687, Silksong 576, DOOM 395, Split Fiction 366, FF7 Rebirth 341. Bottom third: RE Requiem 58, Arkham 91, Dead Space 117, Outer Wilds 122, 007 136, Control 166. Price per hour doesn't split them cleanly: Dead Space at 50¢ got 117 and Arkham at 23¢ got 91, while Space Marine 2 at $1.58 got 687. All titles use the same template and all hooks are `number`, so no packaging pattern holds on 3+ posts and BRAIN 5b is unchanged.
- 1a music: yt_done.json for 29b-4c shows **game music 11 posts, median 326 views, avg view 73.9%** against **library 6 posts, median 174, 71.7%**. 0 subs either way and `blocked_in` 0 on every post, so game music stays. The brain asked for `music: game` on every post, but music.json shows 6 of 17 rendered with a Kevin MacLeod track (30, 1, 1c, 3c, 5, 5c). That is a silent fallback (engineering request 2).
- Last week's changes: (1) b slot 14:00 missed its metric (median 205-215 vs >=800), but every slot fell together. It was already judged on 6 Dec, b stays, and nothing is reverted. (2) The brain used a dated topic on 7 of 7 days, so that held.
- Experiments (GROWTH.md): E6 adopted (4 lines), E7 killed (0 shares), E8 adopted (deadline line), E9 GTA main leads (916 vs control median ~162, decide 9 Dec), E10 started 6 Dec, E5 long video eps 12/8/5 views (decide 13 Dec). Agreed, not re-decided.

**Market (6 searches + 1 page opened, 6 Dec)**
- Platform: on 1 Oct 2026 TeamYouTube posted "Prioritizing original content on Shorts" (ppc.land, which quotes the Help Community post). Shorts recommendations now reduce the reach of content "re-uploaded from other creators without adding anything of your own", and the post warns against "minor technical edits or template-based changes". Per SEJ's account of Rene Ritchie, narration that only describes the screen doesn't count. Trailers and graphics aren't mentioned. Our Shorts are official trailer footage with a 4-line number layer in one template, 50+ times over. This could explain why reach fell from 29 Nov, but it isn't verified: the owner's Studio check (#6) and engineering request 1 are how we find out.
- Calendar: The Game Awards Thu 10 Dec, Peacock Theater (outlets disagree on the GOTY nominee count, 4 vs 6, so use Gematsu or thegameawards.com). Path of Exile 2 1.0 on 11 Dec (free-to-play). Steam Winter Sale 17 Dec 10am PT to 4 Jan 2027 (Steamworks docs). Calendars list few big December launches (Out of Games, svg.com).
- What's winning: outliers.md (6 Dec) is mostly GTA 6 trend and dance clips (31.9x, 6.9x, 6.3x). The one in our lane is Matthew Beaver "Money in GTA 5 vs GTA 6": 3,928,806 views, 2.8x his average, 1.36M subs. Money comparisons inside GTA work at scale, which supports E9 with angles beyond price per hour.

**Decisions (2)**
1. CONTROL.md focus_this_week for 7-13 Dec: the E9 GTA mains each take a different angle (in-game money vs real money, GTA VI vs RDR2, Online prices) instead of a 4th "GTA 6 Costs You $X an Hour" in a row (4, 5 and 6 Dec all used it). TGA run: nominees 8-9 Dec, ranked 10 Dec, winner 11 Dec. Reason: the 1 Oct originality note names template repetition, 5b's near-repeat got 4 views, and the only big money outlier in our lane is an in-game money comparison. Metric (13 Dec): GTA mains 7-9 Dec median 48 h YouTube views >= 500 (control median ~162); if the 5 and 6 Dec same-template GTA mains both land under 200 while the new angles clear 500, add a "no same game + same template within 14 days" rule to BRAIN.
2. topics.md restocked with 13 dated topics for 7-20 Dec: GTA in-game money, GTA vs RDR2, RE Requiem sale re-price, Phantom Blade Zero, TGA ranked, GOTY winner, MH Wilds, MGS Delta (low priority), PoE2 (low priority), 13 Dec scoreboard, TikTok restart, Winter Sale day 1, Winter Sale GOTY watch. Metric: the brain uses a dated open topic on 6+ of 7 days.
- Not changed: posts_per_day 3; slots (no hour has evidence over another in a channel-wide drop, and a move needs slot.yml); music stays `game`; BRAIN packaging rubric (no 3+ post pattern).

**Engineering requests (evidence above)**
1. **Originality layer, top priority (backlog 1 and 4 plus the TikTok note in owner item 5).** If YouTube's 1 Oct change is why reach fell, the fix is more of OUR frames: the data card or price math on screen for more of the runtime, Steam screenshots and our own charts mixed with trailer shots, and the template varied (layout and colour per series), not just the text. Trial on the b slot for 5 days against c and compare 48 h views. (Terraria 23c, built on Steam screenshots, reached 1,125.)
2. **Game music falls back silently.** post.json `music: game` but music.json `game: false` on 6 of 17 posts 29b-4c. Log the reason in gates.txt or review, and retry the game-audio fetch before using the library track. Game music medians are 326 vs 174.
3. **Visibility check for low-reach Shorts.** When a Short is under 20 views 6 h after its slot (5b: 4 views), have the monitor read `status.uploadStatus`, `privacyStatus` and `contentDetails.regionRestriction` through the Data API and log them in delivery.md. That separates "stuck or restricted" from "not recommended".
4. Housekeeping: queue/2026-12-29, 12-30, 12-31, 12-31b, 12-31c are future-dated `dry` folders, committed by the fixer on 4 Dec. Check that nothing books them, and move them out of queue/.
- [eng 2026-12-06] Request 2 done on branch eng/2026-12-06 (merges via eng-test.yml only if the dry build passes; see engineering.md): pick_music.py no longer falls straight to a library track. When game music is asked for it tries the footage audio, then the game's other trailers downloaded by resolve_footage, then up to 4 of its Steam trailers fetched audio-only, and takes the first one with sound and a window with <=15% speech. music.json records `source` (which trailer) or `fallback` (the reason for each source), and gates.txt gets a "music:" line. Causes found: 1c and 3c were Steam-screenshot reels (silent), and 30, 1 and 5c used trailers too full of dialogue (30 and 1 have no appid in their footage record, so they couldn't be checked further). Tested locally: Outer Wilds (1c) now gets game audio from its Accolades trailer. Red Dead 2 (5c) still falls back, because both Steam trailers have 38-43% speech, but the reason is now logged. Metric (13 Dec): share of `music: game` posts that actually got game audio, against 11 of 17 (65%) for 29b-4c.
- [eng 2026-12-06] Request 3 done on the same branch: monitor → yt_after.py checks every Short under 20 views 6-48 h after its slot with one Data API videos.list call (1 quota unit) and reads uploadStatus, privacyStatus, rejection/failure reason, madeForKids and regionRestriction. delivery.md gets a new "Low-reach Shorts" section. A Short that is restricted or stuck becomes a delivery problem and an open entry in failures.json. Normal status means YouTube is not recommending it.
- [eng 2026-12-06] Request 1 (originality layer) not started this week: it is a multi-file render change and needs its own week with the b-vs-c trial. Request 4, no change yet, but it's URGENT before 26 Dec: build.yml "Pick the date" does not skip `dry` folders (only "Next pending post" does). From 26 Dec, the 4/12/19 UTC safety-net builds would rebuild 12-29/12-30 every run, never booked. Worse, the brain's real 29-31 Dec posts would land in folders that already carry a `dry` marker and would never publish. 12-31 and 12-31c are eng-test.yml's gate posts, so they can't just be moved. Next pass: move the test posts to a non-date name (or a year like 2099), update eng-test.yml, and add the dry skip to "Pick the date".

**For the owner**: nothing new legally needs you. Item 6 (YouTube Studio "Limited"/claims check) is still the most useful 2 minutes. If Studio shows anything about reused or unoriginal content, say so: it would confirm the 1 Oct originality change as the cause. Partnerships: 17 YouTube subs and 0 IG followers, so no milestone reached (the first is 500 subs).

## 2026-11-30 · fixes (owner asked: "fix everything")
- ROOT CAUSE of the IG/TikTok outage found: the GG Buffer API key used its whole **30-day allowance (3,000 calls)**; Buffer refuses every
  call until **15 Dec 18:24 UTC** (Retry-After 1,321,198 s; also 600/24 h, 150/15 min). It was burned by 429 retries (each billed),
  status reads of every post on every run, and per-run channel/metrics reads. Backlog -1 and CEO requests 2 + 4 are this.
- Fixed (branch eng/2026-11-30-buffer-quota, through the gate): `scripts/bufferapi.py` is the only Buffer client: no retries on a
  long 429, `log/buffer_block.json` stops every script calling Buffer until the reset, reads capped at 40 a UTC day, calls counted
  in `log/buffer_calls.json`. Monitor: channel check at most every 12 h, no status read before a post's slot. Analytics: Buffer
  metrics once a day. New `slot.yml` (hourly): a Reel Buffer refused goes straight to Instagram at its slot (not up to 6 h late);
  `gh workflow run slot.yml -f queue=<Q> -f job=<instagram_reel|youtube_short>` reposts one post direct.
- Fixed (eng/2026-11-30-ig-dedupe): direct Instagram posts check Instagram for the same caption first. The 28/28b/28c Reels had
  gone out twice (29 Nov 03:14 + 07:58: the 03:09 run posted, then was cancelled before saving). Lower-view copies DELETED;
  queue records point at the kept copies.
- Fixed CEO request 3: triage now handles CANCELLED runs (24-29 Nov monitor runs were all cancelled, triage skipped them), and every
  monitor delivery problem is an open `delivery` entry in failures.json until a later run stops reporting it (FIXER.md updated).
- yt_done.json (request 5) is already written again (29b-30c present). 
- 23 main (Elden Ring vs Dark Souls 3) never reached YouTube. NOT reposted: DS3 is $29.99 (50% off) on Steam today, so "same $59.99"
  would mislead.
- 24-27 Nov Reels that never reached Instagram are NOT backfilled: several carry sale prices that have since ended.
- Comments: the "no new comments since 23 Nov" lines in the 24-29 Nov reviews were wrong. The monitor never ran to the comment step
  those days. Since 29 Nov 15 replies have gone out (13 backlog).
- Waste cut (same day): slot.yml runs only at 12:04, 14:04, 23:04 UTC (was hourly = 24 runners + 24 triage runs a day), and an
  idle run stops before any setup. **If you move a slot in CONTROL.md, change slot.yml's cron hours on an eng branch**; the
  monitor flags a mismatch. Triage re-runs a cancelled run only when GitHub timed it out, not one cancelled on purpose.
- **TikTok is paused until 15 Dec** (Buffer is its only route). Owner option: Buffer's paid API limit
  (publish.buffer.com/settings/api), Husain's money call. Otherwise it resumes by itself after the reset.

## 2026-11-29 · weekly CEO review (week 23-29 Nov)

**What happened (evidence: scoreboard.md 29 Nov, metrics/2026-11-29.json, queue/2026-11-23..29/buffer_ids.json, review.md 24-29 Nov, delivery.md)**
- Delivery, YouTube: all 18 Shorts for 24-29 Nov went out through the direct API (`direct.youtube_short` in every buffer_ids.json), scheduled for their slots. 23 main (Elden Ring vs Dark Souls 3) still has no YouTube row on any scoreboard: unverified whether it ever reached YouTube.
- Delivery, Instagram + TikTok: **nothing since 23 Nov.** 18 of 18 posts 24-29 Nov carry `failed: Buffer call failed: HTTP Error 429` for instagram_reel and tiktok_video (plus the 25 and 27 carousels). fixer.md logged "no open failures" every 2 h through 29 Nov 02:25. delivery.md was last written 23 Nov 16:55, so the monitor's delivery table is 6 days stale. Instagram reads 0 followers, 27 media (Graph API).
- Channel: 28,087 views, 13 subscribers (29 Nov) vs 8,332 / 7 (21 Nov metrics): +19,755 views, +6 subs = **0.30 subs per 1k views** against the 1.5-2 benchmark in STRATEGY.md. Traffic: SHORTS 23,486, YT_SEARCH 2,101.
- Slots (same single-game cost-per-hour format, YouTube views at 48 h+): 12:00 c 23c Terraria 1,122 · 24c Portal 2 1,100 · 25c God of War 862 · 26c Hogwarts 1,084 (median 1,092). 17:30 b 23b Hades 515 · 24b Sekiro 213 · 25b Fallout 3 1,364 · 26b Detroit 219 (median 367). 23:00 mains (test formats) 24 382 · 25 290 · 26 246; 27 wallet 615 at ~26 h.
- Pillars: single-game cost per hour carries the channel (top 6 mature posts by views are all that format: Skyrim 1,379, Fallout 3 1,364, Terraria 1,122, Portal 2 1,100, Hogwarts 1,084, Witcher 1,064). Head-to-head (382, 246), ranked (290) and wallet lose. The brain already moved weekday mains back to single-game verdicts (learned.md 29 Nov). Agreed, not re-decided.
- Retention: best "3s vs similar" this week = 25 ranked 0.64 (but 290 views), 23c Terraria 0.55, Sekiro 0.53 (213 views). The b-slot losers held viewers fine (Sekiro 0.53, Fallout 0.49), so the 17:30 weakness looks like reach, not the video.
- 1a music: can't run. yt_done.json has no entry after 23c (direct uploads don't write `music`/`blocked_in`). Edit vs narrated: every post is an edit, so no comparison.
- 1b packaging: top third (above) = 6/6 single-game "<Game> Costs You $X an Hour. Worth It?" (or the "Worth It in 2026?" variant); subs+ 2 (Fallout 3), 2 (Witcher 22b), 1 (Hogwarts); bottom third (Sekiro, Detroit, GTA 5 vs 6, ranked, Witcher vs Cyberpunk, Hades) 0 subs on every one. No new pattern that holds on 3+ posts beyond the rules already in learned.md, so no rubric change.
- Long video: ep 1 8 views (31.5% avg), ep 2 (28 Nov) 0 views. E5 decides 13 Dec.
- Last week's changes: title template kept (c-slot median 1,092 >= 1,000: held); topics used on 7 of 7 days (brain logs). Nothing got worse, nothing reverted.

**Market (5 searches, 29 Nov)**
- Calendar: Cyber Monday 30 Nov. The Game Awards Thu 10 Dec, Peacock Theater (thegameawards.com, 2 Feb). Steam Winter Sale 17 Dec 10am PT to 4 Jan (Steamworks docs). Few big December launches: Out of Games lists Dragon Quest Monsters: The Withered World 3 Dec; allthings.how says no major publisher committed to December (GTA VI window).
- Outliers (outliers.md 29 Nov): GTA 6 music edits and the "Gangnam style Vice City" trend (19x, 16.9x, 10.7x) plus GTA humour, none in our lane. Two cost-per-unit money Shorts outside gaming broke out: "Ben Stokes cost CSK ₹1.16 crore per ball" 6.1x and a gas-price breakdown 29.2x. Same lens as ours (price ÷ unit). Supports keeping cost per hour as the spine.
- Platform rules: no confirmed Shorts or Reels ranking change in November. YouTube now lets creators group Shorts into seasons/episodes (socialbee, 16 Nov update, not verified on YouTube's own page). It fits the numbered COST PER HOUR series as a reason to subscribe: engineering request below. Instagram's originality rule (judged per month, April 2026) still applies.

**Decisions (2)**
1. CONTROL.md extra_slots_utc: b slot 17:30 → **14:00 UTC** from 30 Nov (BRAIN.md and STRATEGY.md updated to read the slot from CONTROL.md). Reason: same format, 17:30 median 367 vs 12:00 median 1,092 on 4 days each; 3 of 4 17:30 posts under 520; CEO.md slot rotation (12:00-02:00). Metric (6 Dec): b-slot 48 h YouTube views median >= 800 on 30 Nov-4 Dec; if under 500 again, the slot isn't the cause: rotate to 20:00 and look at game choice.
2. topics.md restocked: 11 new dated topics 30 Nov-18 Dec (Fallout 3 sale-end, Ghost of Tsushima, Cyber Monday leftovers, Hogwarts sale-end, TGA nominees one per day, TGA ranked 10 Dec, GOTY winner 11 Dec, DQ Monsters/Dawn of War IV, scoreboards 6 and 13 Dec, Steam Winter Sale 16-18 Dec). CONTROL.md focus_this_week rewritten to match. Metric: brain uses a dated open topic on 6+ of 7 days.
- Not changed: posts_per_day 3 (public repo, Actions minutes not a constraint, delivery.md 23 Nov); 12:00 and 23:00 slots; E6/E7 stay live (decide 4 and 6 Dec). Only 2 changes: the distribution outage dwarfs any content tweak.

**Engineering requests (in priority order, evidence above)**
1. **Instagram fallback, still not built after 6 days (backlog -1).** In publish.py's main booking loop, when Buffer fails for `instagram_reel` (429 or any error), call the existing `--direct` Instagram Graph path (lines 124-149) right away instead of recording `failed`. Then re-book the 24-29 Nov Reels that are still worth it (newest first, 1 a slot, Graph API limit 50/24 h).
2. **Stop spending Buffer's free quota on reads.** publish.py comments say the free plan allows ~250 calls / 24 h. analytics.py, monitor.py, the publish duplicate check and unbook all call api.buffer.com, and the 429 now hits every write. Make reads skip Buffer when IG Graph/YouTube APIs can answer, and cache the channel check.
3. **fixer/triage blind spot.** A `failed` entry in buffer_ids.json must count as an open failure; it reported "no open failures" for 6 days of total IG/TikTok loss.
4. **monitor.py delivery.md stale since 23 Nov 16:55.** Heartbeat commits continue, so it's running but not writing; probably dies on the Buffer 429 before writing. Write the table from buffer_ids.json + YouTube API even when Buffer fails.
5. **yt_done.json not written for direct uploads since 23 Nov** (no `music`, `blocked_in`, `series`). Without it the music review (CEO.md 1a) can't run.
6. 23 main (Elden Ring vs Dark Souls 3): confirm whether it is on YouTube at all; if not, upload it direct as a late post.
7. Low: check whether the YouTube Data API exposes Shorts seasons/episodes; if yes, file COST PER HOUR #N as episodes.
- [eng 2026-11-29] Root cause of requests 1, 4 and 5: **every monitor run 24-29 Nov was CANCELLED at the 10-min job timeout** (Actions runs #96-#101, all `cancelled` at the monitor.py step). Buffer 429'd every call, each call slept through 5 retries, so the run never wrote delivery.md, never reached the Instagram direct re-post it already has, and never ran yt_after.py (yt_done.json) or analytics. Fixed on branch eng/2026-11-29 (merges via eng-test.yml only if the dry build passes; see engineering.md):
  - monitor.py: Buffer circuit breaker (after one 429 that survives 3 short retries, Buffer is not asked again that run; Buffer re-books are deferred and listed under Actions), an 11-min time budget, subprocess timeouts, at most 3 direct IG Reels per run. Failed Reels whose slot passed (within 24 h) now actually go out via the Graph API. delivery.md header shows how long the run took. Tested locally with Buffer stubbed to 429: 3 Buffer calls total, 28/28b/28c Reels sent direct, file written.
  - monitor.yml: job timeout 25 min, monitor step 15, the other steps 4 each; key cleanup + Save run `if: always()`, so a timeout no longer throws the logs away.
  - publish.py (request 1): when Buffer fails the Reel and its slot is < 2 h away, post it direct right away. The Graph API can't schedule, so a Reel booked hours ahead stays `failed` and the monitor posts it after its slot. That means up to ~6 h late, but it gets posted.
  - Not done: the 24-27 Nov Reel backlog (outside the 24 h window; a bulk post would bunch). Request 3 (fixer/triage counting `failed` entries, plus a `cancelled` monitor run, as open failures) and request 2 (fewer Buffer reads) are next. TikTok keeps failing while Buffer is limited: it has no direct path.
  - Metric (6 Dec): monitor runs end `success` and delivery.md updates every ~6 h; IG Reels for 30 Nov-5 Dec show `direct.instagram_reel` in buffer_ids.json; yt_done.json gets entries after 23c again.

**For the owner**: nothing new that needs you. The Instagram/TikTok outage is an engineering fix (request 1), not a login problem. No milestone reached (13 YouTube subscribers, 0 Instagram followers).

## 2026-11-22 · weekly CEO review (week 16-22 Nov)

**What happened (evidence: scoreboard.md 21 Nov, delivery.md 21 Nov 21:09 UTC, metrics/2026-11-21.json, yt_done.json, queue/*/post.json)**
- Delivery: 18 Shorts went out 16-21 Nov on YouTube; Instagram Reels on all but 18b (Buffer lost Facebook auth, not re-booked; fixed by 19 Nov, every IG post since shows "sent"). TikTok sent from 17 Nov, 0 plays on all 14. 21 main (GTA 32.5M, due 23:00 21 Nov) was still "scheduled" at the last monitor run (21:09); no later monitor run is committed, so its delivery is not verified yet. Actions minutes read ~2,276 "of 2,000", but monitor.py raises no alarm, which means the repo is public (unlimited minutes, 20 Nov). Not a constraint.
- YouTube: 7 subscribers, 8,332 channel views (API, 21 Nov) = 0.84 subs per 1k views vs the 1.5-2 benchmark in STRATEGY.md. Traffic is 7,147 of 7,885 from the Shorts feed, 467 from search.
- By format (YouTube views, mature posts): cost per hour 5 posts, median 1,233 (855-1,534); GTA news at 23:00 5 posts, median 1,033 (673-1,114); GTA at 16:00 b slot 23-332; 17:30 b slot 523 and 1,081. "3s vs similar" best = 19c Cyberpunk 0.59; GTA 0.19-0.32. Avg view % 51-181.
- Instagram: 16 Reels at 100-249 views, avg watch 3.7-10.5 s, 0 shares, 0 saves on every one. 3 carousels, 0 reach. Too early to change beyond E3/E4 already running.
- Long video E1 (Top 10 on Steam, public 21 Nov 16:00): 0 views at the same-day read. No data.
- 1a music: `game` music 6 posts, median 1,187 views; `library` 8 mature posts, median 428; `none` 2 posts 673-812. Confounded (all cost-per-hour posts use game music) but game music never lost, and blocked_in = 0 on all 18 posts. Keep game music where the game has it. Edit vs narrated: all posts since 18 Nov are edits, so no comparison this week.
- 1b packaging: top third by views = 4 cost-per-hour posts with the same title template "<Game> Costs You $X an Hour. Worth It?" (46-49 chars) + 2 GTA number titles. hook_style `number`: 7 of 7 posts at 855-1,534. `you`/`question`: 23, 55, 523 (17b, 18b, 19b; finance/rumour topics, so confounded). Subs per post 0-1 everywhere: no pattern to read. 22b/22c changed the cost-per-hour title ("Witcher 3 Worth It in 2026? 96¢ an Hour"; "Is Skyrim Worth It in 2026?") on the same day E1 started.

**Market (searches 22 Nov)**
- Calendar: Black Friday 27 Nov, Cyber Monday 30 Nov; Dawn of War IV, Dragon Quest Monsters: The Withered World, Rayman Legends Retold listed for 3 Dec (Out of Games/thegamepost calendars, unverified); The Game Awards 10 Dec.
- Black Friday angle with our lens: consoles cost MORE than at launch. Switch 2 list $499.99 vs $449.99 launch (tech-insider.org, 30 Oct); a report says PS5 Digital starts at $599 now (unverified). Added to topics.md for 25-28 Nov.
- Rivals: outliers.md (21 Nov) is GTA 6 NPC humour plus Comparaholic (54k subs) "GTA VI vs GTA V" comparisons at 11-15x their average. A head-to-head is the one move in our lane we haven't tried: queued as a test-slot topic (GTA VI vs GTA V per hour), matching GROWTH.md "Next up".
- Platform rules: no confirmed YouTube Shorts or Instagram Reels ranking change in November found. YPP changes take effect 1 Feb 2027 (Shorts ads need 10M Shorts views / 90 days; Tubefilter, 10 Aug): irrelevant to the follower goal. Instagram's originality rule (April 2026, judged per month) still argues for our own numbers on every frame.

**Decisions (3)**
1. BRAIN.md 5b: cost-per-hour Shorts keep the YouTube title "<Game> Costs You $X an Hour. Worth It?" in both E1 arms; only the on-screen opener varies. Reason: 5 of 5 mature posts on that title at 855-1,534, and 22b/22c changed title and hook at once, which would make E1 unreadable. Metric (29 Nov): cost-per-hour median 48 h YouTube views stays >= 1,000; E1 still readable.
2. learned.md: `number` hook style 7/7 (855-1,534) vs `you`/`question` 3 posts (23-523), logged as a rule for titles with the topic caveat; E1 decides the opener.
3. topics.md restocked (7 new dated topics to 10 Dec: Black Friday console prices, sale-price cost per hour, Cyber Monday, GTA VI vs GTA V head-to-head, TGA nominees per hour, Dawn of War IV, week-of-6-Dec scoreboard); stale Tencent/NetEase earnings line closed. CONTROL.md focus_this_week updated (launch week over). Metric: brain uses an open dated topic on 5+ of 7 days.
- Not changed: posts_per_day 3 (GROWTH.md, minutes not a constraint), slots 12:00/17:30/23:00 (the 17:30 move beat 16:00: 523 and 1,081 vs 23-332; rotating now would confound E1, which alternates arms between b and c; slot review stays 26 Nov). Nothing from last week got worse, so nothing reverted.

**Engineering requests**
- Record Instagram followers_count (Graph API `/me?fields=followers_count`) in log/metrics/<date>.json and scoreboard.md. Without it the partnership milestones and the IG half of the goal can't be checked.
- monitor.yml: no monitor commit after 21 Nov 21:10 by the time of this review (cron 40 */6). If the 22:40 and 04:40 runs did not fire, 21 main's delivery is unconfirmed. Check the scheduler.
- Scoreboard reads only 21 Nov data on a Sunday review: analytics lag means the newest 2-3 posts never count. Fine for now, noted.
- [eng 2026-11-22] Request 1 done on branch eng/2026-11-22 (merges via eng-test.yml only if the dry build passes; see engineering.md): analytics.py reads Instagram `followers_count` (plus follows_count, media_count) from the Graph API with the existing token, saves it as `ig_account` in log/metrics/<date>.json and adds a "Followers: YouTube N subscribers · Instagram N followers" line at the top of scoreboard.md. A failed call is a note, never fatal. First number appears on the next analytics run.
- [eng 2026-11-22] Request 2 checked, no code change: monitor committed at 03:10 UTC 22 Nov (after this review at 03:03) and delivery.md shows 21 main sent on YT 23:00:40, IG 23:01:04, TikTok 23:01:51. `40 */6` fires at 00:40/06:40/12:40/18:40 UTC (not 22:40/04:40); commits land ~2.5 h later at ~03:10/09:10/15:10/21:10 because of GitHub cron delay. No run was missed; the review simply ran 7 min before the 03:10 one.
- [eng 2026-11-22] Backlog item 0 (wrapped tag chip): already fixed 20 Nov in NewsShort.tsx (whiteSpace nowrap + font scaled by tag length). The gate check for a wrapped chip is not added; low value now that wrapping can't happen.

**For the owner**: unchanged. TikTok item 5 is still open (0 plays on 14 videos). No milestone reached (7 YouTube subscribers).

## 2026-11-16 (16:51 UTC) · addendum, second run on the same day

**What happened (since the 10:51 review)**
- Delivery: the earlier engineering request is resolved. log/delivery.md (16:48 UTC) shows 11-16c sent 12:22 UTC (YT 2lyn0JAlPoU, IG DfzWFNchCUT) and 11-16b sent 16:01 UTC (YT ct7tlizYNYQ, IG DfzvK0aNWmC); 11-16 carousel sent 15:04 UTC; main 11-16 Short/Reel scheduled 23:00 UTC. Problems: none. gates.txt PASS for 11-16b (VO 0.95, 23.9 s) and 11-16c (VO 0.96, 24.9 s).
- First numbers: log/metrics/2026-11-16.json + scoreboard.md: 11-16c (top-5 ranked, "Rockstar Made 2 of the 5 Best-Selling Games Ever") 145 views, 1 like, 0 comments; channel 0 subscribers. YouTube Analytics returns HTTP 403 (avg % viewed, subs per video unavailable). Instagram metrics all empty. 11-16b not in metrics yet (published after the metrics run). 1 post with data, < 1 day: **too early**.
- Music / edit-vs-narrated comparison (1a): no data. yt_done.json has `music: null` for 11-16b and no `music` key for 11-16c; no `mode: edit` post has published (2026-12-31c is a dry test).
- Packaging review (1b): blocked. No post.json in queue/2026-11-16..19 contains `title_candidates`, `hook_style` or `keywords` (keys present: title, caption, hashtags, carousel, publish_time_utc, localized), although BRAIN.md 5b says to store all five candidates + scores. Without them the top-vs-bottom-third comparison cannot be done next week.
- Budget: ~470 of 2,000 Actions minutes used this month (delivery.md). At 3 posts/day × ~17 min until 23 Nov plus monitor runs, the month should still fit, but watch the figure daily.

**Market**
- The Game Awards 2026 nominees: still not confirmed. Search (16 Nov) found the official page "coming mid-November" and one unverified geekchamp report that they are out; last year's list came on a Monday (17 Nov 2025, Game Informer). The topics.md TGA lines stay as they are: use only after the list is on thegameawards.com.
- Nothing else re-searched: the 10:51 review covered trending, platform rules and peers 6 hours ago; research/outliers.md (16 Nov) shows GTA 6 humour/relatable Shorts as the 5–17x outliers, consistent with that review.

**Decisions**
- No changes. One post with 145 views is not evidence; this morning's decision 1 (BRAIN step 3, no pure narration) stands and is judged next week.

**Engineering requests**
- post.json is missing `title_candidates` (with scores), `hook_style` and `keywords` on every post 11-16..11-19. Either the brain is skipping BRAIN.md 5b step 2 or a script drops the keys when it writes post.json. Fix so the Sunday packaging review has data.
- YouTube Analytics 403 (scoreboard.md notes): the token likely lacks the `yt-analytics.readonly` scope or the API is not enabled on the project. Without it, avg % viewed and subs per video stay blank and the weekly ranking can't run. If it needs a consent click, add it to the owner's item 2 below.
- yt_done.json: record `music` for every post (11-16b null, 11-16c missing) so 1a can compare game vs library music.

**For the owner**: unchanged (list at the top). No milestone reached (0 subscribers).

## 2026-11-16 · first review (pipeline went live today)

**What happened**
- Nothing has published yet. log/metrics/2026-11-16.json: YouTube channel 0 views, 0 subscribers, 0 videos; Instagram empty. scoreboard.md has no rows. log/weekly.md does not exist yet (first Sunday run is 22 Nov). Verdict: too early; at most one change.
- Delivery (log/delivery.md, 10:51 UTC): 10 posts booked in Buffer for 11-16..11-19 (YT + IG Reel each day, carousels 11-16 and 11-18). 11-16b (16:00 UTC) and 11-16c (12:00 UTC) were not booked; the monitor re-dispatched both builds (retry 1). gates.txt PASS for 11-18 (VO 0.88, 23.9 s) and 11-19 (VO 0.86, 22.7 s). No failures yet.
- Fact flag from review.md resolved: tonight's 11-16 post says Sensor Tower estimates "more than a billion" in digital pre-orders. Opened tech-ish.com (11 Nov): Sensor Tower 10.31M copies, just over $1B (PS5 7.73M / $751M, Xbox 2.58M / $250M). The $751M figure ITC.ua quoted is the PS5-only number (or the 5 Nov total on ggrecon.com, 7.71M / $751M). The claim holds and the caption says Take-Two hasn't confirmed it.

**Market**
- YouTube trending gaming (research/trending.md, 16 Nov): TGG "GTA 6: Everything You NEED To Know (2 Days Left)" at 1.81M, FoltynGaming "I Downloaded GTA 6!" 405k, plus GTA 5 nostalgia and RP videos. GTA 6 practical/what-you-need angles are where demand is; our 11-17..11-19 queue already sits there.
- Platform: on 1 Oct 2026 YouTube said Shorts recommendations favour original content and cut distribution for channels that mainly re-upload; per ppc.land/Search Engine Journal, YouTube's Creator Liaison said voice-over that only describes the footage does not make a clip original. That matters because CONTROL.md footage_policy allows any YouTube source. No Instagram Reels change found for November.
- Calendar: The Game Awards 10 Dec (Insider Gaming and others; nominees due mid-Nov, not yet confirmed out). Black Friday 27 Nov; Steam has no storewide sale then (Autumn Sale ran 1–8 Oct, Winter Sale 17 Dec – 4 Jan). Tencent/NetEase/Ubisoft result dates in topics.md are not confirmed on company pages.
- Fast-growing peers: no source I found names a fast-growing gaming-news Shorts channel this month. ChannelCrawler's 2026 lists are dominated by Roblox/Minecraft Shorts channels; vidIQ notes generic "GTA 6 news" without an angle did not win. Not enough evidence to copy anyone; revisit with our own data next week.

**Decisions**
1. BRAIN.md step 3: every script line must add a number, calculation, comparison or verdict; never narrate what the trailer shows. Reason: YouTube's 1 Oct originality update + our footage is third-party trailers. Metric next week: YouTube views per Short vs Instagram views per Reel for the same render (a YouTube-only reach penalty would show as YT far below IG).
2. Restocked research/topics.md with 10 dated topics for 17 Nov – 3 Dec (Day-N-after-launch series, pre-order record ranking, TGA eligibility real-or-rumour, TGA nominees, two Sunday scoreboards, Black Friday console prices, Steam sale timing, GTA 6 cost per hour, GTA Online prices). Housekeeping, not a strategy change.
- No change to CONTROL.md / STRATEGY.md: no performance data to justify one. Nothing from last week to revert.

**Engineering requests**
- Confirm 11-16b and 11-16c actually got booked after the retry (16:00 and 12:00 UTC today). If retries keep being needed on new b/c slots, the brain → build chain for extra slots needs a look (delivery.md 10:51 UTC shows both unbooked ~1 h before the 12:00 slot).
- analytics.py: once posts are live, add per-post views split by platform to scoreboard.md so decision 1's metric can be read directly.
- [eng 2026-11-16] Request 1 checked: 11-16b (YT ct7tlizYNYQ + IG reel, 16:01 UTC) and 11-16c (YT 2lyn0JAlPoU + IG reel, 12:22 UTC) both sent per delivery.md 16:48 UTC; no code change. Watch whether new b/c slots keep needing the monitor retry before touching the chain.
- [eng 2026-11-16] Request 2 done on branch eng/2026-11-16 (merges via eng-test.yml only if the dry build passes; see engineering.md): analytics.py now writes a "Per post: views by platform" table at the top of scoreboard.md (YouTube Short / IG Reel / IG carousel / total per queue post), mapped via log/yt_done.json and queue/*/buffer_ids.json, and saves it as per_post in log/metrics/<date>.json. YouTube = Data API views; IG = Buffer views (reach for carousels without views); — = not sent or no metrics yet.

