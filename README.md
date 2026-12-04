# Muse Skills

A collection of agent skills: reusable playbooks for design review, content publishing, mini-game development, and everyday automation. Each skill is a folder with a `SKILL.md` (the playbook), a `skill.yaml` (name, description, category), and any reference files or scripts it needs.

These skills were distilled from repeated real work — each one exists because the same job came up at least twice. Hard numbers ("rulers") are kept verbatim; project-specific details were replaced with placeholders you fill in.

> **License (proposed, pending owner approval):** original content in this repo is under the MIT License. Five skills are adaptations of upstream MIT-licensed works and keep their original copyright notices and licenses; one skill keeps its Apache 2.0 license. See [Licenses](#licenses).

## How to use

1. Pick a skill folder and copy it into your agent's skills directory (for Muse: `~/workspace/custom-skills/`).
2. Search the `SKILL.md` for `<your-…>` placeholders and fill in your own values (project name, paths, account names, model/relay endpoints).
3. Read the skill's "When to use" section — most skills trigger on a phrase or a task type, not on every turn.
4. Some skills need setup before first use — see the notes in the table below.

No skill in this repo contains credentials, API keys, or personal data. If you find any, see [Security](#security).

## Skills

| Skill | What it does | Needs setup |
|---|---|---|
| `12zn-copy-cleanup` | Scan a website's visible copy for leaked internal/dev wording and rewrite it in user-facing language. | Fill in `<your-project>` / `<your-domain>` |
| `12zn-lint-fix` | Fix Android lint findings in batches (WrongConstant values, string extraction, dead resources) and rebuild the lint baseline. | Fill in the script tables (`R2_APP`, `JAVA_PKG`, service catalog, string table) — scripts refuse to run until filled |
| `apple-design` | HIG-based UI reviewer in five lenses, accessibility first, with severity-tagged findings and concrete fixes. | — |
| `better-colors` | Build and check color systems: palette generation, semantic token naming, format conversion, contrast measurement. | — |
| `better-layout` | Grouping, alignment, reading order, responsive structure, and room for translated/mirrored text. | — |
| `better-typography` | Type scale, spacing, font features, wrapping, truncation, and punctuation. | — |
| `better-ui` | Polish surfaces and icons with exact values for border radius, optical alignment, shadows, and icon states. | — |
| `find-skills` | Discover installable agent skills via the public leaderboard and search, verify install count / reputation / stars, install only after approval. | — |
| `frontend-design` | Guidance for distinctive, intentional visual design when building or reshaping a web page or Space. | — |
| `hallmark` | Anti-AI-slop design floor: 16 hard rules plus theme direction so new pages look designed, not generated. | — |
| `hermes-dispatch` | Dispatch a task to a local agent worker via kanban: brief → create → assign → dispatch → verify ~20 min later. | A local agent worker + a local OpenAI-compatible relay, configured first |
| `hide-my-email` | Batch-generate iCloud+ Hide My Email addresses with random labels; stops immediately on Apple rate limits. | An iCloud+ account and a Mac with the desktop file configured |
| `minigame-global-constraints` | Cross-game constraint checklist for hand-written Canvas WeChat mini-games: five AI-dev pitfalls + eight chapters of hard budgets (100 KiB per UI file, 4 MB main package, 2% position tolerance). | — |
| `skill-creator` | Create a new skill from a repeated workflow, or improve an existing one: intent capture → draft → test prompts → review → iterate. | — |
| `sudoku-minigame` | Develop, review, and ship a Canvas Sudoku mini-game: design yardsticks, unlock chain, coin economy, smoke tests, and the Mac upload flow. | A WeChat mini-game project; economy numbers are examples — recalculate from your own table |
| `theme-factory` | Style a page, document, deck, or report with one of 10 built-in professional color-and-font themes, or generate a custom theme. | — |
| `ui-ux-pro-max` | UI/UX design intelligence from searchable local data: styles, palettes, font pairings, UX guidelines, icons, chart types, landing patterns, stacks, Google Fonts, Phosphor icons. | — |
| `wechat-publish` | Publish a WeChat official-account article draft: build the HTML + cover, dedupe by title, verify in the draft box before sending by hand. | Bring your own equivalent build/cover/publish scripts; fill in `<your-account-name>` and paths |
| `x_post_reading_via_bsk` | Read an x.com post through an already-logged-in Chrome browser (via `bsk`) when the cloud browser is blocked, and give a plain true/false verdict on the claim. | A Mac with logged-in Chrome + the `bsk` CLI |

## Conventions used across skills

- **Fix the class, not the spot.** When a defect is found, grep the whole project for the same pattern and fix all of them.
- **Copy exact values, not impressions.** When porting from a reference implementation, copy the measured numbers.
- **Write the yardstick first.** Before building UI or logic, write the design standards down; no yardstick, no building.
- **Regression tests cover the class that was fixed**, not just the one spot.
- **Never write secrets, keys, tokens, passwords, or card numbers into a skill.** (`skill-creator` enforces this.)

## Licenses

- **Original content** (skills written for this collection): MIT License — *proposed; the owner has not yet confirmed it*.
- **Adaptations of upstream MIT works** — `better-colors`, `better-layout`, `better-typography`, `better-ui`, `ui-ux-pro-max`: each keeps its original `LICENSE.txt` with the upstream copyright holder's name. They are published here as adaptations, not as original work; the upstream source is named at the top of each `SKILL.md`.
- **`theme-factory`**: Apache License 2.0 (upstream license kept verbatim).
- **Data files in `ui-ux-pro-max/data/`**: font data from a public font-repo snapshot (mostly SIL OFL, plus Apache/UFL) and icon data from a public icon package; sources are noted in the skill.

## Security

- No skill in this repo contains credentials, API keys, tokens, passwords, or personal data. Placeholders (`<your-…>`) mark every value you must supply yourself.
- A full sanitization review is kept in [`SECURITY-REVIEW.md`](SECURITY-REVIEW.md): per-skill verdicts, what was removed or replaced, and residual risks. One skill (`outlook-mailbox-registration`) was deliberately **not** published: even sanitized, it is a bulk Outlook-account registration manual, and publishing it could facilitate violating Microsoft's terms.
- **Do not file issues or pull requests containing personal information** — no real email addresses, account names, file paths, device IDs, API keys, or screenshots showing your accounts. If you find a genuine secret accidentally left in this repo, report it privately to the maintainer instead of opening a public issue.

## Contributing

- New skills should come from work repeated at least twice, with the yardstick written down before the workflow.
- Keep the `SKILL.md` focused: purpose, when to use, the procedure, the hard numbers, the pitfalls. Move long reference material into `references/`.
- Never commit secrets, keys, tokens, passwords, card numbers, or personal paths. Use `<your-…>` placeholders.
- A skill unused for a long time is marked dormant, not deleted.
