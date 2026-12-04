# Reference-build rules and porting对照 (example game)

> Sanitized for publication. The "reference build" below is the example
> project's earlier tool-category version of the same game, used as the
> design standard and logic source. If your project has no such reference
> build, read this file as "rules for porting from any reference
> implementation": the WXML house rules are generic WeChat mini-program
> practice, and the porting rules apply to any exact-value port. All
> project names, paths, version numbers and filing status have been
> removed.

## Reference-build house rules (follow when porting logic)

- WXML is pure interpolation only: class, copy, background color and wx:if
  conditions are all computed in JS (display classes, value classes, hint
  labels, notes classes, display names, state text, win/fail flags,
  backgrounds); no ternaries, comparisons or string concatenation in WXML.
  Reason: the preview renderer's support for expressions can't be gambled
  on — if the win/loss overlay doesn't render, there is no settlement.
  Static scan: 0 expressions, 0 bad wx:key.
- wx:key uses only a real unique property on the data item (k, id, d) —
  never a loop index variable (index, ni, pi). The preview renderer takes
  keys by item[key]; index keys are all undefined and the list dedupes down
  to its last item. Symptom seen in the original: a level-1 Sudoku board
  showing a single "2", a bead area showing a single beige square.
- All cell changes go through setCells(next, extra) — never a lone
  setData({cells}), or the keyboard misses refreshes. The win/loss overlay
  only recognizes the isWin and isFail booleans.
- The feedback page must not collect device info: its diagnostics builder
  reads only the local save plus the version util, deliberately never
  calling the platform's system/device info APIs. Adding one means updating
  the privacy guidance and re-reviewing.
- The version number lives in the version util; change it together with a
  release. Before bumping a version, grep the whole tree for the old version
  number and check every hit one by one — truncated grep output has hidden
  missed assertions before.
- The H5 preview build stays in sync with logic changes (run its sync test).
- The reference build is a personal entity in the "tool" category — never
  pick the "game" category for it. Its names and page copy avoid "game /
  clear levels / ranking / leaderboard" words, using neutral words like
  "solve / practice / light up". A game-category build is not bound by this
  rule and may use game words freely.

## Porting rules (verified)

- Lobby: block heights, spacing, three shadow tiers, diagonal gradient,
  background stop points — see references/design-yardsticks.md, lobby
  block heights.
- Level select: quick-start builder (six tiers strictly grouped by
  difficulty, mutually exclusive and covering everything), chapter builder,
  chapter fold resolver, chapter thumbnail patch, level tap, chapter toggle.
  Star text is '★' repeated by stars plus '☆' for the remainder to 3;
  locked rows show "clear the previous level first". Star gold #ffc53d,
  locked rows 0.55 opacity.
- Play: max mistakes 3, starting hints 2 (first level across sizes raised
  to 3 by the hints function). Correct fill lights a pixel, clears same
  row/column/box notes, checks win. Wrong fill flashes red 450ms. Stars: 0
  mistakes 3 stars, 1 mistake 2 stars, 2 mistakes 1 star. Hints use only
  the technique module's reasoner — never reverse-lookup from the answer.
- Lessons: 5 lessons and their gate levels, practice boards derived from
  the anchor level's answer, not in the main level table. Judging goes only
  through lessons.checkFill (which only uses technique.find).
- Gallery: 12 per page in the Canvas version (the reference shows 24 per
  page; Canvas thumbnails need to be bigger to read). Foil frame 200 coins,
  second confirmation inside detail. Returning to the gallery after a clear
  restores the overlay.
- Achievements: ~130 items in 6 groups (clearing / technique / collection /
  persistence / beads / duel in the example). The banner is tappable to
  filter to un-unlocked only. Group folding defaults to expanding only the
  first group that still has un-unlocked achievements.
- Store: grant claims go through the inbox list/claim functions. The store
  sells only consumables: hint ticket 60 (daily cap 3), revive ticket 50,
  makeup 80 (free first), streak freeze 100 (cap 3). Purchases need an
  in-line second confirmation, not a system dialog; never auto-deduct; never
  deduct a single coin when the balance is short.
- Duel: async friend duel, no backend. The challenger plays first; the score
  goes into the share link (level / challenger / responder, each as
  title_seconds_stars). Titles are 8 preset whitelist entries granted
  automatically by cleared-level count (thresholds 0, 10, 30, 60, 120, 200,
  300, 420) — never player-entered. Win by stars first, then by time; all
  equal is a draw. Duel games fail at 3 mistakes, no resume, no lesson
  interception. A duel clear follows the same path as a normal clear (writes
  level progress, gallery, coins, stats, achievements) and additionally
  records duel stats plus the duel achievements. No duel-only bonus rewards.
- Puzzle: the pattern view's first row is column labels, first column is row
  labels, A1 is the top-left bead. The color-number table is ordered most-
  used first. Uncollected pictures draw only a grey outline — no color
  numbers or counts. Saving a pattern poster to the album goes through the
  poster builder plus an offscreen canvas export. Share links carry
  from=pattern&pictureId=….
- Save data: export/import go through the save-code and save-merge modules.
  Merging is idempotent and commutative. Old codes missing lesson and
  progress keys don't clear existing values. Feedback is not in the code and
  doesn't travel to a new device.
- Stats: record overview, top 3 stuck techniques (only naked and hidden
  singles count), best time per picture, this month's calendar cells.
  Makeup is free and unlimited; lighting a day writes dailyLog=2, doesn't
  restore streaks.

## Reference-build counterparts (pending suggestions — reference not touched)

The problems below are already fixed in the game build; the reference build
has the same logic. Whether to sync the fixes is a decision for the
reference build's owner — file each as a separate item in its handover
record; never fix in passing.

- Level-select quick-start: a finished tier replays its own last level
  forever. The game build changed it to cross-tier fallback (a finished tier
  falls back to the whole table's next level; only a fully cleared table
  replays the tier's last level).
- Gallery tap: an uncollected picture enters its level directly without
  checking the linear unlock chain. The game build blocks it (lock check +
  locked flag).
- Duel accept: enters the level directly without checking the lock. The game
  build blocks it (F1).
- Achievement completion: shows 100% at the old baseline while the banner
  contradicts it. The game build changed the denominator to the true total (F3).
- Whether the reference stats/lesson pages share the F2 "practice bypasses
  the gate" path was not checked. Whether the reference store has the same
  no-cap ticket inventory was not verified. Verify first, then fix by the
  same rule if confirmed.

## Reference version history (what the game inherited — summary only)

The reference build went through many small versions (technique lessons,
daily makeup, streak freeze, dark mode, coin double-reward, five rewarded-
video slots, achievement banner filtering, and more). The game inherits its
rules from the latest reference version: several hundred levels, dozens of
chapters, hundreds of pictures, 100+ achievements, and a green regression
suite. Don't copy the version history — copy the current rules above.
