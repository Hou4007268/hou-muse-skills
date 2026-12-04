# Hallmark

Adapted from `Nutlope/hallmark` v2.0.0 (MIT), fetched 2026-12-03 at the user's request and distilled with the user's explicit approval. The substance is the original's; the framing is adjusted to this setup, and the text below is a condensation, not a verbatim copy.

What Hallmark is: a design skill that makes generated pages look made, not generated — a hard floor against the defaults every model was trained into, a dealt direction so consecutive builds do not converge, one idea per screen. Above the floor the page is yours.

## What was deliberately NOT ported

- The original's `scripts/` (sloplint, theme deal/draw/scaffold, screenshot capture, photo library, install and lint hooks, fixtures, tests): executable code, including hooks that run on events. Same call as `ui-ux-pro-max` made with its scripts — left out. Consequence: no automated theme dealing, no browser render lint, no screenshot capture; do those steps by hand (pick themes from the list below, run the sweep checklist manually, screenshot-review before sending a preview).
- The 50 theme files and their pictures, the full numbered gates table, and the eval/site/plugin parts: read the one you need from the upstream repo — https://github.com/Nutlope/hallmark (`skills/hallmark/references/`) — or https://www.usehallmark.com/themes/.

## When to use it

- Use this skill when you design or build a new web page, a Space, or an artifact page; when a page looks template-made or AI-generated; or when the user names Hallmark.
- Verbs, only when the user names Hallmark: `redesign <path>` (a full redesign keeping content and wiring) and `audit <path>` (a report only). Any other change to an existing design is not a Hallmark run: do it as asked, in the project's own system.
- Never use it on an existing design unless the user names Hallmark.
- How it relates to the other design skills: `ui-ux-pro-max` is the lookup library (styles, palettes, font pairings, icons) — Hallmark sets the floor and the direction, `ui-ux-pro-max` supplies the tokens. `better-ui` is the polish rules for surfaces and icons; `frontend-design` is the visual-direction guidance. Use Hallmark first for direction, then look up tokens.
- Follow the project's own rules first: for your project, read the handover record before changing anything, and record the design decision there. The user's aesthetic call comes before code (house rule: review the look first, get approval, then build).
- For a Canvas mini-game the medium is Canvas, not web CSS: palette, typography and direction ideas transfer; CSS and component code do not.

## The Floor

Binds every output, none of it waivable, even when nothing else is read.

1. Every colour and every font goes through a token declared at `:root` (or a declared theme block). No literal colour or `font-family` past the token block.
2. Never `transition: all`. Never animate `width`, `height`, `top` or `left`.
3. Never one italic word inside a roman heading.
4. `overflow-x: clip` on both `html` and `body`. Never `hidden`, never `100vw`.
5. Image-bearing grid tracks use `minmax(0, 1fr)`; display heads carry `overflow-wrap: break-word; min-width: 0`.
6. Every interactive element has `:focus-visible`, appearing instantly.
7. Every animation has a `prefers-reduced-motion: reduce` fallback, and content is visible with scripting off.
8. Never an invented metric, testimonial, logo wall or case-study count.
9. Never an eyebrow, and never a label in tracked capitals or small caps: labels, captions, table heads, tags and nav links are the body face (or the theme's label face), a step smaller, sentence or lower case, untracked.
10. Never middle-dot-joined meta strings, arrows glued to link text, or decorative status dots.
11. Never a purple-to-blue gradient, a card inside a card, an emoji as an icon, or a hand-drawn browser or OS window.
12. The hero's headline, one sentence and primary action are all visible at 1280 x 800 without scrolling.
13. About 80 words on any one screen; the hero's text is the headline, one sentence and its actions.
14. The container is capped and centred: at 1920 the gutters grow, the measure and the grids do not.
15. The first non-empty line of the CSS source is the Hallmark stamp, then the critique line, then any waivers.
16. Sweep before handing back (see Step 5 below — done by hand here, since sloplint was not ported).

Above the Floor, the gates come in tiers: **Floor** (never waivable), **Reflex** (a default a model falls into; a build with a real reason may waive one on the record), **Finish** (craft detail, answered, never blocking).

- A Reflex waiver goes in the CSS stamp block with three fields: the gate, the guard evidence, the reason — e.g. `/* Hallmark · waive 47b · one frame, a real terminal capture inside · the terminal is the product being sold */`. A waiver naming a Floor gate is rejected. One waiver per gate. The reason is about this page; boilerplate or a reason reused word for word on another waiver does not count. The same gate waived on three consecutive builds is a house style, not an exception — it belongs in a `design.md`.
- A Finish finding is answered the same way (`answered F3 · …`); a suspected finding is confirmed and fixed, or dismissed on the record.

## Flow

### 0. Pre-flight

Read the project before asking anything: a `design.md` or `DESIGN.md` at the root is a locked system and overrides everything below; a prompt naming a real brand needs a brand-truth check — never theme a real brand from memory; the project's fonts, palette, spacing, motion libraries and framework; the product itself (a URL, a running dev server, an app on the machine — capture real screenshots of it).

### 1. Ask once

One message, even on a five-word prompt: **material, audience, use, tone.**

- **Material**, the one that matters most: what can the page show? Screenshots or a screen recording, photos, real numbers (customers, uptime, prices), a quote with the name of who said it, logos you may use. Without photos, place stand-ins in slots the user's own files replace later. Never invent a number, a quote or a logo.
- **Audience**: who uses this and what do they care about?
- **Use**: the one action the page should drive.
- **Tone**: pick an extreme (editorial, brutalist, soft, utilitarian, luxury, playful, technical, austere); "clean and modern" is not a tone. Plus the vibe in 4 to 8 words and an anchor colour if there is one. Or the user says **go ahead** and you infer and say what you picked.

Skipped fields are opt-outs: infer them, state the inferences in one line at the top of the reply, stamp them; no follow-up questions. Facts are never inferred: a number, a quote or a logo not given is absent; a picture not given is a stand-in in a slot. When the prompt answers all four, or no one can answer (a headless run, a batch), do not ask.

**Genre,** silently: *AI tool, generative, music, video, voice, dark, atmospheric* → **atmospheric**; *SaaS, enterprise, API, platform, developer tool, infra, B2B* → **modern-minimal**; *playful, fun, friendly, soft, kids, games, community* → **playful**; otherwise **editorial**, which holds most consumer and family prompts. Once a theme is dealt, its genre wins.

**Scope.** A prompt naming one element (button, input, card, modal, nav, footer, tab strip, chip) or saying "just the X" is a component. A screen someone works in (a dashboard, an admin, settings, a tool) is an app screen.

### 2. Shape

- **Material first.** The inventory, one line: *real* (every concrete thing the prompt and the project supply), *pictures* (what the page shows and where each comes from), *absent* (every proof it will not have: logos, quotes, metrics nobody gave). The shape follows it: a page with pictures leads with them; a page about words carries type and facts.
- **The job.** Name what a visitor comes to do (subscribe, book, visit, attend, buy, try, sign up, hire, join, listen) and build the page from that job's anatomy — where real sites in the category put the action, the sections they are built around, how they end. Never a default run of figures, steps and an email band.
- **Starting points.** 21 shapes: bento grid, long document, marquee hero, stat-led, workbench, conversational FAQ, manifesto, photographic, quote-led, specimen, catalogue, letter, index-first, narrative workflow, split studio, feature stack, type specimen, portfolio grid, map/diagram, ecosystem index, component playground. Pick one; compositions, navs and footers follow the shape.
- **Mirror test:** would a neighbouring prompt in the same category get this exact combination? If yes, change one decision and say which.
- **Signature.** The one thing a visitor would remember: the prompt's strongest real thing shown at its best (the photograph that is the place, the product doing its one job, a price set huge because it is the offer, a control to try). Show it on the first screen and name it.

### 3. Direction

The first match wins.

1. **The user named a theme** → build it.
2. **The user asked for custom** ("custom", "derive it", "bespoke", "no theme", "a world of its own") → design freely from the prompt alone: find the one idea only this client has and let it run the page. It replaces the theme, the shapes and the genre file; the Floor, the gates and the sweep hold.
3. **Everything else deals a theme:** pick three themes by hand from the catalog below that fit the prompt and the genre, look at their pictures on usehallmark.com, pick the one whose material can carry the prompt (motion, photographs, code), say which and why. Re-deal only when asked. No script here — the deal is manual.

A theme is a material, not a plan: it never sets what the page contains or in what order. Where it and a shape or genre disagree on material, controls or motion, the theme wins; the Floor and the user's own words beat both.

**The 50 themes** (name — genre; full files upstream, each ≤8 KB with a picture):

- **Editorial (20):** Almanac, Atelier, Broadside, Brutal, Carnival, Editorial, Formwork, Garden, Grid, Hedgerow, Ink, Loom, Manifesto, Newsprint, Riso, Solstice, Specimen, Sport, Studio, Vellum
- **Modern-minimal (12):** Blueprint, Cobalt, Console, Coral, Dose, Dusk, Furrow, Rim, Terrazzo, Ultraviolet, Vantage, Wayfind
- **Atmospheric (9):** Bloom, Darkroom, Kiln, Lumen, Midnight, Refract, Ribbon, Spore, Terminal
- **Playful (9):** Arcade, Halftone, Hum, Overprint, Paste-up, Piste, Squeeze, Sticker, Werkstatt

From a dealt theme take its palette balance, type voice, surfaces and its Range (the sections it makes without a photograph) — never its layout.

### 4. Build

- **Hero first.** Write the nav and the hero, nothing below them yet; review the hero cold before building the sections.
- **One idea per screen, set big.** Hero: a headline of seven words or fewer (50 characters), one sentence of twelve words or fewer, one or two actions. Six to nine sections, hero and footer included (five on a thin prompt), 450 visible words at most, each a piece of the category's own content in a composition with mass. Fullness comes from scale and pictures, never from more words.
- **Show, do not describe.** The page shows the real thing: the user's pictures, screenshots of the real product, or library photographs — big, in the theme's treatment, in slots the user's files replace, each library photo credited in the footer. Pictures take at most a third of the page below the hero, never two photograph-led sections in a row. Never a stock-site URL, a drawn illustration, an empty wash, a row of counting marks, or an invented figure.
- **Page invariants:** one primary button style, one container width, one column gap below the hero, one radius per nesting level, never more centred heading groups than left-aligned ones.
- **Type and motion.** The theme's faces, two families at most (three with one outlier role); body 16px or more; heads one weight and one colour. Eight states on every control; `transform` and `opacity` only; one reveal at most, none where the theme keeps still, visible by default.
- **Stamp.** Line 1 of the CSS is the stamp with every field filled, then the critique line, then any `waive` and `answered` lines, all within the first 40 lines. Existing stylesheets are append-only: imports go right after the last `@import`, never below a rule.
- **The Picks block, once.** The run's only recital of its decisions: shape + genre + job; theme (dealt n/3, with its palette balance); chrome (nav + footer); hero; signature; sections; material (real / pictures / absent); sweep outcome. Then one quiet line, skipped in component scope or when `design.md` exists: *System portable? Say `lock the system` for a `design.md`.*

### 5. Sweep (by hand — no sloplint here)

1. Walk the Floor rules one by one against the built page; fix every Floor finding.
2. Pre-emit critique: score the planned page 1 to 5 on six axes — **P**hilosophy (has an argument a reader could disagree with), **H**ierarchy (survives the squint test), **E**xecution (would pass the gates first time), **S**pecificity (could belong to no other product), **R**estraint (lost something you liked), **V**ariety (shares almost nothing with the last three runs). Anything under 3 triggers a revision first. Name the weakest axis and the fix taken; never invent a weakness to fill the field.
3. Fix or waive every Reflex finding on the record; answer every Finish finding.
4. Screenshot-review the page before sending a preview (house rule), at desktop and phone width.
5. Close with the material ask: every slot, its size and what belongs there, then the one piece of material that would most improve the page.

Verification is budgeted: one batched inspection, one fix batch, at most one confirming round.

## Branches

- **Component scope:** one element only; the Picks block and the "lock the system" line are skipped.
- **App screens:** a dashboard, admin, settings or tool screen — same Floor, composition follows the work, not a landing shape.
- **Fast mode** (prompt says quick, rough or prototype): Floor still holds; the ask-once, the deal and the sweep shrink to one pass each, and the Picks block says so.
- **Redesign / audit** (user names Hallmark): a full redesign keeps the content and the wiring and changes the system and the layout; say *keep the layout* for a restyle or *polish* for only the tells. Record what the page had before changing anything, and fail the redesign if a link, field, handler or heading goes missing. An audit only reports.
- **Lock the system:** when the user says `lock the system`, write the decisions into a `design.md` at the project root so later pages share them.

## Before delivering

Run the sweep in Step 5, then the house checks: icons are SVG, never emoji; touch targets ≥44px with visible feedback; light and dark contrast both pass 4.5:1 for text where both modes ship; no horizontal scroll on a phone-width viewport; every interactive element reachable by keyboard with a visible focus ring.
