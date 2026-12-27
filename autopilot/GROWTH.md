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

### E15 · FIVE FORMATS (owner, 27 Dec: "everything is one format; it has to be dynamic; learn from the best; never assume"). Starts 28 Dec. Decide 14 Jan.
**This overrides every older rule about formats, slots, narration and GTA mains in BRAIN.md, CONTROL.md, STRATEGY.md and learned.md. E14 is withdrawn before it started.**
- Our side: 21 of 21 posts last week were one template (price ÷ hours, 4 silent lines, lime card, trailer music). Single-game cost per hour, median lifetime YouTube views by ISO week: 1,270 (w47), 332, 206, 537, 528, 424 (w52). Subs 0.12 per 1,000 views. YouTube's monetisation policy also rules out content that "appears to be produced using a template" (support.google.com/youtube/answer/1311392).
- The market, read 27 Dec (last ~48 Shorts per channel, views from the channel pages; 8 winners downloaded and measured):
  - Money told as a STORY: How Money Works median 117K, but "How This Vandal Made $200 Million by Spray Painting An Office Building" 5.4M. Extra Credits (game industry money) median 308K, "Nintendo's Confusing Price Hike" 2.7M. Zack D. Films ("How..." / "Why...") median 3.6M.
  - THEN VS NOW prices: Mark Tilbury "1990 VS 2026 McDonald's Prices" 20M against a 3M median. "Money in GTA 5 vs GTA 6" 4.5M and 3.9M.
  - A cost that BUILDS on screen: Tilbury "Cost vs Price: Nutella Jar" 19M (a jar fills up as each ingredient's cost is added).
  - GUESS / choose: Dexerto "Guess the NBA Moment" 334K against a 13K median.
  - All 8 measured winners have a VOICE (159-209 words a minute), run 27-175 s and open on a person, a question or a surprising price. None is a silent text edit.
- Caveat: our own 7 narrated news posts (16-19 Nov) held viewers worse than edits (3 s vs similar 0.18-0.39 against about 0.5). They read facts over a trailer, with no story. The STORY rules in BRAIN fix that; the data decides.
- One format per post, 5-day cycle; each format gets every slot once:
  | day | 12:00 (c) | 14:00 (b) | 23:00 (main) |
  |---|---|---|---|
  | 28 Dec, 2, 7 Jan | COST | GUESS | RECEIPT |
  | 29 Dec, 3, 8 Jan | STORY | THENNOW | COST |
  | 30 Dec, 4, 9 Jan | GUESS | RECEIPT | STORY |
  | 31 Dec, 5, 10 Jan | THENNOW | COST | GUESS |
  | 1, 6, 11 Jan | RECEIPT | STORY | THENNOW |
- Hard caps, whatever the numbers say: never the same format twice in a day, never more than 1 cost-per-hour post a day. `variety.py D` must print PASS before the push. A real gaming money story of the day may replace any slot except COST (`"format": "news"`, STORY structure).
- No GTA 6 versus posts. GTA VI: at most 1 post a day, in any format, only with a fact we have not used.
- post.json: `"format": "cost"|"guess"|"receipt"|"story"|"thennow"|"news"`, `"experiment": {"E15": "<format>"}`, `"market_ref": "<channel: title (views)>"`.
- Metric: per format, median 48 h YouTube views, then subs+ and comments per 1,000 views. 9 posts per format. No verdict before 6 mature posts per format.
- Rule (14 Jan): rank the five. The bottom format is REPLACED by a new one taken from research/market.md (never by more COST). The top format gets 1 slot every day. Repeat every 2 weeks, so the mix keeps moving.

### E13 · Subscriber conversion on b/c (end card + channel comment). Starts 19 Dec. Decide 31 Dec.
- Why (CEO 13 Dec, log/ceo.md): views went +93% (8,588 vs 5,370 week on week) while subs per 1,000 fell to 0.19. The goal is subscribers, and every test so far optimised views or comments.
- B: spec.json `endLine` = "NEW GAME PRICED EVERY DAY · SUBSCRIBE", and post.json `"comment"` opens with "New game priced every day: tomorrow is <next game>." (then the hours question). The spoken/last on-screen line stays "How many hours did yours take?" (E10). A: unchanged (endLine = the hours question, no `comment`). Caveat: the Data API cannot pin, so the comment is the channel's first comment, unpinned.
- 27 Dec: sample complete, alternation ENDS (E15 took the slots); decide 31 Dec on 7-day subs as planned. If B wins, use its end card on COST posts only.
- Alternate b/c per day: 19 Dec b B, c A; 20 Dec b A, c B; and so on. Mains (GTA) sit out. Record `"experiment": {"E13": "A"|"B"}`.
- Metric: subs+ per 1,000 YouTube views at 7 days (scoreboard YouTube "subs+"), guard: 48 h views and comments per 1,000. Sample: 6 posts per arm (19-24 Dec).
- Rule: ADOPT B if its subs per 1,000 are >= 2x A's and its median 48 h views are not lower by > 20%. KILL B if B <= A. Otherwise extend once with 4 more per arm.

### E5 · Weekly long video (8-min "Top 10 games on Steam", voice intro). Started 22 Nov (owner approved). Decide 13 Dec (4 episodes). EXTENDED once 13 Dec: decide 10 Jan (4 more episodes).
- 13 Dec decision: EXTEND once. 4 episodes: 21 Nov ~7-17 views (31.5% avg view), 28 Nov 12 (10.7%), 5 Dec 15 (12.5%, 1 sub), 12 Dec 0 at the 12 Dec read (went public 16:00 UTC that day). Average ~11 views, far under 300, but 1 sub on ~44 views is not "< 1 per 1,000", so the KILL rule is not met; avg view % 11-31 fails ADOPT. Per the rule, ONE thing changes: the title (the bottleneck is clicks, ~15 views each, and the 5 and 12 Dec episodes carried the identical title "...(Dec 2026)"). New title in `scripts/longform/lf_post.py`: number first + exact date, "<#1 peak players> Playing at Once: Steam's Top 10, Worth the Money? (<d Mon YYYY>)". Length (`T`) and thumbnail unchanged. Next decision 10 Jan on episodes 19 Dec-9 Jan: KILL (disable the cron) if they average < 50 views; ADOPT only if avg view % >= 30 and subs per 1,000 beat the Shorts'.
- Automatic: `longform-build.yml` builds every Friday 05:00 UTC from Steam's most-played chart (paid games, ranked by weekly
  peak players), gates it (7-10 min, no black, -14 LUFS, voice QA) and schedules it for Saturday 16:00 UTC.
- Metric: subscribers gained per 1,000 views and avg view % (scoreboard "YouTube long videos"), against the Shorts' subs per 1,000.
- ADOPT if subs per 1,000 views beat the Shorts' and avg view % >= 30 (keep weekly, consider a second long format).
  KILL (disable the cron) if the 4 episodes average < 300 views AND < 1 sub per 1,000; otherwise change ONE thing (title
  style, thumbnail, length via `T`) and run 4 more.

## Adopted
- (21 Dec) E12: b/c cost-per-hour YouTube titles use "Is <Game> Worth It in 2026? $X an Hour" (search phrase first); the locked "<Game> Costs You $X an Hour. Worth It?" retires on b/c. Final sample, 7 per arm (48 h+ YouTube views, 20 Dec read): B 12b 491 / 13c 1,219 / 14b 702 / 15c 663 / 16b 217 / 17c 638 / 18b 623 (median 638) vs A 12c 575 / 13b 293 / 14c 227 / 15b 997 / 16c 126 / 17b 140 / 18c 701 (median 293): 2.2x, past the 1.2x line. The "3s vs similar" guard failed again (B median 0.48 vs A 0.55, -0.07 vs the 0.05 limit), and the one extension is spent, so the CEO decides: ADOPT. The video is identical across arms, so the 3 s gap measures who the search title brings in, not the opener; views (the primary metric, and the reason the guard existed) lead 2.2x on 7 pairs, and B won 4 of 7 same-day pairs, by far more when it won. Watch: if the b/c 3 s median falls under 0.45 over the next 7 posts, revisit. In BRAIN 5b and learned.md. Next up: both items stay blocked (opening-frame motion needs autopick.py engineering; the negative-verdict test needs an above-movie game, which the $1.60 ceiling forbids), so no new test starts; E13 carries the b/c slots to 31 Dec.
- (18 Dec) E11: the GTA main is a versus by default: "GTA 6 vs <famous game>: $X vs $Y an Hour" with the pair card at frame 0, partner at or under $1.60/h. 48 h YouTube views on the mains from 9 Dec: B 9 Dec 344 / 11 Dec 1,084 / 13 Dec 478 / 15 Dec 656 (median 567) vs A 10 Dec 251 / 12 Dec 142 / 14 Dec 1,025 (median 251): 2.3x, past the 1.3x line (with 8 Dec's 48 in B it is still 478 vs 251, 1.9x). Caveat: the pair card holds fewer at 3 s (0.30-0.43 vs single 0.29-0.51), and A's best (14 Dec Day 26, 1,025) shows a single angle can still win; a single-angle main is allowed when there is real news (an official sales figure, an award), at most 1 day in 3. In BRAIN game mix and learned.md.
- (12 Dec) E10: the last on-screen line is "How many hours did yours take?" (endLine the same) on every cost-per-hour post. Comments per 1,000 YouTube views at 48 h (commentCount minus our pinned comment): B 11 on 3,541 views = 3.1 (6 main 0/458, 7b 0/698, 7c 9/730, 8 main 0/45, 9b 2/1,043, 9c 0/567) vs A 3 on 2,074 = 1.4 (6c 0/195, 7 main 0/1,013, 8b 0/476, 8c 0/71, 9 main 3/319). 48 h views median B 632 vs A 319, so the guard holds. Caveat: most of B's lead is one thread on 7c; without 7c B is 0.7 per 1,000. The "Comment a game. We price it next." CTA is retired. In BRAIN format menu and learned.md.
- (9 Dec) E9: GTA VI on the 23:00 main, one a day. GTA mains with 48 h data 4 Dec 1,033 / 5 Dec 442 / 6 Dec 439 (median 442), plus 7 Dec 832 at <48 h, vs control non-GTA mains 30 Nov 216 / 1 Dec 347 / 2 Dec 59 / 3 Dec 123 (median 170): 2.6x, ADOPT line 2x. In BRAIN.md game mix. Caveat: the channel-wide drop was partly over by 5 Dec (5c Red Dead 2 1,018), so part of the gap is timing. Next: E11 tests the angle.
- (6 Dec) E8: the sale-deadline line. Mains with 48 h data: B 30 Nov Spider-Man 214, 1 Dec FF7 Rebirth 341 (median 278) vs A 2 Dec RE Requiem 58, 3 Dec Dead Space 109 (median 84): +230%, needed +20%. Caveat: small sample, and RE Requiem was also the only above-movie verdict. Now any deal whose Steam countdown ends within 48 h after publish gets "The sale ends tomorrow/tonight" + a `date` card as its last line, on every slot (BRAIN format menu); 4 lines stay.
- (4 Dec) E6: 4-line cost-per-hour posts (hook / math / movie / last line, ~10-11 s) replace the 5-line version. 48 h YouTube views, 4 pairs: B 653 / 171 / 392 / 131 (median 282) vs A 446 / 91 / 316 / 113 (median 215), +31%; avg view % B 86.3 / 73.3 / 74.7 / 75.7 (median 75.2) vs A 71.5 / 55.2 / 54.7 / 50.5 (median 55.0); "3s vs similar" B 0.51 / 0.47 / 0.42 / 0.36 vs A 0.37 / 0.24 / 0.16 / 0.11. B led every pair. The full-price / 100% line moves to the caption.
- (21 Nov) Lines without a number card are shown on screen in music-only edits (code fix, NewsShort.tsx).
- (21 Nov) 3 posts a day stays after the launch window: each Short is a ~1,000-view test; more tests, faster learning.

## Killed
- (6 Dec) E7, the on-screen send trigger ("Send this to your $6-an-hour movie friend"). 0 YouTube shares on all 4 B mains with 48 h data (29 Nov 159, 30 Nov 214, 1 Dec 341, 2 Dec 58) and on 3 Dec (109); IG Reels 0 shares on every one. Rule: KILL if 0 shares on all 4. The last line goes to E10.
- (30 Nov) E4, carousels (the cost-per-hour leaderboard). Every carousel that reached Instagram had reach 0, 0, 0 or 1 (16, 18, 20, 23 Nov). E4 #2 and #3 never left Buffer (429), and the Graph fallback only posts Reels. carousel_days is set to [] in CONTROL.md. Revisit only when a direct Graph carousel publish exists AND the account has followers.
- (29 Nov) E2, the request loop as a growth lever. In 8 days (22-28 Nov) no comment named a game (comments_inbox empty, last new comment 23 Nov), so comments per 1,000 fell from ~4 to ~0.3, and subs per 1,000 on the E2 Shorts were ~0.47 (4 subs+ on ~8,600 views) against the 0.4 baseline. Neither doubled. The "COST PER HOUR #N" tag stays (format menu, costs nothing), and so does the on-screen CTA until E6 closes 4 Dec, so E6's arms stay clean. The "You asked, @name" caption and reply flow are retired.
- (29 Nov) E3, the IG caption send trigger. 6 Reels with data had 0 shares and 0 saves (rule: ADOPT only if 3+ got shares). No Reel reached IG after 23 Nov (Buffer 429), so the sample can't grow. Per its own rule the next try is on screen: E7.
- (28 Nov) E1 arm B, the question-first hook ("Is <Game> worth $X?", no card on line 1). With 3 posts per arm with retention, median "3s vs similar" was A 0.53 (22b 0.43, 23c 0.56, 24b 0.53) vs B 0.39 (22c 0.49, 23b 0.39, 24c 0.35); B needed +0.05. Views were close (A 1,059 / 1,118 / 205 vs B 1,358 / 513 / 1,086). Answer-first stays the default for every cost-per-hour opener.
- (20 Nov) Rumour and company-earnings angles (5-53 views).

## Next up (start one when a live experiment closes)
- Opening frame motion: the first clip must be the highest-motion shot, not just the highest score (autopick hook rule). NEEDS ENGINEERING (autopick.py line ~228).
- Comment-bait verdict on the Sunday test slot: "Is <Game> worth $X? We say no" (a game ABOVE $6/h, like Silent Hill f full price), to test whether a negative verdict pulls comments (27b drew no comments; needs a mature above-movie example first).
- (Retired 30 Nov: head-to-head lost 0 for 3 per learned.md; pinned-comment request prompt depended on E2, killed.)
