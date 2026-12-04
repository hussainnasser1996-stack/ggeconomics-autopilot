# GG Economics growth plan: YouTube + Instagram (CEO, 21 Nov 2026)

Owner's instruction (21 Nov): Claude is the CEO. Review, decide, act, measure, repeat. Husain does not approve day-to-day
changes. TikTok is parked until he fixes the account in the app; keep posting there, but no work goes into it.
The daily brain reads this file in step 0, runs the live experiments in step 3-6, and in step 1 closes any experiment
whose decision date has come: ADOPT (fold into BRAIN.md / learned.md, move to "Adopted"), KILL (move to "Killed"),
or EXTEND once with a reason. "Too early" is not allowed once an experiment has its sample.

## Diagnosis (data to 21 Nov: 15 YouTube Shorts, 17 Reels, 3 carousels)
1. YouTube: every Short stops near 1,000 views. That is the first test pool. "3s vs similar" is 0.19-0.51 (0.5 = average),
   while avg view % is 55-83%. People who stay, watch; too many swipe in the first second. **The opener is the bottleneck.**
2. The opener gives the answer away: headline and hook card show the same number at frame 0. No open loop.
3. Subscribers: 5 from ~13k views. Nothing on screen ever asked for anything: in music-only edits, lines without a card were
   invisible (fixed 21 Nov: they now show as text cards), and the end card was removed 20 Nov.
4. Comments are all viewers arguing about THEIR hours ("It's 27 hours if you barely explore"). The audience wants to take part.
5. Instagram Reels: 100-250 views, 5-9 s average watch, 0 shares, 0 saves. Instagram spreads Reels by sends (DM shares);
   nothing invites a send.
6. Instagram carousels: 3 posted, reach 0, likes 0 (Graph insights, not a read error). Each reused the Reel's caption.

## Strategy
- **One signature, owned:** cost per hour is the channel's identity (5 for 5 at 850-1,470 YouTube views; best retention).
  After the GTA launch window (23 Nov) it fills 2 of 3 daily slots. Slot 3 = the test slot (a different format each day,
  same price-per-hour or money lens) so we keep finding the next winner.
- **Win the first second** before anything else: run hook experiments until "3s vs similar" median is > 0.5.
- **Turn viewers into participants:** viewers request games in the comments, we price them, and credit them. Requests feed
  the topic bank, comments feed the algorithm, and a numbered series gives a reason to subscribe.
- **Instagram earns sends and saves:** every Reel gives a reason to send it to a friend, and carousels become the
  save-worthy leaderboard instead of a copy of the Reel.

## Live experiments
Measure from scoreboard.md (YouTube retention lands 2-3 days late) and log/metrics/<date>.json. Record each post's variant in
post.json `"experiment": {"E1": "A"}` so analytics can be joined later.

### E9 · GTA VI back on the main slot. Started 4 Dec. Decide 9 Dec.
- Why: reach fell channel-wide from 29 Nov (single-game verdicts 88-509 at 48 h, vs 650-1,400 a week earlier). The channel has had no GTA post since 27 Nov, while 16 of the top 20 gaming outlier Shorts of the last 72 h (outliers.md, 3 Dec) are GTA 6, and every GTA Short we posted in the launch window reached 985-1,237 YouTube views.
- B ("GTA"): the 23:00 main is a GTA VI money post (single-game cost-per-hour verdict first, then Day-N / price facts), 1 a day max (game-mix rule), E7 send line kept, 4-9 Dec. A ("control"): the non-GTA mains 30 Nov-3 Dec (213, 306, 32, Dead Space) and the same days' b/c verdicts.
- Metric: YouTube views at 48 h (primary), "3s vs similar". Sample: 3 GTA mains with 48 h data.
- Rule: ADOPT if the GTA median is >= 2x the A median (213/306/32/DS3 mains): then 1 GTA VI post a day stays on the main. KILL if it is below 1.5x: the drop is not about topic, go back to rotating non-GTA mains.

### E7 · On-screen send trigger (replaces E3's caption line). Started 29 Nov. Decide 6 Dec.
- B: the last on-screen line of the MAIN slot (23:00, not in E6) is a send trigger with the number: "Send this to your $6-an-hour movie friend".
  It loops back into line 1. A = the mains of 22-28 Nov (no send line). Cost-per-hour b/c keep the E6 CTA line until E6 closes 4 Dec.
- Metric: shares per 1,000 views, YouTube (Studio shares column) + IG when Reels deliver again. Baseline mains 22-28 Nov: 0 shares.
- Sample: 4 mains with B (29 Nov-2 Dec) with 48 h data. ADOPT if 2+ of 4 get any share and 48 h views are not below the A median;
  then from 5 Dec the cost-per-hour last line tests the send trigger vs the CTA. KILL if 0 shares on all 4.

### E8 · Sale-deadline line on the main. Started 30 Nov. Decide 6 Dec.
- B: the 23:00 main (a single-game cost-per-hour verdict) adds a line "The sale ends tomorrow" (or "tonight") with a `date` card, used ONLY when the Steam store countdown (cc=us store page, `InitDailyDealTimer` epoch) ends within 48 h after publish and is still running at publish time. A: a main whose sale has no near deadline (no such line). The E7 send line stays last in both arms.
- Metric: YouTube views at 48 h (primary), "3s vs similar", avg view %. Sample: 2 B + 2 A mains with 48 h data.
- Rule: ADOPT if the B median beats A by >= 20% on 48 h views: then any deal ending within 48 h gets the deadline line on every slot. KILL if B is at or below A.

### E5 · Weekly long video (8-min "Top 10 games on Steam", voice intro). Started 22 Nov (owner approved). Decide 13 Dec (4 episodes).
- Automatic: `longform-build.yml` builds every Friday 05:00 UTC from Steam's most-played chart (paid games, ranked by weekly
  peak players), gates it (7-10 min, no black, -14 LUFS, voice QA) and schedules it for Saturday 16:00 UTC.
- Metric: subscribers gained per 1,000 views and avg view % (scoreboard "YouTube long videos"), against the Shorts' subs per 1,000.
- ADOPT if subs per 1,000 views beat the Shorts' and avg view % >= 30 (keep weekly, consider a second long format).
  KILL (disable the cron) if the 4 episodes average < 300 views AND < 1 sub per 1,000; otherwise change ONE thing (title
  style, thumbnail, length via `T`) and run 4 more.

## Adopted
- (4 Dec) E6: 4-line cost-per-hour posts (hook / math / movie / last line, ~10-11 s) replace the 5-line version. 48 h YouTube views, 4 pairs: B 653 / 171 / 392 / 131 (median 282) vs A 446 / 91 / 316 / 113 (median 215), +31%; avg view % B 86.3 / 73.3 / 74.7 / 75.7 (median 75.2) vs A 71.5 / 55.2 / 54.7 / 50.5 (median 55.0); "3s vs similar" B 0.51 / 0.47 / 0.42 / 0.36 vs A 0.37 / 0.24 / 0.16 / 0.11. B led every pair. The full-price / 100% line moves to the caption.
- (21 Nov) Lines without a number card are shown on screen in music-only edits (code fix, NewsShort.tsx).
- (21 Nov) 3 posts a day stays after the launch window: each Short is a ~1,000-view test; more tests, faster learning.

## Killed
- (30 Nov) E4, carousels (the cost-per-hour leaderboard). Every carousel that reached Instagram had reach 0, 0, 0 or 1 (16, 18, 20, 23 Nov). E4 #2 and #3 never left Buffer (429), and the Graph fallback only posts Reels. carousel_days is set to [] in CONTROL.md. Revisit only when a direct Graph carousel publish exists AND the account has followers.
- (29 Nov) E2, the request loop as a growth lever. In 8 days (22-28 Nov) no comment named a game (comments_inbox empty, last new comment 23 Nov), so comments per 1,000 fell from ~4 to ~0.3, and subs per 1,000 on the E2 Shorts were ~0.47 (4 subs+ on ~8,600 views) against the 0.4 baseline. Neither doubled. The "COST PER HOUR #N" tag stays (format menu, costs nothing), and so does the on-screen CTA until E6 closes 4 Dec, so E6's arms stay clean. The "You asked, @name" caption and reply flow are retired.
- (29 Nov) E3, the IG caption send trigger. 6 Reels with data had 0 shares and 0 saves (rule: ADOPT only if 3+ got shares). No Reel reached IG after 23 Nov (Buffer 429), so the sample can't grow. Per its own rule the next try is on screen: E7.
- (28 Nov) E1 arm B, the question-first hook ("Is <Game> worth $X?", no card on line 1). With 3 posts per arm with retention, median "3s vs similar" was A 0.53 (22b 0.43, 23c 0.56, 24b 0.53) vs B 0.39 (22c 0.49, 23b 0.39, 24c 0.35); B needed +0.05. Views were close (A 1,059 / 1,118 / 205 vs B 1,358 / 513 / 1,086). Answer-first stays the default for every cost-per-hour opener.
- (20 Nov) Rumour and company-earnings angles (5-53 views).

## Next up (start one when a live experiment closes)
- Opening frame motion: the first clip must be the highest-motion shot, not just the highest score (autopick hook rule). NEEDS ENGINEERING (autopick.py line ~228).
- Comment-bait verdict on the Sunday test slot: "Is <Game> worth $X? We say no" (a game ABOVE $6/h, like Silent Hill f full price), to test whether a negative verdict pulls comments (27b drew no comments; needs a mature above-movie example first).
- (Retired 30 Nov: head-to-head lost 0 for 3 per learned.md; pinned-comment request prompt depended on E2, killed.)
