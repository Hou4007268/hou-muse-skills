# WeChat mini-game development (hand-drawn Canvas Sudoku × pixel-art collection)

> Sanitized for publication. The original was written for one specific
> game (a Sudoku game where cleared levels light up pixel-art "bead"
> pictures). All game names, AppIDs, level/picture/achievement counts,
> version numbers, upload sizes, submission timestamps, filing numbers,
> personal paths, account names, device ids and dated revision history
> have been removed or replaced with placeholders. What survives is the
> transferable part: the design yardsticks (exact numbers kept), the
> unlock-chain and in-game-currency rules, the Canvas porting discipline,
> the build → verify → preview → submit pipeline, and the lessons that
> were paid for in real rounds — rewritten without dates, names or
> project history. Suggested published name: `canvas-minigame-sudoku`
> or, for the yardsticks alone, `minigame-design-yardsticks`.
>
> How to use this file: the numbers in "Design yardsticks" are the
> tested standard — check the table before estimating any size. The
> worked examples (level counts, coin prices, income totals) are from one
> game and are marked "example"; substitute your own constants and
> recompute. If you adopt this skill for a different game, keep the
> yardsticks and the red lines, and rewrite the "Example game profile"
> section for your game.

## Trigger conditions

- The user asks to change the mini-game, fix UI, review it, add a
  feature, send a preview, publish, or handle platform filing — use this
  skill first, then act.
- Any change inside the game's source tree follows this skill; don't
  re-derive the rules from scratch.
- The reference implementation (in the original setup, a separate
  tool-category version of the same game) is read-only对照: port from it,
  never edit it. If your project has such a reference build, the same
  rule applies — the reference is the design standard and the logic
  source; the game is the only product line.

## Read before starting

- Read the project's BUILD_LOG in full and its README, then the parts of
  the reference implementation's handover record relevant to this change.
- Before a UI review, read the two audit reports (a full audit and a UI
  audit) and `references/design-yardsticks.md` — most size questions
  already have an answer in the table.
- After the change, write it back into BUILD_LOG (new section) and the
  README. A suggestion only counts once it is written into BUILD_LOG or
  the handover record, with a status: adopted / pending / rejected with a
  reason. Problems in the reference build are recorded as pending
  suggestions only — never fixed in passing.

## Example game profile (replace with your own)

- Genre: Sudoku × pixel-art collection, hand-drawn Canvas, no engine.
  Scale in the example game: several hundred levels across dozens of
  chapters, hundreds of collectible pictures, 100+ achievements,
  thousands of puzzles plus practice puzzles.
- Account: personal entity, ad-only revenue (rewarded video), no virtual
  payments, no in-app purchases, no stamina system.
- Source lives in the dev VM (`~/<your-project>/`); the build machine
  holds the official project directory (`~/<your-project-path>/` on the
  build machine). The reference build is a separate read-only tree.
- Scenes (15 in the example): lobby, level select, play, lessons,
  gallery, stats, achievements, store, more, practice, save-data,
  feedback, duel, puzzle, plus a calendar inside stats. The store
  scene's file is `store.js`, registered name `inbox`.
- Framework in `js/canvas/` (renderer, input, draw, scene, audio,
  bootstrap, theme); entry is the root `game.js`; the single source of
  truth for the game name and version is one version file
  (`js/gameVersion.js`). Change the version in exactly one place.
- Filing: the example game went through the platform's multi-step filing
  (step 2 submitted, ~10 working days for review; step 3 needs an SMS
  verification code after step 2 passes). Filing copy and filing
  screenshots are frozen once submitted — think before changing anything
  they describe.
- Share images are 5:4 (example: main share image 650×520, duel share
  image 500×400 — verify the real file dimensions, don't trust the
  filename). The update prompt is a singleton: on launch it hooks the
  platform's update manager, shows "new version downloaded, restart to
  apply" with "restart now / later" once, and toasts on download failure.
  Screen size reads `getWindowInfo` first, `getSystemInfoSync` only as a
  fallback.

## Design yardsticks

- Design width 750 units; on a 390px-wide phone scale is 0.52, so
  1 unit = 0.52 CSS px.
- Every tappable element: visual height at least 85 units. 44px is the
  floor, not the target. Top-bar pills are a uniform 88 high. A hit area
  may be larger than the visual, never smaller.
- Contrast per WCAG AA: body text 4.5:1, large text 3:1. Deepen the brand
  color until it passes; don't switch color families. The palette lives
  in exactly one place (`js/canvas/theme.js`), all themes changed together.
- Short pages: fill them with content first (add a real block, or make
  existing blocks bigger/thicker); spacing only gets small even splits
  (`draw.cappedGaps`, at most +12 per gap). Never just stretch the spacing
  to fill the screen — in the example game a stretched lobby left a
  ~270-unit empty gap and was rejected as "stretched dry and boring".
  Never just vertically center the whole content.
- Numbers passing ≠ looking good: smoke tests verify logic and sizes
  only. A full-green suite (example: 156/156) still got the lobby and
  level-select sent back for looking wrong. Before sending any preview,
  judge the screenshot with "does this look comfortable?" — composition,
  density, is there a picture. Audits judge numbers AND look, never size
  alone.
- The pictures are the point: the game is about collecting pixel-art
  pictures, so the lobby must show a picture. A lobby of only text and
  buttons is wrong. A "next picture" block is how this rule lands.
- Port the reference build's layout intent, not just its sizes: copy why
  it is arranged that way — which block is the lead, how much information
  fits on one screen. Density has a ceiling: past it, cut content or
  paginate, don't pile up.
- Hint bars are overlays, not layout: they must not push the number pad
  or toolbar around mid-action.
- 9×9 candidate small text: coefficient at least 0.26, bold, ink color.
  The cells are already at their physical limit and can't be enlarged.
- Icons: one hand-drawn line set, stroke follows weight (400 → 1.5px,
  700 → 2.5px), no emoji. Some glyphs render as tofu on real devices —
  verify on-device, don't assume.
- Nested corner radii: outer radius = inner radius + padding; past 24px
  padding or asymmetric padding, treat them as two independent surfaces.
- Safe area: every scene draws from `topInset`. Example values: a
  Dynamic-Island phone has topInset 118, bottomInset 66. Toasts sit at
  design height − bottomInset − 170.
- The full number tables are in `references/design-yardsticks.md`. Check
  the table before changing a size — never estimate.

## The reference build is the design standard

- Port the reference build's exact sizes, not an approximation. In the
  example game a lobby estimated by eye came out ~150 units short of the
  reference and was rejected on sight; it had to be redone item by item
  from the reference stylesheets.
- Before porting, read the reference page's implementation — markup,
  styles and logic together — and align values, spacing, shadows and
  gradient angles.
- Only two deliberate deviations are allowed, and each must be recorded
  in BUILD_LOG with its reason (in the example: the coin pill, because
  the currency balance must always be visible; and a deduplicated main
  button subtitle, at the user's explicit request).
- Don't force-port what Canvas doesn't have. No flex layout — compute
  baselines by hand (line height ≈ 1.4). No scroll mode — long lists
  become pagination or collapsing sections. No pinch events — zoom is
  tap-to-enlarge plus drag. No native nav bar — draw the title row
  yourself and keep topInset.
- The reference build's house rules are in `references/tool-version.md`;
  follow them when porting logic.

## Workflow

- Edit code only in the dev VM. Don't touch the build machine's files
  directly, don't touch the reference build, don't submit anything to the
  platform.
- After every file change run `node --check`. For every fix, add a
  regression assertion to the smoke test and keep the suite green before
  continuing.
- Package into a zip, record its byte size and md5.
- Transfer to the build machine through the file channel (`files.write`
  with a relative path under the VM home; files under `/tmp` must be
  copied into the workspace first). After writing, upload the build
  machine's file back and compare md5 byte-for-byte — a tool "ok" alone
  doesn't count.
- Push-new-version flow: version → build-machine sync → upload →
  platform-backend check (submission waits for the user's confirmation).
  Change the version in the one version file only. Sync by listing changed
  files by mtime/content and writing each back with md5 round-trip
  verification (all files must verify, not just most). Upload from a fresh
  clean terminal on the build machine with the platform CLI
  (`upload --project "<build-machine project dir>" --version <same as the
  version file> --desc "<one factual sentence>" --info-output ~/<version>-info.json`;
  use home-directory paths for CLI outputs, `/tmp` paths can fail).
  Accept the upload receipt only on `✓ upload` + AppID + TOTAL byte count,
  then confirm the new dev version appears in the platform backend's
  version management. The backend session expires — re-login by scanning
  the code when it does (login QR codes expire; capture one only when the
  user is ready to scan). **Never report an upload as successful before
  the backend shows the new version.** Re-uploading the same version
  overwrites the dev version directly (no version change needed) and is
  much faster than a first upload; reconcile the TOTAL byte difference
  against the changed files (audio and test-assertion bytes count;
  scripts/docs don't enter the package).
- On the build machine, open the project with the platform CLI and
  compile — zero errors before any preview. "Zero errors" means zero
  items in the problems panel plus no project errors in the build log:
  red console text whose stack is entirely inside the devtools app bundle
  is the tool's own internal error, not a project error. The devtools
  resource tree doesn't refresh on external changes — trust the terminal
  `ls`, not the tree.
- Screenshot-verify (looks comfortable first, sizes second), then send
  the preview QR code. Preview codes expire in ~25 minutes — only send a
  fresh one when the user says they're ready, never in advance.
- Channel failures, terminal operations and version-bump details live in
  `references/workflow-mac.md`. When something breaks, check that file
  first instead of hammering the same command.

## Red lines

- Don't touch the coin economy. Prices, caps and payout tables come only
  from the currency constants file (`js/coins.js`); never hand-write a
  number in a scene. No second currency, no stamina, no selling perfect
  badges or achievements, no locking pictures behind coins.
- No rewards for sharing: the platform bans incentivized sharing —
  "share to get coins / unlock" in any form is out, including in copy
  (the same ban list as the project's other mini-games). Rewards come
  only from play itself (first wins / win streaks / achievements). A
  newcomer welcome gift is not a share reward: it is given once on entry
  regardless of channel (example: 100 coins, once, guarded by a save
  flag and a whitelist entry; only for a fresh save with no cleared level
  and zero coins).
- Don't touch the save structure. New fields go through the save-merge
  whitelist first, or a save-code import will wipe them (the feedback
  queue was lost exactly this way once).
- Don't change filing copy. The scenes, gameplay and the three systems'
  filing descriptions plus the filing screenshots are submitted — a
  change can make the filing materials false.
- Don't fake state. A cloud-sync row reads the real `enabled()` value —
  unconfigured means "not enabled". A feedback submission is "queued
  locally for sync", never "delivered".
- Don't regress fixed audit findings (F1–F7 in the example) or the UI
  batch fixes (U1–U15). Their regression assertions live in `tests/`.
- Problems in the reference build are recorded as pending suggestions
  only — never fixed in passing.

## Unlock chain and economy

- Unlocking is one linear chain over the whole level table: level 1 is
  always open; every other level needs the previous one cleared.
- Every entry point checks the lock itself — the play scene has no central
  guard. Level select rows, gallery "go play", duel accept/result,
  lesson gates, stats "practice", and any new entry: a missing check is
  an open hole.
- A locked entry only shows a hint and never enters the board. Buttons go
  grey with copy like "clear the previous level first".
- The full economy table is in `references/locks-economy.md`. Read it
  before touching any economy value. Headlines from the example game
  (all example numbers — recompute for your game): first-clear payouts by
  grid size and difficulty tier; replays at half price rounded down,
  minimum 5; perfect clears +50%; a deep sink (flash-card frames) far
  larger than a typical player's lifetime surplus, deliberately; one
  rewarded-video "double reward" per clear, shown ~600ms after the clear
  reveal, the biggest coin faucet and only obtainable by watching an ad;
  practice games earn 0 coins, no doubling, no stars, no pictures, and
  write nothing to levels/gallery/stats/achievements/calendar/streaks.
- Five rewarded-video slots, all voluntarily triggered (hint, revive,
  makeup, freeze, double). No splash ads, no interstitials, no in-app
  purchases, no stamina. Prices and caps come only from the currency
  constants file.

## Lessons that were paid for (generic form)

- Parallel workers can land on the same scene at once — compare timestamps
  and content before merging, never overwrite blindly. Smoke tests share
  one async scope — don't collide new test variable names with old ones.
- Clear the hit table before re-registering it on a scene switch, or old
  hits land in the wrong place.
- Smoke-test stubs for platform APIs (safe area, offscreen canvas, share,
  clipboard, keyboard) must be filled in as needed. A missing stub gets a
  stub — never change production code to satisfy a test.
- Save-code import doesn't validate level ids or broken chains, by design.
  Normalizing after import needs an agreed rule first — don't improvise it.
- Calendar / makeup assertions must not use "today": at the start of a
  month there are no past days, so the makeup target list is empty and
  the button copy flips. Run date-dependent tests against a fixed
  mid-month date, and cover both the empty and non-empty branches.
  The flake window is the first few days of a month, not just day 1.
- Don't use cold recognition to judge artwork: at thumbnail size a vision
  model can't tell small pixel-art pictures apart — even known-good
  reference pictures fail the same test. Judge with named review (the
  pattern name is visible in the game, as in real use) plus human visual
  review at full and small size. Blind tests are a reference only, never
  the acceptance gate. Keep artwork manifests uniquely named per group
  and small-image filenames in one convention.
- Before renaming or swapping artwork, check id AND display name across
  the whole picture table, not just within one category — near-collisions
  across categories are the ones that slip through. Render a new picture
  to PNG and visually review a few versions before finalizing; don't judge
  from the character table.
- After changing pictures, re-run the art-asset page builder and check
  the gap list: count duplicate names across the whole table (a
  same-category count understates it); count level references including
  daily levels (counting only the level table under-reports); multi-block
  large works occupy several level slots each — don't count blocks as
  pictures.
- For VM headless screenshot self-checks: bundle first, then shoot — the
  shooter only reads the bundle, so a stale bundle means reviewing old
  art. Re-shooting a scene overwrites the old image — copy the old one
  aside first if you need a before/after. When measuring text width in a
  narrow band, exclude badges, arrows and neighbouring lines, and
  cross-check with a real canvas `measureText`: a font's ascent metric is
  not the ink top, so compute gaps from ink.
- Paginated-list assertions are date-dependent too: early in the month
  there may be only one page — treat "can't test multi-page" as a skip,
  not a regression to fix in production code.
- Before changing a whole palette, compute every contrast ratio first:
  page, card and pill backgrounds sit on the 4.5:1 line and can't move
  freely, and some palette values have assertions pinning them. Compute
  ratios for the actual combinations (text on the surface it really sits
  on), not for single colors in isolation — a value that passes on a card
  can fail on the page background. If a proposed value breaks the line,
  don't use it; record the decision.
- In strict-mode test files, a helper defined inside one block isn't
  visible to a later section — give a new section its own copy of the
  same-rule algorithm instead of moving the original's scope.
- Shared drawing helpers are used by many scenes: changing how a bead is
  drawn affects every scene that draws beads — gate shadows and holes by
  radius (small thumbnails stay clean), and keep scene-specific options
  (like board pegs) opt-in so other scenes keep their default behaviour.
- True-frame assertions for one drawing change can live in more than one
  test file — change them together, or the other file fails. The same
  applies to count assertions when a shared helper is migrated (toast /
  button migrations change `onAccent` / `draw.text` counts): grep the
  counts and re-run the whole suite after a migration.
- Don't trust per-pixel sampling of video frames for reference colors:
  small beads plus compression land on blended colors. Set reference
  colors by eye plus existing brightness anchors.
- A drawing helper that restores a style after stroking can pollute a
  style sequence used for ordering assertions — don't assert draw order
  through a style sequence when a restore step injects the same value.
  And when two tokens share one hex value, look color values up by
  purpose, not by value alone.
- New token values in uppercase hex can trip format assertions that only
  accept lowercase — use lowercase hex, or confirm the format assertions
  accept uppercase first.
- Save-export codes are sticky state: an export code generated in one
  test is still there in a later one, so a footer position differs between
  the with-code and without-code states. Assert both states; pinning one
  number breaks when the states merge.
- Don't hand-edit the short-screen driver file: generate the short-screen
  variant in memory from the original. When editing a driver chain,
  syntax-check the extracted script first — a swallowed closing brace
  fails the whole page with a timeout that looks like something else.
- After editing a palette, immediately print all its keys: an edit can
  silently swallow lines, and the failure then surfaces as crashes in
  unrelated test files. Palettes are shared constant tables — verify key
  completeness before running tests.
- Sample colors must be judged with what lands on them, not alone: a
  bright sample can still fail when an orange dot or border sits on it.
  The same applies per theme: a color that passes in the light theme can
  fail white text in the dark theme — compute every key's on-color
  contrast in every theme.
- Don't trust a platform stub for dark mode: the stub can report dark
  while the real toggle path is untested. Also verify by actually tapping
  the appearance switch in the app and checking the palette keys flip and
  flip back.
- Native components cover Canvas: a native button over a Canvas row hides
  the Canvas-drawn title, and neither a VM frame (whose stub button never
  draws) nor a direct probe of the drawing function can see the visible
  layer. Rows that stack a native component must be verified with a real
  device screenshot, pixel-checked. The fix is to make the native button
  a transparent tap layer and draw everything visible in Canvas.
- Verify share images by reading the real file dimensions, not the path
  or filename. When adding a share image, update the asset list (size /
  bytes / md5) and the code references together.
- When a dismissible bar is removed, unregister its hit area too — a
  cleared bar with a live hit entry will re-trigger its action from the
  same tap position. The same applies to any re-registered control:
  clear before re-registering.
- A save function that overwrites the whole progress record also
  overwrites appearance settings — set appearance after writing the save,
  not before.
- Adjacent arrows need hit-area math, not just visual margins: expanding
  each hit area to the minimum tappable size can make neighbours overlap,
  and the later-registered hit wins — tapping one arrow can trigger the
  next. After moving arrows, run the tap-the-arrow smoke test, not just
  a visual check.
- Shared-terminal crosstalk is real: a reply that lands in another task's
  terminal, a stale observation that falls back to another terminal, or a
  focus that drifted while you waited. Before typing, screenshot the
  prompt line and confirm it is empty and yours; after a wait, re-confirm
  focus before typing; if your text lands on someone else's unexecuted
  command, delete only your own characters (never clear theirs) and wait
  for a clean prompt. Long commands go in a script file; screenshot the
  input line before pressing Return.
- Platform-backend sessions expire: on expiry, re-login by scanning the
  code. Don't capture a login QR code in advance — capture it when the
  user is ready to scan.
- A remote-control channel can fail for input while observation still
  works and health checks still report healthy. Health OK ≠ input channel
  OK. When input is blocked everywhere and a channel repair doesn't help,
  route around it (in the example game: the cloud browser for backend
  work) instead of retrying the same action. For QR codes from a cloud
  browser: save the full page as PDF, render it, locate the QR block by
  dark-pixel density inside the login box (not the whole page), crop with
  a margin, and enlarge before sending to the user.
- A control session expiring mid-task doesn't affect commands already
  running in the terminal — reopen the session and look at the result
  instead of re-sending the command.
- File writes don't create directories: create the directory first, then
  write. A large-file write over a failing channel can need the repair
  twice — repair again instead of hammering the same command.
- A devtools process can go zombie (CLI reports the IDE port busy while
  nothing listens on it, launch fails with a system error, force-quit
  can't kill it). Don't burn repeated long timeouts re-running the
  preview — restart the build machine.
- A game-community editor may not accept synthetic clicks on its image
  buttons or file picker at all — that is a hard platform limit. Post
  text-only and add images by hand later; don't keep fighting the button.
  Its management list can also be stale after posting — refresh the whole
  page or search by title before concluding a post is missing.
- A submission form's engine list may not include "self-developed" as an
  option — look for a free-text "other engine" field at the bottom of the
  list. After submitting, a privacy-compliance reminder is expected:
  continue if the guidance is already complete; don't cancel. Privacy
  guidance only needs updating on the day ads are connected.
- For ad slots, follow the verified ad-placement checklist (in the
  example: interstitial rules — cooldown, not in early levels, not shortly
  after a rewarded ad, only after repeated failures on the same level,
  not shortly after returning, not for paying users; rewarded ads only on
  dynamic triggers, never unlimited; banners deferred for short sessions).
  The numbers are experience values, not platform rules.
- Multi-line text blocks need first-baseline assertions, not just bottom
  edge and row counts: a bottom edge can be exactly right while the first
  answer line overlaps the question. Assert the first line's baseline
  relative to the previous line's ink.
- Test-harness call logs may store plain strings, not objects — joining a
  mapped field yields "undefined" repeated, and the assertion silently
  passes wrong. Join the strings directly.
- Title/subtitle overlap must be computed from ink, not em boxes: a
  brush-style title with stroke plus a CJK full-em subtitle can overlap
  by ~18px while the em boxes look 8px apart. Fix by shrinking the title
  and moving the subtitle baseline, and regress with ink-arithmetic
  assertions. A cropped image that looks cut off may not be cut at all —
  verify with a probe plus pixel measurement before concluding.
- Frame-to-design coordinate mapping must be measured before measuring
  gaps: a frame's x/y scale can differ from the assumed 2×, and a scan
  window that includes a top-bar pill edge poisons every number. Measure
  the mapping from a real footer/border, then measure; scan only the
  title column.
- Renaming to avoid copying: if a feature name echoes a competitor's,
  rename it (example: a game renamed from a near-copy of a known title to
  its own name). The change is recorded in the log as history; old log
  sections stay as they are.
- Short-screen footer gaps must be computed from the ink top, not the
  baseline: a baseline gap that looks sufficient can already cross the
  toolbar's bottom edge in ink. Perf ceilings that cap the same residue
  must move with it.

## Every task ends

- Self-review this skill: if the workflow changed, patch the skill —
  only the parts that changed, nothing else. Record the change in a short
  maintenance note (what changed, no dates or names needed for the
  public copy).
- Write suggestion-type content into BUILD_LOG or the handover record
  with its status — unwritten suggestions don't count.
- A skill unused for over 1 week is marked silent, not deleted. Restore
  it when needed again.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [MonoGameBook Chapter 18, The Touch UI](https://www.all-the-johnsons.co.uk/Monogame/Chapter18_The_Touch_UI.html) for Sudoku touch design: 44 units is a floor, number pad below the board with a gap, tapping the same number twice erases, undo re-selects the changed cell, undo and redo share one history.
- [zTomz Sudoku](https://github.com/zTomz/Sudoku) for hints that explain the logic before giving the answer, four board themes, responsive layout, estimated time.
- [my-sudoku](https://github.com/BrandonMiller355/my-sudoku) for writing each difficulty tier as an explicit technique set, mobile-first.
- [sekika kaidoku](https://github.com/sekika/kaidoku) for a mobile number pad in five columns.

## Alternatives for better results

- Before changing UI, read the audit reports and references/design-yardsticks.md — most size questions already have an answer in the table.
- When unsure about an interaction, check MonoGameBook Chapter 18 first, then decide — don't invent gestures.
