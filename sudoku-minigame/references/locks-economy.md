# Unlock chain, bead-coin economy, and fixed issues (Canvas mini-game)

> Sanitized for publication. All numbers below are example values from one
> game — the structure (linear chain, per-entry lock checks, price/cap
> relationships) is the transferable part. Recompute every total for your
> own game; do not copy the example prices as if they were standard.
> Sources in the original: the full audit report, the UI audit report,
> BUILD_LOG, and the reference build's handover record.

## Unlock chain: one linear chain over the whole table

- Rule: level 1 is always open; every other level needs the previous one
  cleared. The record function stores the best star per level (stars take
  the max, time takes the fastest) and `done` is always true.
- Every entry point checks the lock itself — don't rely on the play scene
  to guard it. The level loader has no unlock guard at all; every lock
  depends on the caller checking.
- The canonical check is the gallery's `isLevelUnlocked(levels, levelId)`,
  same rule as the level-select chapter builder. New entries reuse it —
  never write a second rule.
- Entry checklist (one missing check is one open hole):
  - Level-select chapter rows: the tap handler checks `unlocked`; locked
    only shows "clear the previous level first".
  - Gallery detail "go play": each detail item carries a `playLocked` flag;
    multi-block large works check the lock on the first unplayed block.
    Locked: main button greyed "clear the previous level first", tap only
    shows a hint. A second guard sits in the detail-button handler. Daily
    levels are outside the main chain — never locked. "Play again" doesn't
    check the lock; that level is already cleared.
  - Duel accept and result: the challenge/result shapes carry a `locked`
    flag; locked: button greyed "clear the previous level first", tap only
    shows a hint, card still opens, score still shows. The duel scene's
    onEnter adds a second guard. Duel level picking only lists unlocked
    levels.
  - Lesson gates: the lessons onEnter (except replay) and the stats
    "stuck practice" handler each check the gate; gate level unlocked or
    only show "learn before chapter N", don't open the lesson. `?replay=1`
    rewatching is not blocked. The first lesson's gate is level 1 — always
    open, no effect.
  - Stats "practice": same rule — gate not reached, hint only, no lesson.
  - Clear-modal "next level": follows level-table order and requires the
    just-cleared level, so the next level is naturally unlocked — no extra
    check.
  - Calendar makeup: the loader validates the date against the makeup
    targets; an invalid date falls back to today.
- A locked entry only shows a hint, never enters the board. Buttons grey,
  copy reads "clear the previous level first". Cards and scores stay
  viewable.

## Lesson gate positions (example)

- 5 lessons in the example game, gated before chapters 1, 2, 36, 37 and 38
  (gate levels L1, L12, L481, L493, L505 in a ~500-level table).
- The second lesson's technique is needed by only 8 levels in the whole
  table, all of them the hardest tier (example ids L12, L488, L490–L492,
  L499–L501). The daily level's Sunday hardest-tier pool includes L12 —
  about 3 times a year.

## Bead-coin economy (example values — recompute for your game)

- Payouts: 4×4 first clear 10, 6×6 first clear 15. 9×9 first clear by tier:
  entry 20, advanced 25, challenge 30, expert 40, master 50, grandmaster 60.
  Daily levels use the same table. Replays pay half, rounded down, minimum 5.
  Perfect clear +50%.
- Example totals (recomputed from the example table): all first clears
  ~17,900 (average ~34.7 per level); all-perfect first clears ~26,850;
  replaying the whole table once ~8,930. A typical player ends with a
  surplus of ~14,200; a heavy player faces a shortfall of ~320 — the economy
  tightens exactly on the players most likely to watch hint ads.
- Sinks: hint ticket 60 (daily cap 3), revive ticket 50, makeup 80, streak
  freeze 100 (cap 3), foil frame 200 per picture. The flash-card deep sink
  (hundreds of pictures × 200) far exceeds a typical player's lifetime
  surplus — deliberate, not an imbalance.
- Double reward: ~600ms after the clear reveal, "watch a video, double your
  reward" appears, via the monetize module's double flag, at most once per
  clear — the biggest coin faucet, obtainable only by watching an ad.
- Practice games earn 0 coins, no doubling, no stars, no pictures, and write
  nothing to levels, gallery, stats, achievements, calendar or streaks. Only
  the local "practiced N games / fastest time" counters move.
- 5 rewarded-video slots, all voluntarily triggered: hint, revive, makeup,
  freeze, double. An unregistered handler always returns false — zero
  disturbance. No splash ads, no interstitials, no in-app purchases, no
  stamina.
- Prices and caps come only from the `js/coins.js` constants — never hand-
  write a number in a scene.

## F1–F7 (full audit, all fixed, smoke suite green)

| ID | Problem | Fix | Where |
|---|---|---|---|
| F1 must-fix | Duel accept entry had no lock check — a new player receiving a high-level duel card could play it directly, and clearing wrote progress | Challenge/result shapes carry `locked` plus a duel-scene onEnter guard; both layers check | duel, game |
| F2 should-fix | Stats "practice" bypassed the lesson gate — finishing led straight to a gated level | Gate checks in both the practice handler and lessons onEnter; gate not reached only shows "learn before chapter N" | stats, lessons |
| F3 should-fix | Achievement completion showed 100% at 127/127 while the banner said "3 new achievements in this version" — self-contradictory | Denominator changed to the true total (130 in the example); the old baseline constant and its export deleted | achievements |
| F4 should-fix | Store tickets went into inventory with no cap — 3/day × 30 days = 90 hoarded tickets, against the "buy and use now, no inventory" rule | Keep inventory, but hint and revive tickets each cap at 3 held; purchases count current holdings, no buying at 3. Compensation grants are exempt from the cap | store |
| F5 should-fix | Dark-mode board didn't follow — light board fill left dark numbers at ~1.1:1 | Each theme gained 13 board keys; all hardcoded board colors in game.js replaced with palette keys | theme, game |
| F6 should-fix | Privacy guidance still said "no ad SDK yet", while filing step 2 already lists rewarded video ads as one of the three systems | Don't change the guidance text in this round. Updating it is mandatory on the day rewarded ads are connected — write it into the connection checklist | BUILD_LOG, README todos |
| F7 should-fix | Quitting mid-game didn't count as a game, so the win-rate denominator excluded quits and quitters' win rates inflated | Quitting counts as a game (not a win) in the win-rate denominator. Doesn't affect daily streaks, triggers no win/loss achievement counters. A per-game flag guarantees one count per game. Practice games don't count; blocked lessons never started a game | game, duel |

- F4 rule, fixed: the 3-held cap and the 3/day cap are two independent limits;
  when both hit at once, report the daily cap first. Buying-and-using-now
  inside a game is exempt from the held cap. The buy function's header comment
  claiming "doesn't enter inventory" was corrected to "whether the ticket
  enters inventory is the caller's decision".
- F7 rule, fixed: quitting counts as a game (not a win), doesn't affect
  streaks, triggers no achievements. Quitting before any move still counts.
  Daily-level quits follow the same rule.
- Reference-build counterparts (pending suggestions — the reference build was
  not touched): duel accept doesn't check the lock, achievement completion
  shows the same 100% contradiction, gallery tap doesn't check the lock,
  level-select quick-start replays the last level of a finished tier.
  Whether the reference stats/lesson pages share the F2 bypass, and whether
  the reference store has the same no-cap issue, were not verified. Verify
  before fixing; file them as separate items in the reference handover record.

## U1–U15 (UI audit, fixed in three batches)

Status at audit time: all 15 selected for fixing, in progress — don't treat
as done. Fixes and evidence live in `references/design-yardsticks.md`;
batches: first U1, U12, U3, U9; second U2, U5, U6, U4; third U7, U11, U10,
U13, U14, U8, U15.

| ID | Problem | Fix in brief |
|---|---|---|
| U1 must-fix | Back/music/pause pills site-wide only 21–24px high — half the standard | Tappable visuals at least 85 units, top-bar pills uniformly 88 |
| U2 must-fix | Tapping a hint moved the number pad and toolbar down 100 units by itself | Hint bar becomes an overlay, takes no layout space |
| U3 must-fix | Brand orange contrast failing everywhere; white on orange 2.31:1 | Deepen only until it passes, don't change color family; one palette file |
| U4 must-fix | 9×9 candidate text only 7.8px, nearly unreadable | Coefficient 0.2 → 0.26, bold, color to ink |
| U5 must-fix | Short pages half-empty (lobby 37%, lesson list 47%, duel 37%, gallery detail 34%) | Stretch to screen height with elastic spacing (later corrected to capped spacing + content — see design-yardsticks.md) |
| U6 should-fix | ~200 units of dead space inside the clear modal | Card height from content |
| U7 should-fix | Three tier cards all wrote "continue · Maple" | Finished tiers write their own tier info; target level appears once |
| U8 should-fix | Paging fatigue: chapters 3 rows/page, gallery 35 pages | Chapters 3 → 4 rows/page, add page jumping |
| U9 should-fix | Icons all emoji; "···" isn't an icon, ∞ renders as tofu | One hand-drawn line icon set; replace "···" and "∞" first |
| U10 should-fix | Cards containing fake buttons (lobby "Enter ›", daily card "Go solve ›") | Drop the inner pill; one card, one action |
| U11 should-fix | Duel row title and subtitle repeat the name | Subtitle drops the picture name |
| U12 should-fix | Secondary controls too small in bulk | Hit areas at least 85 units; visuals may be small, hit areas padded |
| U13 should-fix | No redo; undo doesn't re-select the cell; tapping a filled number can't erase in one tap | Add redo (same history as undo), undo re-selects the changed cell, tapping the same number on a filled cell erases (later changed to a locked toast — see design-yardsticks.md) |
| U14 should-fix | Toolbar of four plain-text buttons; notes on/off unreadable | Notes button gets an icon + orange-background white-text active state; hint count becomes a corner badge |
| U15 should-fix | Sub-copy 20–22 units too small, stacked on low contrast | Sub-copy floor 22 → 24 units; large-font setting scales sub-copy too |

## Verified-correct rules (don't re-litigate)

- Stars: 0 mistakes in the game = 3 stars, at most 2 mistakes = 2 stars,
  otherwise 1 star; a game once failed caps at 1 star. A revive subtracts 1
  mistake and clears the ever-failed flag; failing then reviving caps at 2
  stars. Same wording as the reference build.
- Gallery: a multi-block picture counts as collected only when all blocks
  are done; best time for multi-block pictures sums each block.
- Streaks: a broken day consumes freeze items only if there are enough for
  the whole break — not enough means none are consumed and the streak
  restarts at 1. Makeup only writes dailyLog=2, never restores a streak.
- Three hint tiers: the free direction tier never reveals a number, costs no
  uses, counts no hintsUsed. Only the reason tier names a number. The hint
  exchange chain is free uses → inventory hint ticket → 60-coin buy-now
  (daily cap 3, cap checked before balance) → rewarded video.
- Difficulty model: a full re-grade of the table by the solver matched the
  hand labels with 0 mismatches (envelope check passed). The second
  lesson's technique is needed by only 8 levels, all hardest tier. Tier
  distribution in the example: entry 18, advanced 43, challenge 235, expert
  176, master 16, grandmaster 28.
- Monetization: 5 rewarded-video slots, all voluntarily triggered, no splash
  or interstitial ads, no in-app purchases, no stamina — self-consistent
  with the ad-only route.

## Todos (listed, not done)

- 667px short-screen scrolling (more-page footer cut 178, level-select footer
  cut 142). Related to the U5 stretch fix — consider together.
- Toast avoidance: while the hint bar is expanded, the toast covers the
  lower half of the toolbar by ~47 units for 2.4s. Move the toast to the
  board area while the hint bar is expanded, or shorten its display.
- Save-import chain normalization: drop unknown ids on import, or fill in
  missing predecessors. Decide the rule first.
- Add signatures to seven views: stats, achievements, store, practice,
  save-data, feedback, puzzle, plus lesson classrooms. If these scenes are
  ever re-shot for filing, add signatures first.
- 29×29 large bead picture (BIG) has no entry: the big-picture data and
  needs tables exist, but the picture table has no BIG entry. Only an entry
  plus a 29×29 grid is missing.
- Pinch zoom not done: only tap-to-enlarge ×2 plus drag; input has no
  two-finger events.
- Cloud sync unconfigured: the cloud module's env is empty, enabled() is
  false. Save calls schedule a push that silently returns; local play is
  unaffected.
- Rewarded ads not connected: the monetize module has zero handlers. The day
  they connect, the privacy guidance must be updated together (F6).
- Analytics not connected: the tracking module has no callers anywhere.
- Resume-from-breakpoint not done: snapshot/restore exist, but the Canvas
  side has zero references. The game.js resume parameter only restores the
  clear overlay — don't confuse the two.
- Scaffold app.js needs cleanup: still mini-program-style comments plus a
  version import; the real entry is the root game.js.
- Auto-check switch missing: the store flag is false but the actual behavior
  is always auto-check on, and the more-page footnote says "auto-check always
  on". Fixing the switch means handling its default together.
- Reduced motion not connected in play: no motion calls in game.js. Hidden
  timer is connected.
- Long-term ideas: write each of the 6 tiers as an explicit technique set in
  the grade module. Make the paid-reason hint tier spell out one executable
  logical step. Grow technique lessons from 5 to X-Wing and XY-Wing. Add a
  light difficulty indicator to level select (expected time range or
  technique tags).
