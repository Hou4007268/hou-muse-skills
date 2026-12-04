# Security Review — Custom Skills Open-Source Staging

- **Date:** 2026-12-04
- **Scope:** all 20 custom skills in `~/workspace/custom-skills/` (audited read-only; originals untouched)
- **Staging:** `~/workspace/skills-public-staging/` — 19 skills included, 1 excluded (see §3)
- **Method:** 4 parallel audit groups, each skill's `SKILL.md` + `skill.yaml` + all referenced files/scripts read in full; every finding recorded by category + file:line, never by quoting the sensitive value itself.
- **Final verification (by the coordinator, after assembly):**
  - Personal-identifier scan over the assembled staging dir (usernames, personal email addresses, mini-program AppID, server IPs, private repo names, personal paths, filing numbers, personal names, physical addresses): **0 hits in file contents**.
  - Email-pattern scan over all staging files (`.md` / `.yaml` / `.py` / `.csv` / `.json`): **0 hits**.
  - `/Users/` path scan over `.md` / `.yaml` / `.py`: **0 hits**.
  - Project brand string in file contents: **0 hits** (it survives only in two directory names, which the task specified must match the original skill names — see rename recommendation in §5).
  - Placeholders (`<your-…>`) confirmed present across the sanitized files.
  - `12zn-lint-fix` scripts re-checked after copy: `python3 -m py_compile` passes.
- **gh CLI:** `gh` 2.102.0 installed and working, but **not logged into any GitHub host** (`gh auth status`: "You are not logged into any GitHub hosts"). No repo was created, nothing was pushed. Pushing requires the user to run `gh auth login` (or provide a token) and to approve the repo name.
- **This file contains no real sensitive values.** Removed items are described by category + location only.

## 1. Verdict summary

| Skill | Verdict | In staging |
|---|---|---|
| 12zn-copy-cleanup | 需泛化后发布 | Yes |
| 12zn-lint-fix | 需泛化后发布 | Yes |
| apple-design | 需泛化后发布 | Yes |
| better-colors | 需泛化后发布 | Yes |
| better-layout | 需泛化后发布 | Yes |
| better-typography | 需泛化后发布 | Yes |
| better-ui | 需泛化后发布 | Yes |
| find-skills | 需泛化后发布 | Yes |
| frontend-design | 需泛化后发布 | Yes |
| hallmark | 需泛化后发布 | Yes |
| hermes-dispatch | 需泛化后发布 | Yes |
| hide-my-email | 需泛化后发布 | Yes |
| minigame-global-constraints | 需泛化后发布 | Yes |
| skill-creator | 需泛化后发布 | Yes |
| sudoku-minigame | 需泛化后发布 | Yes |
| theme-factory | 需泛化后发布 | Yes |
| ui-ux-pro-max | 需泛化后发布 | Yes |
| wechat-publish | 需泛化后发布 | Yes |
| x_post_reading_via_bsk | 可发布（脱敏后） | Yes |
| outlook-mailbox-registration | **不建议发布** | **No — excluded** |

Counts: 1 publishable after sanitization, 18 publishable after generalization, 1 do-not-publish.

**No real secrets were found anywhere.** No API keys, tokens, passwords, private keys, or credential values appear in any of the 20 skills. The sensitive material was personal identifiers, personal paths, project-bound identifiers, and dated personal operation history.

## 2. What was removed / replaced (by category)

Notation: locations refer to the **original** files (`SKILL.md:line`). Replacements use generic placeholders (`<your-email@example.com>`, `<your-username>`, `~/<your-path>`, `<your-project>`, `<your-github-user>/<your-repo>`, `<your-server>`, `<your-domain>`, `<your-miniprogram-appid>`).

### 12zn-copy-cleanup — 需泛化后发布
- Project name + domain: `SKILL.md:1, 5, 22, 25` → placeholders.
- Server IP, server username + path, SSH key path: `SKILL.md:15–16` → placeholders.
- Private repo name: `SKILL.md:15` → placeholder.
- Mac username + personal paths (desktop / workspace / handover / script paths): `SKILL.md:16, 22, 25` → placeholders.
- Dated operation history (two rounds, page counts, hit counts, commit hash, handover section): `SKILL.md:5, 25–27` → rewritten as example results.
- Specific terminal tool name + window number: `SKILL.md:17` → "shared terminal window".
- Internal knowledge-base numbering example: `SKILL.md:32` → generalized pattern.
- Status-line dates: `SKILL.md:39–41` → dates removed, rule kept.

### 12zn-lint-fix — 需泛化后发布
- Project name, repo name, package name: `SKILL.md:1, 5`; `skill.yaml:1–3` (internal skill name changed to `android-lint-fix`); all 5 scripts' package paths → `JAVA_PKG = '<your-package-path>'` placeholder constant.
- Mac username + personal paths (JDK path, project path defaults): `SKILL.md:15–18`; `r2-l1.py:3, 8–9`; `r2-catalog.py:4, 13`; `r2-l2-java.py:3, 12–13`; `r2-l2-layout.py:3, 14` → **all script project-path defaults removed; now require the `R2_APP` env var (scripts exit with an error if unset)**.
- Three-round history (dates, commit hashes, baseline counts, resource counts, deleted-file counts): `SKILL.md:5, 41`; `wrongconstant-map.md:1, 14` → kept as example numbers, dates/hashes removed.
- Project-bound business data: 16 service-name/slug mappings + service detail class names + in-method comment markers in `r2-catalog.py:24–34, 57, 64, 103, 171–172` → rewritten as 3 fictional example services (parse/generate logic unchanged; 3 fill-in constants added); the 46-entry UI-string table in `r2-l2-java.py:13–225` → replaced with 6 fictional generic examples (replacement engine + `%d`/`%s` type checks unchanged); 7 project Fragment names in `r2-l1.py:20, 82` → fill-in placeholder list; package paths + resource-type entry names in `r2-catalog-check.py:32–33, 49–50` and `r2-l2-layout.py:63, 14` → placeholders / generic examples.
- Specific terminal window numbers, handover paths: `SKILL.md:18, 22–23` → generalized.
- Residual: the two template scripts (`r2-catalog.py`, `r2-l2-java.py`) refuse to run until the user fills in their own tables — intentional safe behavior, not a bug; README must say so.

### apple-design — 需泛化后发布
- User project name (review target, usage scenarios): `SKILL.md:3, 7` → generic wording.
- User mini-game project name + its style description: `SKILL.md:13` → generic wording.
- Same in `skill.yaml:3`.
- Kept verbatim: HIG five-lens review flow, all numeric floors, severity grading, report template, upstream public-repo links + HIG attribution (public sources, not user info).
- Residual risk: low.

### better-colors / better-layout / better-typography / better-ui — 需泛化后发布
- Identical 4 replacements in each `SKILL.md:7, 11, 13, 15`: user project name → `<your-project>`; project name + handover reference → `<your-project>`; specific mini-game project name → generic wording; local custom skill name reference → generic wording.
- All reference files, `skill.yaml`, `LICENSE.txt` unchanged. All "rulers" kept verbatim (OKLCH rules, 15° hue, 4.5:1, spacing/rounding/shadow values).
- **License note:** each `LICENSE.txt` is MIT with an upstream individual author as copyright holder (2026). These four skills are adaptations of that author's already-published work; the MIT license permits republication provided the copyright + permission notices are kept. They are kept verbatim in staging, and each `SKILL.md` keeps its upstream-source statement. See open decision §5 (adaptation vs. link-out).
- Residual risk: low. The term "Space" (a Muse product concept) is used without explanation; readers outside this platform may not know it.

### find-skills — 需泛化后发布
- One dated private research-note path: `SKILL.md:74` → `~/workspace/research_notes/<topic>/note.md`.
- Private install paths / credentials: checked — none. Install flow uses only public channels and requires user confirmation before installing.
- Kept: leaderboard-first discovery flow, three quality checks, five install rules, upstream source (MIT, public repo).
- Residual risk: low.

### frontend-design — 需泛化后发布
- User project name (example page, handover rule): `SKILL.md:7, 11` → generic wording.
- User mini-game project name: `SKILL.md:13` → generic wording.
- Kept: upstream source note (Apache 2.0, public), all design principles, two-pass flow, template-smell calibration list.
- Residual risk: low (one upstream-source retrieval date line remains; public-source provenance, not user info).

### hallmark — 需泛化后发布
- User project name (handover rule) + a dated internal-rule annotation: `SKILL.md:18` → generic wording.
- User mini-game project name: `SKILL.md:19` → generic wording.
- Kept: 16 Floor hard rules, Reflex/Finish grading + waiver mechanism, 50-theme catalogue, five-step manual sweep, upstream public links (MIT source).
- Residual risk: low.

### hermes-dispatch — 需泛化后发布
- Mac username + all personal paths (CLI path, worker workspace, handover brief/result paths, config paths): `SKILL.md:20–23, 32, 38, 40, 44` → `~/<your-path>/…` / `~/.hermes/…`.
- Local service ports + URLs (Web UI port, relay address): `SKILL.md:20, 73–79` → `http://127.0.0.1:<your-port>` / `<your-relay>`.
- Model names, provider names, API-key env var names, credential IDs: `SKILL.md:20, 73–79, 81–84, 96–99, 113–117` → `<your-model>` / `<your-relay>` / generalized wording.
- Account balances + pre-authorization amounts (several dollar figures): `SKILL.md:77, 79, 86, 96–99` → removed, replaced with generic "insufficient balance" wording.
- Process PIDs + start times, task IDs, backup filenames: `SKILL.md:44, 73–76, 113–115, 126–131` → removed / generalized.
- Specific terminal numbers + per-project terminal assignments: `SKILL.md:32, 145, 153` → "use your own terminal".
- All dated incident narratives: `SKILL.md:17, 20, 25, 28, 55, 70, 72, 87, 102, 112, 125, 145, 153, 157, 158` (15 places) → generalized lessons.
- Two verbatim user quotes: `SKILL.md:55, 70` → quotes removed, rules kept.
- Residual risk: low–medium. The sanitized version still names a niche tool combination (a local agent + a local OpenAI-compatible relay, both generalized); readers must set up that environment themselves. No personal config remains.

### hide-my-email — 需泛化后发布
- Personal name + forwarding-target email: `SKILL.md:5, 8, 13, 21–23, 25, 30, 210, 212, 227, 233`; `skill.yaml:3` → the user / your Apple account.
- Mac username + desktop file absolute path: `SKILL.md:28` → `~/<your-path>/…`.
- Paired device name: `SKILL.md:21` → your paired Mac.
- Live account counts in history (several round totals): `SKILL.md:105, 151` and elsewhere → generalized to N / example numbers.
- All dated history narratives (one per quirk): `SKILL.md:38, 44, 46, 50, 56, 57, 60, 68, 72, 75, 82, 94, 102, 108, 109, 112, 122, 128, 136, 144, 151, 152, 158, 166, 171, 176, 186, 195, 207, 210, 215, 219, 233` (33 places) → undated generic lessons, lessons kept.
- Session ID sequence: `SKILL.md:72–78` → removed.
- Cron job name + schedule details: `SKILL.md:13` → generalized wording.
- Kept rulers: 5 per round, ~2-hour interval, rolling-window limit stops the run, count-only reporting, ~9-minute session expiry, never replay dispatched input, label-field click rules, re-read element numbers each time, count mismatches logged not silently fixed.
- Residual risk: low. The workflow reveals the practice of bulk-generating Hide My Email addresses via computer control, but contains no account details.

### minigame-global-constraints — 需泛化后发布
- Local jargon term: `SKILL.md:3` → generic wording.
- Two specific game project names: `SKILL.md:7` → removed.
- Engine-specific reuse practice in a table: `SKILL.md:34` → generic check wording.
- Project numeric-file names: `SKILL.md:46` → generic wording.
- Internal references, local skill names, local rule-file names: `SKILL.md:73, 98, 99, 100` → generic wording.
- Measured-example paragraphs: `SKILL.md:92, 94` → project names, sprite filenames, per-image measured sizes, verbatim user evaluation, trash-handling details removed; lesson kept (eyeball pre-rendered art before bulk intake) + budget numbers kept.
- Source paragraph: `SKILL.md:104` → article numeric ID, internal post-reading tool name, device wording, private notes path, author's self-reported income figures removed; public source + "income figures unverifiable, not used" kept. The public author's handle is intentionally retained as a public citation (same principle as retaining MIT copyright-holder names).
- `skill.yaml:3` → source generalized to a public-article citation.
- Kept verbatim: all 8 constraint chapters, volume budget table (100 KiB / 10/15/30/50/100/250 KiB / 4 MB main package / 2% tolerance).
- Residual risk: low.

### skill-creator — 需泛化后发布
- User mini-game project name + a dated internal-lesson annotation: `SKILL.md:13` → generic wording, lesson kept (no yardstick, no porting by impression, fix the class not the spot).
- **Self-check passed:** the "never write secrets into a skill" rule is present at `SKILL.md:81` and the whole file was verified to contain no keys/credentials/emails/personal paths — the rule is followed, no violations found.
- Platform-convention paths (`~/workspace/custom-skills/`, `~/config/skills.yaml`, `/opt/muse/skills/...`) intentionally kept verbatim: they are platform conventions, not personal paths; replacing them would break usability.
- Residual risk: low (one upstream-source retrieval date line remains; public-source provenance).

### sudoku-minigame — 需泛化后发布 (heaviest compression)
- Original `SKILL.md` ~53 KB → sanitized ~28 KB; `design-yardsticks.md` kept all ruler numbers (~56 KB).
- Game name, mini-program AppID, filing number: `SKILL.md:9, 20, 23`; `workflow-mac.md:40–42` → `<your-game>` / `<your-miniprogram-appid>` / "multi-step platform filing".
- Mac username + personal paths (project dir, desktop screenshot dir, CDP script path, login-QR reference image path): `SKILL.md:22, 60`; `tool-version.md:3`; `workflow-mac.md:8–10, 36, 40` → `~/<your-project>/` etc.
- Recovery-device ID + device identifiers inside channel-failure notes: `SKILL.md:101–133`; `workflow-mac.md:19` → device IDs removed, lessons kept ("healthy ≠ write channel is up; repair via the native channel").
- Specific version numbers, upload byte totals, submit/review/publish timestamps, re-upload TOTAL deltas: `SKILL.md:23, 26, 48, 58–60, 88–94` → removed; version rule kept as "change one version file", upload receipt kept as generic "✓ upload + AppID + TOTAL bytes" wording.
- Game-community post IDs, level/art/achievement/question scale numbers: `SKILL.md:20, 22–23`; `locks-economy.md:22–23, 28–29`; `tool-version.md:41–53` → scale numbers generalized to example magnitudes (hundreds of levels / dozens of chapters / hundreds of artworks / 100+ achievements); economy table (first-clear unit prices, totals, surplus/deficit) kept but marked throughout as "example numbers — recalculate from your own table".
- Revision log (`SKILL.md:3`, ~40 dated round entries) and pitfall list (`SKILL.md:88–133`, ~40 dated/named entries): **not kept entry-by-entry**; compressed into ~45 undated, unnamed, version-free generic lessons (lessons kept: measure gaps by ink, sticky-state assertions, native button covering Canvas, terminal crosstalk, channel failures, zombie IDE processes, etc.).
- Personal names (design-advice sources, art-review sources): `design-yardsticks.md:199, 204, 210`; `SKILL.md:58–60` → generalized to "external design advice" or removed.
- Project-internal proper names (mascot art names, old feature names, rename story): `design-yardsticks.md:215–220` → generic wording.
- Tool-version history (`tool-version.md:41–53`) and dated 667px residual items: removed, replaced with "copy the latest rules, not the version history".
- Filing-screenshot byte counts/sizes, 9-screenshot details: `workflow-mac.md:36–42` → kept as generic practice (size range + "same-pixel high-quality re-encode").
- Internal skill name changed to `canvas-minigame-sudoku` (in `skill.yaml`); directory name kept as the original per task instruction — see rename note in §5.
- Residual risk: low. `design-yardsticks.md` still contains the original game's palette hex values + contrast ratios — these are design output, not personal data, and they are the skill's value; if the publisher wants zero residue, they can be relabeled "example palette".

### theme-factory — 需泛化后发布
- User project name (handover rule): `SKILL.md:11` → generic wording.
- User mini-game project name: `SKILL.md:13` → generic wording.
- `LICENSE.txt` untouched — **Apache License 2.0, copyright held by the upstream open-source project's author (a corporate entity)**. `theme-showcase.pdf` copied verbatim (text-extracted and checked: only theme names, color values, generic example copy — no emails, paths, or project names). All 10 theme files checked individually: only theme names, color values, font names, use cases — copied verbatim.
- Residual risk: low (one upstream-source retrieval date line remains; public-source provenance).

### ui-ux-pro-max — 需泛化后发布
- User project name: `skill.yaml:3`; `SKILL.md:7, 11, 13, 88` → `<your-project>` / generic wording.
- `references/pro-rules.md`, `references/quick-reference.md`, `LICENSE.txt` unchanged. `LICENSE.txt` is MIT with an upstream organization as copyright holder (2024), kept verbatim.
- **data/ check:** all 12 CSVs + 23 stacks CSVs + 2 JSONs (~3.1 MB, 4,419 CSV rows) sampled — all file headers, head/tail of both large files, URL scan, personal-info pattern grep. No user personal info found. Names found are public font designers' names (public font metadata attribution) and icon-name false positives. URLs are public documentation sites and placeholder example addresses. The two large files are public upstream data: font data from a public font-repo snapshot (version + revision noted, 1,934 font families, mostly OFL, plus Apache/UFL); icon data from a public icon package (version + source noted). **data/ is included in staging as-is** — it is the skill's substance, 3.1 MB is acceptable for a code repo, and all sources are labeled. (Sampling, not line-by-line review of all 4,419 rows — noted as a residual.)
- One pre-existing inconsistency in the original (style total in the overview doesn't match the itemized numbers) was left untouched.
- Residual risk: low ("Space" term unexplained + data/ sampling caveat).

### wechat-publish — 需泛化后发布
- Official-account name + account type (personal unverified subscription account): `SKILL.md:5, 7, 15–19`; `skill.yaml:2–3` → `<your-account-name>`; account type kept as a conditional ("if your account is verified / a service account, the last step differs").
- Mac username + personal paths (project root, article folder, publish-record filenames): `SKILL.md:15–19, 141–143` → `~/<your-project-path>/`, `<your-article-folder>/`, `<your-publish-tools>/`.
- Server paths + SSH key path: `SKILL.md:23, 141–143` → `/opt/<your-publish-tools>/`, `~/<your-path-to-ssh-key>`.
- History dates + "user decided" narratives: de-AI-flavor v2 section, compliance section, Lessons section `SKILL.md:131–143` → dates and names removed, rules and lessons kept; the two daily-cron records (daily auto-draft + second essay) generalized to "daily scheduled task" (cron names, times, topic record paths removed; the second essay's positioning generalized to a "second Q&A-style article" template keeping its structural rules: open with a question, no fatalism, no absolutes, end with one concrete action).
- Account recommendation-eligibility loss date + old author name: `SKILL.md:7` → kept as the generic lesson "misleading titles kill recommendations", unnamed.
- The five public-source links for the de-AI-flavor v2 standard are kept verbatim (public material, no sensitive info). The three scripts the skill references (HTML builder, cover, publisher) are **not** in the original skill directory; the sanitized version states up front "bring your own equivalent scripts — not part of this skill". No script content was invented.
- Residual risk: low. The skill still cites third-party restatements of WeChat platform rules, with the original's "not first-hand text" warning kept.

### x_post_reading_via_bsk — 可发布（脱敏后）
- The cleanest of the set. The method is public (public API endpoint + a CLI driving an already-logged-in Chrome to read the accessibility tree).
- One verification date: `SKILL.md:7` → date removed, "verified working" kept.
- Terminal tool name: `SKILL.md:15` → "fresh terminal".
- Entire `skill.yaml` `skill_improvement` block (`skill.yaml:6–21`: run-instance UUID, metric IDs, review timestamps, rationale naming 4 X authors with dates and failure history) → whole block removed, replaced with `status: available`.
- Kept rulers: API first, then Mac; never read body text via get-html (512 KB truncation); sync + get-html as one command; 5-minute idle timeout; thread replies need a few minutes before re-sync; scroll-wheel unreliable.
- Residual risk: low. The method depends on a niche CLI + a logged-in Chrome on the reader's Mac — a prerequisite, not a privacy leak. The API route is a public endpoint with no account binding.

## 3. Excluded skill — do not publish

### outlook-mailbox-registration — 不建议发布 (excluded from staging)
- The audit group graded it "needs generalization" and produced a sanitized draft in `/tmp` only, but flagged medium residual risk and asked for a final call. **Coordinator decision: exclude from the public repo.**
- Reasons:
  1. Even fully sanitized, it is an operations manual for bulk-creating Outlook accounts (random usernames, per-account recovery aliases, code reading, cooldown evasion timing, 2FA backfill). Published publicly it can be reused to violate Microsoft's terms — mass account creation is exactly what Microsoft's blocks in the original history were stopping.
  2. The original skill's own history is a record of repeated blocks; the workflow's value is inseparable from operating at the edge of the provider's tolerance.
  3. The sanitized draft exists only in `/tmp/skills-staging-draft/outlook-mailbox-registration/` (never copied to staging). Keep it internal-only.
- If the user overrides this: publish only the generic parts (random-username rules, strong-password rules, 2FA backfill) and drop the bulk cadence / cooldown / retry-timing sections.

## 4. Residual risks (global)

1. **Dated upstream-source lines.** ~14 remaining `2026-11/12` dates are all upstream-public-source retrieval/verification dates (e.g. when a public skill or article was fetched), not user activity dates. Harmless, but they pin the repo to a 2026 snapshot; acceptable.
2. **ui-ux-pro-max data/ was sampled, not line-read.** 4,419 rows checked by headers, head/tail, URL scan, and pattern grep — no personal info found. A full line-by-line read was not feasible; residual risk is low but not zero.
3. **Generic example paths.** One upstream CSV contains a generic example path using a placeholder username (`/Users/me/...`) — not the user's real username; left as-is because it is upstream public data.
4. **Public platform URLs.** `mp.weixin.qq.com` (WeChat Official Accounts Platform) and similar public platform URLs are kept where the workflow needs them; they are public endpoints, not personal data.
5. **Directory names still carry the project brand** for two skills (see §5). Content is clean; only the folder names remain. Rename before pushing if the brand should not appear.
6. **"Space" terminology.** Several design skills use "Space" (a Muse product concept) without explanation. Not a leak — a usability note for outside readers.
7. **Template scripts need filling.** `12zn-lint-fix`'s two template scripts exit with an error until the user fills in their own tables; `sudoku-minigame`'s economy numbers are marked examples. The README states both.

## 5. Open decisions for the user (before pushing)

1. **Repo name** (candidates): `muse-skills` or `hou-muse-skills`. Needs the user's pick.
2. **License for original content:** MIT is proposed (matches most of the collection). Needs the user's approval. Note: `better-*` + `ui-ux-pro-max` keep their upstream MIT licenses with original copyright holders; `theme-factory` keeps Apache 2.0. A repo-level MIT LICENSE would cover only the original content — the README states this split.
3. **better-* + ui-ux-pro-max: publish as adaptations or link out?** MIT permits republication with attribution, and attribution is kept. But these five are adaptations of someone else's already-published work with only local framing as the delta. Options: (a) publish as clearly-labeled adaptations (recommended by the audit), or (b) publish only `minigame-global-constraints` and link to the upstream repos for the other five.
4. **ui-ux-pro-max data/ (3.1 MB):** included in staging as the skill's substance. Alternative: ship only the small files and tell users to fetch the data from upstream — breaks out-of-the-box use.
5. **outlook-mailbox-registration:** excluded per §3. Confirm the exclusion, or override with the narrowed scope described there.
6. **Directory renames (recommended at publish time):** `12zn-copy-cleanup` → `website-copy-cleanup`; `12zn-lint-fix` → `android-lint-fix` (its `skill.yaml` already uses this name); `sudoku-minigame` → `canvas-minigame-sudoku` (its `skill.yaml` already uses this name). `wechat-publish` can keep its name.
7. **GitHub auth:** `gh` is installed but not logged in. The user needs to run `gh auth login` (or provide a token) before any repo can be created or pushed. No repo exists yet.
8. **Not audited in this round:** a 21st skill, `defect-discovery`, was created 2026-12-04 19:32 (after this audit started). It is **not** in staging and needs its own audit before it can be published. Also: none of the 20 skills is currently registered in `~/config/skills.yaml` (registry gap found 2026-12-04) — the weekly skill review will reconcile that; it does not affect this staging.
