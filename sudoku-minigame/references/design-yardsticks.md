# Design yardsticks (hand-drawn Canvas mini-game)

> Sanitized for publication. The numbers below are measured or computed
> values from one game — keep them as-is; they are the standard. Dated
> revision notes, user attributions, project names and per-round history
> have been removed. Section labels like "Round B" are kept only where
> they distinguish two palette generations; they carry no dates.

## Scale conversion

- Design width 750 units; on a 390px-wide phone scale is 0.52, so
  1 unit = 0.52 CSS px.
- Reference standards: Apple HIG 44×44pt, Material Design 3 48×48dp
  (spacing at least 8dp), WCAG 2.2 SC 2.5.8 AA floor 24×24px, SC 2.5.5
  AAA 44×44px.
- Conversion: 44px = 85 design units, 48px = 92 design units. This
  project uses 85 units as the floor for tappable elements.
- Contrast uses the WCAG relative-luminance formula: body text AA 4.5:1,
  large text (at least 18.66px bold, or at least 24px) AA 3:1.

## Tappable-element size table (390px phone, measured)

| Element | Design units | CSS px | Verdict |
|---|---|---|---|
| Back/music/pause pills (site-wide) | 40–47 high | 21–24 | Half the standard, must fix |
| Chapter switch « ‹ › » (level select) | 48×56 | 25×29 | Too small |
| In-chapter paging ‹ › (level select) | 44×36 | 23×19 | Too small |
| Hint-bar buttons (play/lesson) | 150×52 | 78×27 | Height short |
| Modal buttons (clear/pause/fail/block) | 260×72 | 135×37 | Slightly below 44 |
| Filter chips (gallery) | 48 high | 25 | Too small |
| Pager buttons (gallery/store/achievements) | 150×52–56 | 78×27–29 | Too small |
| Store buy buttons | 170–180×48–56 | 88–94×25–29 | Too small |
| Store confirm Yes/No | 44–48 high | 23–25 | Too small |
| Stats tabs (records/lessons/calendar) | 62 high | 32 | Too small |
| More-page switches (visual) | 96×52 | 50×27 | The row is the hit area (76 units ≈ 40px, close) |
| More-page radio circles (visual) | r18 | 19 diameter | The row is the hit area |
| Level rows (level select) | 84 high | 44 | Just passes |
| Toolbar 4 keys (play) | 84 high | 44 | Just passes |
| Number pad (play) | 104 high | 54 | Passes |
| Tier cards (level select/practice) | 150–160 high | 78–83 | Passes |
| Gallery cards | 196 high | 102 | Passes |
| 9×9 board cell | 75 | 39 | Physical ceiling, see note on candidates |
| 6×6 board cell | 113 | 59 | Passes |
| 4×4 board cell | 169 | 88 | Passes |

Fix: every tappable element's visual height at least 85 units, top-bar
pills uniformly 88 high, font 22 → 24, corner radii enlarged accordingly.
Visuals may stay compact, but hit areas must be padded larger (in Canvas,
register a rect larger than what is drawn — the Material pattern of a 24dp
visual with a 48dp hit area). Pure-symbol pager buttons like ‹ › need a
hit area of at least 88×88.

## Contrast measurements (LIGHT theme, measured)

- White text on brand orange `#ff8c42`: 2.31:1. Main button "start"
  white 36, clear-card "watch video, double reward" / "next level" white,
  stats orange big numbers (36 bold ≈ 18.7px, large-text AA needs 3:1,
  also failing).
- Orange text on white: 2.31:1. All pill text, "go solve", "next page",
  toolbar active state, gallery lit-category orange copy (22–24 ≈ 11–12px,
  body AA needs 4.5:1).
- faint `#b7bdc7` on white/warm-rice background: 1.79–1.89:1. Footers,
  sub-copy, locked notes.
- muted `#8a919f` on white: 3.17:1. All 20–22 sub-copy.
- gold `#a86b2a` on white 4.37:1 (near pass, usable for large text).
  tierText `#a8763a` on `#fdf1e0` 3.54:1 (small text failing). Dark theme
  muted 6.31:1 passes, faint 3.03:1 still fails.

Fix: don't change the brand color family, only deepen it past the line.
Orange text goes to a `#e06a00`-grade (verify ≥4.5:1 before fixing). White
text on orange buttons uses a deep-orange gradient (`#e06a00 → #c24e00`,
white contrast at least 3:1, still orange). faint/muted each deepen one
step (faint to `#8a919f` grade, muted to `#6b7280` grade); footers and
sub-copy pass 4.5:1 first. Dark-theme faint deepens too. Change the
four-theme palette in `js/canvas/theme.js` in one place; the whole site
follows.

## Palette generation 1 ("vivid + neon night")

- **Default light theme = "vivid B"**: page gradient cream → bright warm
  yellow (`pageTop #ffefc0, pageMid #ffe9a8, pageLow #ffe08a, pageBottom
  #ffd166`), cards pure white `#ffffff`, text deep brown-black (ink
  `#2b1a08`), accent bright orange-red (orange `#c2410c`, white-text
  button gradient `btnGradA/B #c2410c→#9a3412` unchanged), board pale
  yellow `#fffbe8` + dark brown text + bright selected/hint. Coin
  gradient, six difficulty-tier colors, board `#8f7a5c`, peg dots
  unchanged. LIGHT changed 35 keys.
- **Dark theme = "midnight neon"**: page deep ink-blue (`pageTop #0d1b2e,
  pageMid #0b1626, pageLow #091220, pageBottom #070e18`), cards dark blue
  `#16273f`, text white / pale blue-grey, accent bright amber (orange/gold
  `#fbbf24`), six tiers brightened, board dark blue `#101f33` white text.
  `btnGradA/B`, coin gradient, board `#8f7a5c`, peg dots unchanged. DARK
  changed 56 keys. High-contrast themes keep values, only recompute
  contrast. A third direction was not built.
- **Accent headroom is thin**: LIGHT orange `#c2410c` on pillBg `#fff3bf`
  is 4.64:1, on pageTop `#ffefc0` 4.53:1 — just over the line; pill copy,
  hint-bar secondary buttons, modal secondary buttons and gallery pager
  copy therefore still use ink, not accent. Orange on pageBottom `#ffd166`
  is only 3.59:1 — but no orange text sits on the page bottom (the footer
  is faint text at 4.69:1), so it is not a real pair; don't pin it as a
  regression.
- **One boardHint deviation from the sample**: the sample LIGHT boardHint
  `#fab005` gives orange dots/borders on it only 2.78:1, below the
  non-text 3:1 (stats missed-day dots + play hint-cell orange border, same
  issue); brightened to `#fbbf24`, orange on it is 3.10:1, ink on it
  10.03:1, and its separation from boardSel is 1.17, matching the earlier
  generation's 1.16. When adjusting a sample value, compute what sits on
  it, not just the single color.
- **Paper texture note**: `draw.drawPaperTexture` is warm-brown speckles
  (`rgba(138,109,59,0.03–0.06)`), tuned for a cream background; on a
  bright yellow LIGHT background it reads as faint warm speckle, not
  dirty; on a deep ink-blue DARK background it is nearly invisible, also
  not dirty. When changing a page background, look at a real frame first
  and only then adjust texture color/alpha.
- **Dark silhouette language weakened**: DARK silEdge `#5b7ba6` is blue-grey,
  not grey, so "grey = uncollected" reads weaker than before; accepted
  (collected items are color thumbnails, uncollected are still separable
  at a glance). — Later changed back to neutral grey `#6b7280`, see next
  section.

## Competitor-comparison palette round

- **Blue key (LIGHT)**: `pillBg #dbeafe`, `pillBorder #93c5fd`. ink/muted/
  faint on it 13.73/7.27/5.54:1, all pass 4.5:1; orange survives only as
  one non-text share icon (line icon), 4.24:1, passes non-text 3:1; coin
  gradient vs new pill background 1.28/1.77:1 (the coin is a gradient +
  outline object, not read against its background), outline gold `#8a5a1a`
  4.84:1. **Orange on the new pillBg is only 4.24:1, below body 4.5:1** —
  but no orange text sits on pill backgrounds (pill copy / hint-bar
  secondary buttons / modal secondary buttons / gallery pager copy all
  use ink), so it is not a real pair; it was removed from the ≥4.5:1 list
  and recorded. Next time the pill background changes, compute orange on
  it (4.5 line) and the coin gradient first, not just the single color.
- **Page bottom lightened (LIGHT)**: `pageLow #ffe9a8`, `pageBottom
  #ffe08a`. faint on the new page bottom 5.24:1 (better than 4.69:1 before);
  no orange text on the page bottom, no impact. Comparison conclusion: the
  problem wasn't vividness, it was a single warm hue + the brightest
  color at the emptiest page bottom + color not doing state work — fix all
  three together (lighten page bottom + blue key + color-as-state).
- **Chapter badge difficulty colors**: badge background =
  `DIFF_TIER_KEY[chapterDomDiff(chapter levels)]`; `chapterDomDiff` = the
  most frequent difficulty in the chapter, ties broken by tier order
  (easiest → hardest), empty chapter falls back to the easiest tier. Text
  color: LIGHT white (5.02–6.70:1 across six tiers), DARK dark `#0d1b2e`
  (6.26–10.37:1 across the brightened tiers); **white on DARK bright green
  is only 1.74:1 — DARK must use dark text** (high-contrast dark same dark
  text, high-contrast light same white text). Badge color matches the
  in-row difficulty text color — "color does state".
- **Navigation four colors**: gallery deep pink `#d6336c` / achievements
  deep gold `#b45309` / store deep green `#15803d` / more deep blue
  `#1d4ed8`. LIGHT on `cardBg2 #fff7d6` 4.29–6.23:1, all ≥3:1; **DARK uses
  brightened same-hue versions** (gallery `#f472b6` / achievements
  `#fbbf24` / store `#4ade80` / more `#60a5fa`), on `cardBg2 #1a2c47`
  pink 5.30 / gold 8.41 / green 8.06 / blue 5.52:1, all pass 3:1 — the
  earlier DARK values were only 2.10–3.04:1 (deep blue worst at 2.10:1).
  Don't use the bead primary colors for this (they score 1.47–2.96:1 on
  cardBg2, below the line).
- **Dark silhouette grey (DARK)**: `silEdge #5b7ba6 → #6b7280`. Vs DARK card
  background 3.11:1 (≥3:1); vs inner boardUnlit **2.60:1** (slightly below
  non-text 3:1 — passed only because a real frame was visually checked and
  the "next picture" outline in the dark lobby stayed readable). When
  copying a contrast number, check which color value it belongs to — a
  quoted 2.90:1 can be the old value's number.
- **Competitor palette measurement method** (a script in the project's
  research notes): downsample longest edge to 200px; vivid share = pixels
  with S>0.35; hue distribution counts only chromatic pixels with S>0.25,
  bucketed per 30°; background = median of medians of 8 edge sample
  blocks. **Pale second hues are unmeasurable this way**: a pale pastel
  second color (e.g. blue key `#dbeafe`, S≈0.14) falls below 0.25 and never
  enters the hue buckets — a measured light lobby frame showed only red
  14.5% + orange 85.5% in the buckets while three blue pills were visibly
  on screen. "No second hue in the buckets" ≠ "no second hue on screen":
  check pale second hues by eye or pixel sampling, never from bucket
  distribution alone.

## Lobby block heights (reference-build values, aligned item by item)

Reference lobby (markup + styles + logic): page margins 32, bottom 64.
Block heights in order: hero 56, stats bar 135, collection progress line
57, start-play 150, daily puzzle 171, quick nav 126, footer 64; gaps
24/20/20/20/24/36; total content height 903.

- Stats bar: diagonal gradient white → #fffaf3, border 1 #f3e7d6, radius
  20, padding 24 top/bottom, shadow 0 6 20 rgba(150,105,55,0.09). Numbers
  36/800 #ff8c42, labels margin-top 6, 22 #8a919f.
- Start-play: diagonal gradient #ffb443 → #ff8c42, radius 22, padding
  30/32, shadow 0 8 20 rgba(255,140,66,0.24). Title 36/800 white,
  subtitle margin-top 8, 23 #fff6ec. "Enter ›" 26/700 white, translucent
  white background, padding 12×20, radius 999, height ≈ 60.
- Daily puzzle: white background, border 2 #ffe0b8, radius 20, padding
  24/28, shadow 0 4 16 rgba(58,63,75,0.06). "Daily" badge 20/700 #ff8c42,
  background #fff3e6, radius 8, padding 4×12, height ≈ 36. Title 30/700
  #3a3f4b, tier chip 19/600 #a8763a, background #fdf1e0, border #f0d9b5,
  radius 8, padding 2×10, height ≈ 30. Subtitle margin-top 6, 22 #8a919f.
  "Go solve ›" 24/700 #ff8c42.
- Quick nav: diagonal gradient white → #fffaf3, border 1 #f3e7d6, radius
  20, padding top 20 / bottom 16, shadow 0 6 18 rgba(150,105,55,0.09).
  Icons 44, titles margin-top 8, 24/700 #3a3f4b. Store red dot top −6,
  right 28, 32/800 #f0653a.
- Footer: margin-top 36, two lines 21 #b7bdc7, line height 29, gap 6.
- Where no line height is written, use 1.4 (the music switch explicitly
  writes 1.4; other text line boxes are font size × 1.4, baseline = line
  box top + (line height − font size)/2 + 0.8 × font size). This conversion
  is an estimate — record it in the file header.
- Page background gradient stops are 0% / 240rpx / 560rpx / 100%; the
  renderer's beginFrame follows the same ratio.

Lesson: the first lobby was estimated by eye and every block came out
shorter than the reference (daily puzzle ~116 vs ~171, start-play ~118 vs
~150); total content height was only ~750 and a real-device look said
"too cramped". Before changing any page, read the reference page's
stylesheet first.

## Safe area

- `js/canvas/renderer.js` computeSafeInsets: topInset = max(safeArea.top,
  capsule-button bottom) / scale, rounded up, plus 4 units margin.
  bottomInset = (windowHeight − safeArea.bottom) / scale, rounded up.
  Without the platform APIs everything is 0 and nothing crashes.
- Dynamic-Island phone (390×844, scale 0.52): topInset 118, bottomInset 66.
  All 14 scenes draw from topInset; hardcoded duel coordinates changed to
  topInset + offset; modal lower bound is Math.max(topInset, …); toasts sit
  at designHeight − bottomInset − 170.
- 667px short screen (SE-class, safeArea.top 20, scale 0.5): the real
  device values are safeArea.top 20, scale 0.5, topInset **116**,
  designHeight 1334, bottomInset 0, usable bottom **1334**. Page footers
  must end ≤1334 with ≥8 units spare (a lessons list at 1326 follows this
  rule; `cappedGaps` only distributes slack above 8). More page 1333,
  level select 1155 (667px) are fixed; achievements 1294, lessons list
  1326, lesson detail 1274–1322, feedback empty state 1324, mascot picture
  1258, save-data 932 are all inside budget. **Don't defer this as "needs
  scrolling"** — all six pages were fixed with pagination / row heights /
  short-screen branches / combined compression, no scrolling added.
- **Centered single-line copy must be verified with true text width**
  (CJK 1em, ASCII 0.5em): a stub that measures `length×12` under-measures
  Chinese by ~15% — a 5-label feedback row measured 750 true vs 1 row in
  the stub, 2 rows on a real device (+52). A 36-character save-data footer
  is 792 true width, cropped 53 on each side — also invisible to the stub.
  Before fixing any centered single-line copy, compute its true width first.
- **Pagination is the first choice for 667px overflow**: achievements page
  size 9→7 (1534→1294), duel 12→10 rows are precedents; row height /
  section gaps / card height are the second choice. Short-screen branches
  (only on 667px, high screens untouched by a single pixel) fixed lesson
  detail: demo board 75→64 (floor 56), variant strip 48→40, number pad
  104→96.
- **Short-screen branch rules for the three leftover pages**: branch
  uniformly on `designHeight <= 1400` (same threshold as the lobby),
  high-screen numbers untouched. **Duel**: short screen 7 rows/page
  (8 rows still overflow by 10), full-progress page count 52→74, footer
  1260/1292; high screen still 10 rows, 52 pages. **Feedback**: short
  screen FAQ collapsed by default (0 rows + a "view all (6)" entry;
  3-row state 1444→1260); when the FAQ expands on a short screen the
  submitted list hides temporarily (returns on collapse); FAQ rows 46→42.
  **FAQ answer baseline**: first answer baseline = question row height +26
  (high screen 72, short screen 68), first answer top 8px below the
  question text bottom; the old baseline collided with the question's
  middle baseline by ~12px — a bug on high screens too, caught only by
  adding a baseline-difference assertion (42).
- **Sticky state belongs in assertions**: a save-export code is not cleared
  on entering the save page, so a footer that is 932 without a code is
  1026 with a 5-row code — assert both states, never pin one number.

## Short-page stretching

Short pages left the lower screen empty (measured): lobby 37%, lesson list
47%, duel 37%, gallery detail 34%. Contrast: level select bottom at
93–96%, more page 95–98%, play 9×9 bottom 77–85% — those pages are full.
So it isn't the phone being too tall; short pages weren't stretched to
screen height.

Fix: stretch to screen height; usable height = designHeight − topInset −
bottomInset; short pages distribute the remainder with elastic spacing.
Lobby block gaps 20–24 split the remainder evenly, lesson rows 104→124
plus a "what this lesson covers" line, duel rows gain a recent-duel zone,
gallery detail enlarges its big picture. Don't just vertically center the
whole content — titles deliberately hug the safe area; centering detaches
the top bar from the content. Implementation is
`draw.elasticGaps(baseGaps, slack)` (slack ≤ 0 returns base gaps unchanged;
short screens don't get tighter).
- **Correction: the lobby no longer stretches** — user feedback was "hard
  stretched, boring". It went back to reference spacing plus one 348-high
  "next picture" content block (300×300 large image + name + source +
  action; tapping the whole block opens gallery detail), with remaining
  slack split by `draw.cappedGaps(baseGaps, slack, cap=12)` (at most +12
  per gap; lobby bottom 1517, largest gap 48). Lesson/duel/gallery-detail
  stretching was changed the same way in the same audit round (cappedGaps
  + lay out by content, see below).

## Hint bar and candidate text

- Hint bar appearing used to take 88 + 12 = 100 units of layout space,
  pushing the number pad, toolbar, auto-row and footer signature down 100
  units, then jumping everything back when it closed. A player tapping a
  hint had the toolbar move 52 CSS px out from under their thumb. Fix:
  the hint bar is an overlay, excluded from the layout's y accumulation;
  number pad and toolbar stay fixed throughout. Same for the lesson
  hint bar.
- 9×9 candidate text: size = floor(cell × 0.2); at cell 75 units the
  candidates are 15 units = 7.8 CSS px — blurred on a real device. 6×6 is
  11.8px, 4×4 is 17.6px. Fix: coefficient 0.2 → 0.26 (≈10px), bold,
  color muted → ink, wider line spacing. The cell itself (75 units =
  39px) is near the physical ceiling and can't grow.

## Icons and corner radii (Canvas equivalents of standard UI practice)

- Icons: one hand-drawn line set, drawn as Canvas paths. Stroke follows
  weight, 400 → 1.5px, 700 → 2.5px. Uniform 44 units, one line width, one
  color (ink or orange). Don't mix emoji and text. Replace the "···" and
  "∞" glyphs first; use the word for "infinite" or draw an infinity path.
- Nested corner radii: outer radius = inner radius + padding + border
  width. Past 24px padding or asymmetric padding, treat them as two
  independent surfaces with their own radius tokens.
- Shadows make hierarchy, borders make structure. Don't draw a 1px ring
  with box-shadow pretending to be a border. Toolbar state uses only the
  single strongest signal, never stacked weak signals.

## Palette generation 2 ("HoneyGB pale base, bright buttons")

- **Anchor first**: before writing code, lock "60% main base + 30% material
  mid-grey + 10% accent color" proportions + physical material words +
  explicit banned colors; don't tell the model "premium feel" — give
  material names + proportions + banned colors. This generation's anchor:
  **60% main base** = HoneyGB pale base (page gradient `#fefbe9→#f6e3a0`,
  S 0.08→0.35 + white cards `#fffdf5/#fffef9`); **30% material mid-grey** =
  bright gold buttons (`#ffc53d→#ffba18`) + warm-grey paper
  (`pillBg #fdf3d7`, trackBg, rowAlt, pale board); **10% accent** = plum
  purple second hue (LIGHT `#995F8D` / DARK `#AD71A1`, deepened second-hue
  pass; old grey-purple `#877286`; card borders / silhouettes / dark card
  backgrounds). Material words: **warm paper, honey, beeswax** — the base
  is warm paper not pure white, the button is honey gold not orange-red,
  the border is plum-purple outline not black line. **Banned colors**:
  fluorescent purple, neon green; medium-saturation yellow as a large-area
  background (a page bottom at S 0.60 is banned — this generation's page
  bottom `#f6e3a0` at S=0.35 is pale honey, not in that class); pure black
  text (ink is dark purple-grey `#3e3a42`); large areas of high-saturation
  orange-red. Note: the anchor was written after the code in the original
  round — the existing values were verified against it and no token changed
  for the anchor; from now on, anchor before coding, never tune single
  colors after the fact.
- **Skeleton**: Lospec HoneyGB + Radix amber. LIGHT changed 34 keys, DARK
  38 keys (each including a new `btnText`); six difficulty-tier colors,
  success/failure colors, coin gradient, board `#8f7a5c`, peg dots unchanged.
  High-contrast themes only add `btnText #ffffff`.
- **Three background tiers, no middle state**: page gradient (pageTop/Mid/
  Low/Bottom) + card background (cardBg/cardBg2) + pill background (pillBg)
  are three distinct lightness tiers — no fourth tier wedged between them
  that can't be told apart. Measured: page top `#fefbe9`, card `#fffdf5`,
  pill `#fdf3d7`, page bottom `#f6e3a0`, each separable.
- **Buttons differ by saturation / hue, not brightness**: the main button
  bright gold (S 0.76–0.91) is the most saturated thing on the page;
  secondary buttons use pill background + ink text (S≈0.1); disabled state
  uses `disabledBg #f3ead3` + `disabledText #5e5766`. Main and secondary
  must never differ by one degree of brightness only. White text only on
  dark surfaces — white on bright gold is only 1.58:1, so every white
  glyph/icon on a btnGrad surface goes through `btnText` (LIGHT `#4f3422` /
  DARK `#3e3a42`, 7.21/7.04:1); orange surfaces split by theme: LIGHT/high-
  contrast orange `#92400e` is dark, white 7.09:1 still uses `onAccent`;
  DARK/high-contrast-dark orange `#ffc53d`/`#fbbf24` is bright gold, white
  only 1.58/1.67:1 — appearance-chip selected states pair text to surface
  per theme via `chipSelText` (see "Surface decides text color"), never
  one blanket rule (LIGHT btnText `#4f3422` on deep orange `#92400e` is
  only 1.60:1; high-contrast-dark btnText `#ffffff` on bright gold
  `#fbbf24` only 1.67:1).
- **Cards are bounded by borders**: white cards don't rely on background
  difference — when card and page bottom are close (`#fffdf5` vs
  `#f6e3a0`), the card border (`cardBorder #995F8D` plum, deepened second
  hue; old warm-grey border `#d8c9a3`) + radius + shadow define the card;
  never drop the border, or the white card melts into the background.
  Deepened border vs white card 4.80:1 (old 1.64:1).
- **Second hue only on buttons / states / top bar**: plum purple (LIGHT
  `#995F8D` / DARK `#AD71A1`) appears only on card borders, silhouettes,
  dark card backgrounds and state colors — never as a large-area
  background. Pale second hues are unmeasurable in hue buckets (pastel
  colors below S 0.25 never enter them, see the competitor round) — check
  by eye or pixel sampling. **Root cause**: at first landing, the light
  theme had no second-hue keys at all — the grey-purple lived only in 8
  dark-theme keys, and the light second hue survived only in text
  (ink/muted/faint, S 0.06–0.16) and the silhouette outer ring. After the
  deepening pass, 5 light keys and 8 dark keys carry plum. Bucket share
  ≥10% still isn't reached (light 3.0%/4.7%, dark 7.9%/9.0%): thin border
  lines get wiped in 200px thumbnails; the only real surface in the
  buckets is silhouette stars — reaching 10% needs a purple "surface",
  not another round of key tuning.
- **Dark theme**: dark purple-grey base (`pageTop #241e26→pageBottom
  #17111a`) + plum-bordered cards (`cardBg #332c3a` / `cardBorder #AD71A1`)
  + bright gold buttons (`btnText #3e3a42`); DARK silEdge/cardBg 3.62,
  silEdge/boardUnlit 3.85 (≥3:1; the earlier 2.60 note is closed). The dark
  play-page board frame / bold grid lines / filled-key borders follow the
  plum (DARK boardBorder/boardGridBold/padDoneBorder same change); the
  light play page is unchanged.
- **btnText class extension**: the sample covered 12 places (lobby/play/
  level-select); the whole site has 20 more white glyphs on btnGrad
  surfaces (lessons/store/achievements/stats/feedback/duel/gallery/puzzle),
  white on them 1.58:1 — all changed to `btnText||onAccent`, 32 places in
  total; unlocked-achievement badges on btnGrad surfaces included (where
  "badges still use onAccent" conflicts, the surface wins — a badge on a
  btnGrad surface uses btnText; chapter badges on difficulty colors keep
  their own rule). Page-picker current page and toast / foil-gold surfaces
  (foilGrad white 4.92–8.45) are untouched; the more-page appearance chips
  use `chipSelText` (see next section), no longer "orange surfaces
  untouched".

## Surface decides text color

- **Look at the surface first, then pick the text color**: a string sits
  on a specific surface — compute its text color against that surface per
  theme. Don't trust a brief's claim about which surface it is, and don't
  apply one surface's text token to another surface. Lesson from a real
  round: a brief said an appearance-chip selected state sat on btnGrad;
  the code's surface was actually `PALETTE.orange` — the brief was wrong,
  the code was right.
- **btnGrad surfaces always use `btnText`**: white text/icons on the main
  button gradient (`btnGradA→btnGradB`) all go through
  `PALETTE.btnText || PALETTE.onAccent`, 32 places; LIGHT 7.21/6.65:1,
  DARK 7.04/6.51:1.
- **Chip selected state sits on orange — pair text to the orange surface
  per theme**: new token `chipSelText` (same key in all four themes, 67
  keys): LIGHT `#ffffff` (surface `#92400e` deep orange, 7.09:1, no
  regression), DARK `#3e3a42` (surface `#ffc53d` bright gold, 7.04:1,
  same dark text as the btnGrad surface), high-contrast `#ffffff` (surface
  `#92400e`, 7.09:1), high-contrast-dark `#3e3a42` (surface `#fbbf24`
  bright gold, 6.66:1, same dark text as DARK btnText). Full table
  (selected surface × white / btnText / chipSelText): LIGHT 7.09 / 1.60 /
  7.09, DARK 1.58 / 7.04 / 7.04, high-contrast 7.09 / 7.09 / 7.09,
  high-contrast-dark 1.67 / 1.67 / 6.66 — **don't blindly switch to
  btnText**: LIGHT btnText `#4f3422` on deep orange `#92400e` is only
  1.60:1 and high-contrast-dark btnText `#ffffff` on `#fbbf24` only 1.67:1;
  DARK and high-contrast-dark must pass 4.5:1. The appearance-row selected
  state uses `PALETTE.chipSelText`, unselected still ink; the more-page
  `onAccent` count drops accordingly.
- **Same surface, same token (page picker)**: the page-picker current page
  is also an orange surface, same as the appearance-chip selected state —
  reuse `chipSelText` directly, don't mint a second token with the same
  value; non-current pages still use ink.
- **Puzzle coordinate letters sit on the board, not on a text token's
  theme**: coordinate letters sit on `artBoard #8f7a5c` (mid-lightness
  brown, same in all themes) — faint in two themes is only 1.41/1.56:1,
  white 4.11:1, ink ~1.9:1, none reach 4.5:1. Fix by giving the board its
  own color, not by picking a "dark-looking" existing text token: new
  `coordText #140d06` (very dark warm brown, not pure black — the anchor
  bans pure black text), 4.68:1 on the board; new colors go through
  theme.js as tokens, never hardcoded in a scene.
- **Switch tracks are their own surface — don't reuse orange/trackBg**:
  off-track and on-track get their own tokens — `switchOff` (off-track vs
  card ≥3:1: LIGHT 3.39 / DARK 3.36 / high-contrast 4.54 /
  high-contrast-dark 4.69) and `switchOn` (on-track vs card ≥3:1, white
  knob on it ≥3:1; DARK on-track `#ffc53d→#d97706` deepened, white knob
  3.19:1). `trackBg` is untouched (still the progress-bar background);
  `orange` is untouched (still a text/state color). The white round knob
  is a shape, not text — the "no contrast requirement" exception stands,
  but the track must be visible and the knob separable from the track.
  Decided by computation between two options: "deepen the on-track" beat
  "make the knob dark" — a dark knob on the new off-track is only 2.78:1
  (the knob must be separable from both tracks); a white knob is cleaner
  in all themes.

## Sample-round icon rules

- **Share = standard shape + text**: the share icon uses only the iOS-style
  tray + up arrow (tray U-shape 3 lines + arrow 3 lines), never three
  connected dots — at small sizes dots read as a small arrow or play
  button. Any button with a share action needs a text label: lobby pill is
  orange icon 28 + "Share" ink text 24 (icon x+32, text x+56, height 88,
  width by measured text 122); win-page share button is icon 24 + gap 10 +
  text, block-centered (on the bright-gold surface it uses the dark btnText
  color: white on bright gold is only 1.58:1, icon and text the same dark
  color, no longer white icons) (icon center `cx − tw/2 − 5`, text center
  `cx + 17`, icon left edge must not be clipped by the button edge). Icons
  on pillBg follow the non-text ≥3:1 line (orange 4.24/8.41), text follows
  body ≥4.5:1 (ink 13.73/12.26).
- **Coin face**: a single-stroke symbol on the coin — four-point star
  (outer diameter h*0.55, inner h*0.20, 8 alternating vertices) + inner ring
  r=h*0.68, stroke 2.5 (a 1.5 gold edge blurs at small sizes); star color
  5.40/3.91:1 against the gradient ends; a 22-size star diameter 12.1 units
  ≈ 6.3 CSS px is the floor — verify readability on an enlarged real frame
  before passing; don't put a Chinese character on it (too small to read).
- **More-page colored row blocks**: each row's icon sits in a 56×56 rounded
  block (r16, block x+14, icon 32 centered in the block), one color per
  function (four nav colors + community purple `#7c3aed` / lessons teal
  `#0e7490` / achievements pink `#d6336c`, same rule as the nav four colors);
  light theme white icon glyphs (white on blocks ≥4.5:1, lowest achievements
  pink 4.62), dark theme brightened blocks + dark text `#0d1b2e` (dark text on
  brightened blocks ≥4.5:1, lowest 6.53; white on brightened green `#4ade80`
  is only 1.74:1, below the line); blocks vs card background ≥3:1 (LIGHT
  4.62–6.70 / DARK 5.08–8.05, recomputed after the DARK card background
  change).
- **Single-line titles vertically centered**: a row without sub-copy uses
  `baseline:'middle'`, baseline row-center +1, inside the existing row
  height; no description added, no row height changed; rows with sub-copy
  use title +28 / sub-copy +54 / chevron unchanged. Note: this rule only
  governs the Canvas-drawn layer — a row that stacks a native button can
  still show its title pinned to the top on a real device (see next rule);
  such a row now uses the two-line branch instead.
- **Real-device screenshots are the acceptance standard**: VM frames and
  real-device rendering can take different branches — a community row stacks
  a native game-club button: the VM stub button never draws and a smoke
  probe of the draw function only verifies the Canvas layer, so both passed
  "centered" while the visible title on a real device was the native text
  pinned to the row top (ink center 21.6 units above the row center).
  Assertions on code alone are not enough: any row stacking a native
  component must be verified with real-device screenshot pixels (title ink
  center vs row center, card borders/corners still present); VM frames can
  only verify the Canvas layer.
- **Dark-theme brightening rule**: dark-theme icons/blocks use brightened
  same-hue versions (nav four colors, more-page blocks, chapter badges,
  same rule); when white text fails on a brightened color, switch to dark
  text `#0d1b2e`, never force white.
- **54px rule** (from external design advice, adopted as a house rule):
  icon drawing must stay "clearly readable when shrunk to 54px" — this
  forces large bright surfaces and strong outline silhouettes. Verified at
  three places: share pill (standard shape + text, enlarged frame checked
  icon and text same color and clear), coin (star complete), more-page
  block icons (bright surface + white-line / dark-text silhouette
  recognizable). The top-bar coin is only ~12 CSS px — verify it on an
  enlarged real frame in particular (light theme: star complete with a dark
  outer ring; dark theme: four-point star silhouette complete, softer
  contrast on gold but recognizable). If it can't be read, report it —
  never force a pass.

## Other audit items

- Clear modal: fixed card height 676 with ~230 of content and buttons
  pinned to the bottom left ~198 units dead. Fix by sizing the card to its
  content (with double-reward ~560, without ~480) — don't just move the
  buttons up; buttons pinned to the bottom are deliberate.
- Level-select tier cards repeating one line: the logic is right (only one
  next level exists) but three cards writing the same sentence looks like a
  copy-paste error. Fix: finished tiers write their own tier information
  in the sub-copy; the target level appears once only.
- Paging fatigue: chapters 3 rows/page, gallery 35 pages, achievements 10
  rows/page, all stepped with ‹ ›. Fix: chapter row height 84→76, 3→4
  rows/page; gallery and achievement pagers add jump-to-page-N or
  press-and-hold fast-forward; cheapest is a tappable page number next to
  the pager buttons.
- Cards containing fake buttons: lobby "Enter ›" and daily card "Go solve ›"
  are inner pills inside a card that is itself tappable. Fix: drop the inner
  pill; the whole card is the button, with only a › arrow (36) at the right
  end as a visual. One card, one action, no nesting.
- Duel rows repeating the picture name in title and subtitle: drop the
  picture name from the subtitle ("4×4 · Beginner · cleared, replayable"
  or just "4×4 · Beginner").
- No redo, undo doesn't re-select, tapping a filled number can't erase in
  one tap: add "redo" to the toolbar — undo and redo are two directions of
  one history. After undo, select the cell that just changed. Tapping a
  correctly filled cell with the same number shows a locked toast ("this
  cell is already correct") — no longer erases; no red flash, no mistake
  counted, nothing pushed on the undo stack; the check sits at the number-tap
  entry, after the given-cell check and before the number-exhausted check;
  erase key and notes mode show the same toast; undo/redo are not locked
  (time travel). With no redo available the redo key is greyed and tapping
  it only shows a hint. All five toolbar keys share the width, height still 84.
- Toolbar of four plain-text buttons, state only by background color —
  notes on/off unreadable at a glance: give the notes button an icon plus
  an orange-background white-text active state; show the hint count as a
  small badge at the top-right corner (orange pill, white 20 text, 1px gap
  to the text top); icons all from the one `drawIcon` line set (27 names).
- Sub-copy font 20–22 units (~10–11px) too small, stacked on low contrast:
  sub-copy floor 22→24 units (12.5px), footer 21→22 with deepened color;
  the large-font setting also scales sub-copy.

## What already works — don't break it

- Board and number pad sizes are right: 9×9 cells at 39px are the largest
  the physical limit allows, number pad 104 units (54px) and toolbar 84
  units (44px) both pass.
- Gallery cards: 196 units high, 12 per page, collected in color + uncollected
  grey silhouette + "???", the best-looking page on the site.
- Clear-card button hierarchy: double-reward main button > next level and
  back-to-select > view picture — order and sizes are right, only the dead
  space inside the card was wrong.
- Level select is full (bottom at 93–96%) — proof that full screens are
  achievable; short pages fail from not stretching, not from style.
- Dark-theme contrast is actually better (muted 6.31:1, gold 6.30:1) — the
  palette approach is right; only the light theme's orange and greys were
  under-tuned.

## Public references (star counts as seen at audit time)

- MonoGameBook Chapter 18 "The Touch UI" + code: the main reference for
  this skill. 44 units is a floor not a target, select a cell then press a
  number, number pad below the board with a gap, same-number highlight at
  most three tiers, tapping the same number twice erases, undo re-selects
  the changed cell, undo and redo are one history.
  https://www.all-the-johnsons.co.uk/Monogame/Chapter18_The_Touch_UI.html
  — code https://github.com/nodoid/MonoGameBook/src/Chapter18
- zTomz/Sudoku (2★): undo + redo, number-first input, hints explain logic
  before giving the answer, light/dark + 4 board themes, personal time
  estimate by logical workload, 8 technique lessons, responsive layout,
  clear animation breaking down mistakes vs hints. https://github.com/zTomz/Sudoku
- BrandonMiller355/my-sudoku (1★): mobile-first, light/dark switch with
  locally persisted preference, one card per tier only. https://github.com/BrandonMiller355/my-sudoku
- sekika/kaidoku: mobile layout of its own, buttons in 5 columns (two rows
  hold 9 number keys, keys bigger), desktop buttons to the right of the
  board. https://github.com/sekika/kaidoku
- nihgwu/react-native-sudoku (649★): the highest-starred mobile Sudoku, but
  one difficulty only, no chapters or collection — borrow only its minimal
  home page (single game + ranking). https://github.com/nihgwu/react-native-sudoku

## Additional yardsticks from the UI batch rounds

- **Sub-copy floor 24**: all sub-copy (muted/faint description rows) at
  20/21/22/23 goes to 24; footer/signature rows (game name, version line)
  20/21 → 22, colors unchanged — faint already deepened to `#68707c`
  (white 5.00:1, passes; muted `#6b7280` 4.83:1 is actually lighter, don't
  swap). Numbers inside badges keep proportional 20. Sweep rule: only one
  20-size place remains (an in-game hint badge); no 21/23 sizes; 22 remains
  only on footer/signature/meta rows (pinned by a source-scan assertion in
  the UI batch tests).
- **Large-font setting scales once**: the font helper already scales with
  the global `fontScale`, so `draw.text`/`measure` must not wrap the size
  in the theme font helper again — the large-font setting would scale ×1.18
  twice (24→33). Three places were fixed to bare sizes (measured 24→28).
- **Page picker (shared component)**: `draw.pagePickerLayout/drawPagePicker/
  registerPagePicker`, panel 686 wide centered, buttons 88×88, 6 columns,
  gap 12, title "jump to page" 28/700, current page orange background white
  text; while the overlay is open only overlay hits are registered (mask →
  page cells → close, later registration wins); tapping the pager's middle
  page text opens it; with one page only, don't register it. Wired in five
  places: level-select chapter paging, gallery, achievements, store makeup,
  duel select.
- **Undo/redo are one history**: redo stack cap 30; undo pushes current
  state to redo, redo pushes current state back to undo; a new move clears
  redo; undo/redo both re-select the cell that just changed; tapping a
  correctly filled cell with the same number = locked toast (see above);
  with no redo the redo key is greyed and only shows a hint. Toolbar 5 keys
  share the width, height still 84.
- **Toolbar state uses one strong signal**: active state = orange background
  white text (not pale yellow background + orange border and other stacked
  weak signals); hint count is a top-right small badge (orange pill white
  20 text, 1px gap to the text top); icons all from the one `drawIcon` line
  set (27 names).
- **One card, one action**: no fake buttons inside cards; the whole card is
  the button, with only a `›` arrow (36) at the right end as a visual;
  hit area unchanged.
- **Tier cards only talk about their own tier**: on cross-tier fallback, the
  target level name appears only on the tier it belongs to; finished tiers
  write "nothing left to play in this tier" (wording fixed after feedback —
  the old "this tier is finished" read next to "6/18" as if all 18 levels
  were cleared, self-contradictory); duel row subtitles drop the picture
  name (the title already is the level name).
- **Button width from measured text**: hint-bar buttons are no longer
  fixed-width; width = measured copy (24 / 700) + 16 each side; the copy
  area width is computed from the measured button width. Lesson: a fixed
  150 width cut a 7-character button label in half at the orange edge
  (measured 168 units); the longest reason (1248 units) needs 3 lines in
  418 width, so the bar grows 88→124, never truncates. Measure Chinese
  width with a true-measurement stub (CJK 1em), or the stub can't see this
  class of bug.

## Four-item landing (auto-candidate tier gate / coin / more-page slimming / filled-cell lock)

- **Auto-candidate tier gate**: auto-fill only when the level difficulty is
  the entry tier. The auto-notes function takes a difficulty parameter;
  non-entry tiers return unchanged (not passing a difficulty = old
  behaviour); all five call sites pass the level's difficulty; the switch
  itself is the first row of the more-page settings group (title "auto
  candidate", sub-copy "entry levels auto-fill candidates", stored via the
  store setter); the notes-mode auto row shows a disabled state on
  non-entry levels ("this level doesn't auto-fill", not hidden); the save
  flag is untouched. Daily levels (difficulty 'daily') and single-technique
  practice (difficulty is a technique id) never auto-fill; unqualified
  practice uses the tier name as difficulty, so entry-tier practice still
  fills.
- **Coin is the site's only solid-filled icon**: the other 26 stay line art.
  The `draw.js` `case 'coin'` is a gold-gradient circle (theme `coinGradA/B`,
  same in all themes, palette changed in one place), outline from each
  theme's `gold` (DARK gold `#fbbf24` on pill background `#1a2c47` 8.41:1),
  center four-point star + inner ring (sample round: a small solid bead
  r=h*0.30 at size 28 is only 4.2 units ≈ 2.2px on a real frame — just a
  gold dot — replaced by star outer h*0.55 / inner h*0.20 + inner ring
  r=h*0.68, stroke 1.5→2.5, star filled with the foil gradient dark end,
  no character on the coin). Light themes read the edge by outline, not by
  fill contrast (LIGHT gradient vs pill background only 1.40/1.94). All five
  coin pills use `icon: 'coin'` uniformly (lobby/gallery/store/picture coin
  pills, save-data draws the icon directly).
- **Filled-cell lock**: viewing a filled cell is unchanged; only editing is
  locked. Number pad / erase key / notes mode on a correctly filled cell all
  show the same toast ("this cell is already correct"), no red flash, no
  mistake counted, nothing pushed on the undo stack; undo/redo are not locked
  (time travel). Intercept at the number-tap entry (after the given-cell
  check, before the number-exhausted check) and at the erase entry (same
  position as the given-cell check).
- **More-page final account**: footer bottom **1333**, 667px ceiling 1334,
  **1 spare, overflow fixed** (slimming: settings rows 71→66 (−30), appearance
  rows 71→52 (−19), group titles 26→24 (−8), group gaps 8→6 (−6), total −63,
  1396→1333; sample round: title block 36→42 (+6), group gaps 6→4 (−6), net
  height 0, still 1333; 667px topInset 44, footer bottom 1259, 75 spare);
  appearance row is one row with a three-segment selector (chip width 202,
  gap 12, height 52, selected orange background + chipSelText: LIGHT/
  high-contrast white 7.09:1, DARK/high-contrast-dark dark 7.04/6.66:1, see
  "Surface decides text color"); play group 5 rows (puzzle + calendar merged
  into "my stats", sub-copy "records · calendar"; community is the 5th and
  last row); settings group 6 rows (auto-candidate first); title block 42;
  group titles 24; group gaps 4; footer one 28 line ("auto-check always on ·
  current version v<your-version>"). Hit areas: within play/my groups overlap
  14, settings 19, appearance row padded 16.5 above and below; cross-group
  hit gaps play→my 85, my→settings 11.5, settings→appearance 2. **Fixing
  overlap must not net-add height**: height comes from title size or group
  gaps (this round's title block +6 was paid for by group gaps −6); page
  title size is 40 site-wide, don't touch it.

## Short pages: add content, don't stretch spacing

- `draw.elasticGaps` once spread all slack into spacing and the lobby showed
  a 270-unit empty gap — rejected as "hard stretched, boring". From now on,
  short pages get a real content block first (lobby: a 348-high "next
  picture" block — 300×300 large image + name + source + action, tapping
  the whole block opens gallery detail), or existing blocks get bigger and
  thicker; spacing only gets small even splits — `draw.cappedGaps(baseGaps,
  slack, cap=12)`, at most +12 per gap, leftover slack stays at the page
  bottom; the content bottom need not touch the usable-height bottom. Lobby
  after the change: bottom 1517 (93.5%), largest gap 48. Lesson / duel /
  gallery-detail stretching was changed the same way in the same audit round
  (cappedGaps + lay out by content, see below).
- **Tier-card copy at most 3 lines**: icon / tier name / progress / state —
  drop the description sentence; card height 146→126, hit area still ≥85.
  Six cards × 4 text lines + chapter map 4 lines + stats bar = 20+ text
  spots on one screen, which is where "dazzling" comes from.
- **Chapters 3 rows/page, row height 84**: the 4-row/76 experiment was part
  of the density problem — reverted (the page picker stays, it still covers
  paging fatigue). Level-select footer bottom 1550→1436, 121 spare — the
  content ends there; don't stretch spacing to fill.

## Aesthetic audit (40 items: 9 must-fix + 31 should-fix; 35 optimizable left untouched)

- **White-text buttons use only the btnGradA→btnGradB gradient**: LIGHT/DARK
  white 5.18→7.31:1, high-contrast themes `#92400e` white 7.09:1.
  `orange`/`orangeDeep` are orange text only, never white-text backgrounds
  — a DARK `#ff8c42` white is only 2.31:1; passing in LIGHT doesn't mean all
  four themes pass. **White-text buttons have a brightness ceiling**:
  `#c2410c` is the brightest white-text background; brighter oranges (LIGHT
  `orangeLight #ea580c`, white only 3.56:1) are decoration only, never
  white-text backgrounds. When merging, 4 missed spots were caught in other
  scenes — fix the whole class, not one spot: grep the whole site for white
  text on orange and change all of them.
- **26-size text is body text, not large text**: 26 units ≈ 13.5px; WCAG
  large text is 18.66px bold / 24px regular. Judge white-on-gradient at the
  body 4.5:1 line; the old "26-size 3.37:1 passes as large text" rule is void.
- **New state backgrounds go in the palette, never hardcoded pale fills**:
  calendar done/makeup backgrounds, achievement warm backgrounds (cardBg2),
  progress gradient light end (progGradA) all get four-theme keys. A hardcoded
  pale fill leaves ink text at ~1.2:1 in the dark theme. Pick tokens by
  computing the text color: unlocked achievement cards don't use tierBg
  (muted on it 4.34:1) — use cardBg2 (4.66:1, no worse than the old 4.57:1).
- **Short pages lay out by content, don't stretch**: lesson/duel/gallery-detail
  elasticGaps all became cappedGaps (at most +12 each). A short page's bottom
  need not touch the usable bottom: lesson list 1462, duel 6 rows 1206,
  gallery 4×4 1034, gallery detail 1510 are all by-content numbers; only full
  pages touch the edge (duel 10 rows with records 1557.08). The old "bottom
  ≥85%" assertion is void — assert exact bottom values instead.
- **Sub-copy omission rule**: when the target level is on the current chapter
  page, write only "continue playing", not the level name — a level name
  appears once per screen (the level row title). A pure function without the
  visibility parameter still computes "continue · level name"; the scene value
  differs by design — don't assert the scene value against the pure function.
- **Achievement group headers repeat per page**: page size 9; group headers are
  part of the row table, so paginated pages get a synthetic header at the top.
  Page count comes from the real pagination function (58 rows → 8 pages),
  not "rows/9 rounded up" (which gives 7).
- **Duel select 10 rows/page**: 12 rows → 10 rows, 52 pages; in-chapter ‹ ›
  removed, only the page text "1/2" + page picker (picker hit ≥88×88).
- **Hit-overlap direction goes in the test**: later registration wins;
  dangerous actions (clear) register first, so the safe direction wins (a
  mis-tap only cancels, never deducts coins or clears data).
- **Dark-frame tests: flash-red and hint cells must not share a cell**: fill
  priority flash-red > hint, so sharing hides the hint; after the toolbar
  active state changed to btnGradA, the hint background has only one source
  left (the hint cell). In tests, flash-red and hint each get their own cell.
- **Post-change numbers come from measurement, not hand math**: a hand-computed
  stats full state of 1598 was wrong (at most 2 stuck techniques exist, never
  3); probe measurement showed the worst real case 1510 (2 stuck + 7 best
  times incl. the totals row) ≤ 1557, no overflow.

## Aesthetic re-review (three scenes)

- **Uncollected silhouette: outer ring dark, inner ring light**: theme.js gains
  `silEdge` (same key in all themes); in the next-picture grid, beads adjacent
  to empty space (outer ring) use silEdge, inner beads still boardUnlit.
  Outer vs inner and vs card background all ≥1.5:1 in all themes (same rule as
  grid lines). Still grey — doesn't collide with "collected". Only the lobby's
  "next picture" changes; the gallery pixel grid is untouched.
- **Measure Chinese width with a real canvas**: a true-measurement stub (CJK
  1em, ASCII 0.5em) over-measures spaces/interpuncts by ~15% — new copy stub-
  measured 276 (judged truncated) vs real canvas (Playwright + CJK font, 24px)
  237.6 (fits). Measure with a real canvas before finalizing layout; the stub
  is only a regression floor — never let it overturn a real-device measurement.
- **Before acting on an audit, check the cited code still exists**: an audit
  claimed a chip was 4.29/4.35 and cited lines that were a hint bar in an old
  palette generation — the current code was already a solid chip, all four
  themes passing 4.5:1. Grep the current code to confirm the problem still
  exists before changing anything on an audit report's old line numbers.

## Pixel-art picture acceptance (three gates, in order, no skipping)

New pictures, redrawn pictures, aesthetic re-reviews — judge in this order:
1. **Can it be built**: under the 9×9 (or 18×18) grid + Sudoku legality
   constraints, can this picture physically be assembled — enough cells,
   structure holds, won't fall apart or become unrecognizable halfway. If
   gate 1 fails, gates 2–3 don't get judged.
2. **Does it look like it**: can the finished piece be recognized at a
   glance — silhouette, signature parts, proportions; mistaken for something
   else means fail.
3. **Does it look good**: colors, contrast, whitespace, finish — is the
   finished image itself pleasant to look at. Failing gate 2 makes gate 3
   irrelevant.

## Hub redesign (v2 anchor)

- **Title/subtitle gaps from ink, not em boxes**: a brush-style gold title
  is middle-baseline + 7px stroke, the subtitle is alphabetic-baseline — a
  72px gold title inside a 150px title block overlaps a 26px subtitle by
  ~18px (the em boxes look only 8px apart; stroke + CJK full-em eats the
  slack). Fix: gold title 64px (52px on short screens) + subtitle baseline
  title.y+153 (short screen +126); ink gaps 8px high screen, 5px short
  screen; chapter progress row same pattern (progress Y = story bottom −50;
  at −56 the chapter name ink top touched the side-disc caption ink bottom),
  gap 5px. Regression: ink-arithmetic assertions (the stub records text, not
  coordinates — assert positions arithmetically).
- **Text touching the edge in a cropped image ≠ actually cut**: a "2/6"
  that looked clipped at a card edge measured 28px from the edge with probe +
  pixel measurement. Judge overlap/clipping with a fillText probe (records
  text/coordinates/size/alignment/baseline) + pixel measurement together,
  never from a cropped image alone.
- **Generic shot-page branch**: other scenes need no driver change to take a
  frame — the shot page has a generic else branch, any registered scene name
  goes straight in; scenes needing parameters may error (see the driver).
- **v2 anchor**: the whole set's v2 anchor; the previous plum-purple anchor
  retired (theme.js four themes, 126 keys each; plum values zeroed, remaining
  only in comments as old values). Kept functional colors: more-page row tile
  colors, chapter-badge dark text `#0d1b2e` (white on DARK bright green is
  only 1.74:1), draw.js brush-gold gradient + `||` fallbacks.
- **Title/subtitle separation across the site**: level-select subtitle +74
  (gap 9px / real frame 11px), gallery-detail category name +80 / underline
  +86 (8px / real frame 13px), save-data/feedback subtitles +66 (10px / real
  frame 12px); untouched: gallery list, practice 9.8px, store/makeup 5.8px,
  puzzle 9.8px, hub/lobby (already fixed). Floor: ink gap ≥5px, regression
  via ink-arithmetic assertions.
- **Mascot ink box**: `ax = r.x+64`, ink box `{x: ax−46, y: ay−36, w: 112,
  h: 80}` recorded in `rects.antBox`, margins ≥18px on all four sides; real
  frame left margin 19px, zero ink pixels left of the border.
- **Frame-coordinate mapping first, then measure**: a 780×1688 frame against
  a 750×1688 design has y scale ≈ 1.0, not ×2, x ≈ 1.04; the first measuring
  script wrongly used y ×2 and a scan window that included the top-bar pill's
  bottom edge, so every gap number was wrong. For pixel gap measurement:
  fix the mapping from a real footer/border first, then convert; scan only
  the title column, away from pill text and bottom edges; border positions
  come from measurement, never from design values.
- **Hub Sudoku mini-grid = fixed mascot picture**: the hub Sudoku grid no
  longer follows the "next uncollected picture" rule — it always shows one
  fixed mascot color picture (18×18 true color, 310 beads, white backing kept);
  the "next picture" rule lives only in the lobby story card (double-grey
  star silhouette). Rename: the feature was renamed from a near-copy of a
  known title to its own name (borrow the gameplay, not the name — avoids
  reports; old log sections stay as history). Regression via source constants
  + frame-text assertions.
- **Win-card long copy always uses ellipsisText**: the win card's "new
  achievements:" line joins names with ' · '; several achievements at once
  (first win + makeup + chapter graduation + zero-mistake in one game) overflow
  the card width — single line `draw.ellipsisText(ctx, str, 572, 24)`
  (572 = card width 620−48), full name list on the achievements page; card
  height unchanged (still 1 row of 36). Check every other `join(' · ')` for
  width: level-select "must know this chapter" at most 2 names, puzzle
  subtitle 4 fixed short words, stats already split to two lines, inbox
  bounded — only the win card overflows. Regression via stub width (12/unit)
  + real-frame text assertions.
- **Short-screen footer gaps from ink top, not baseline**: on 667px the play
  footer name at 22 has ink top ≈ baseline −20; with footGap 16 the ink top
  sat 4px above the toolbar bottom edge (the baseline gap of 16 looked
  sufficient, the ink had already crossed). footGap 16→24 (same as the other
  tier), ink top = toolbar bottom +4 (probe: baseline 1202→1210, toolbar
  bottom 1186 unchanged, box bottom 1230 ≤ 1334). Cost: the notes+variant
  stacked tier's footer residue 34→42, perf ceiling 40→48; interaction area
  unchanged. Regression: perf assertions on footer ink top (footGap − 20 ≥ 0)
  + residue ceiling.
