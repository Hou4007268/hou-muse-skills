# Android app lint fixes

> Sanitized for publication. The original was written for one specific
> Android app; all project names, package names, file paths, account
> names, dates, commit ids and per-round counts have been generalized.
> The method — fix one lint category at a time, assert every replacement
> against the baseline, rebuild the baseline, verify with clean builds —
> is unchanged. Set the `R2_APP` environment variable (see below) to point
> at your own app checkout; nothing in this skill should name a real
> project. Suggested published name: `android-lint-fix`.

## Purpose

Fix Android lint findings in an app in batches, rebuild the lint
baseline, and verify with clean builds. Three rounds on one app are the
proof: the baseline went from ~1230 to ~110 issues, with `strings.xml`
growing from 1 to several hundred entries as hardcoded text was
extracted, and ~160 dead vendored resource files deleted in the last
round. (Treat those numbers as an example of what the method achieves,
not as targets for your app.)

## When to use

- A new lint round on your Android app: L1 categories (WrongConstant,
  MissingSuperCall, ShowToast, MissingClass) and L2 categories
  (HardcodedText, SetTextI18n, service-catalog literals).
- A Gradle deprecation cleanup ahead of a future Gradle or AGP upgrade.
- Do not use this skill for feature work, price changes, or anything that
  changes what the user sees. It only fixes lint findings and extracts
  string resources verbatim.

## Environment facts

- You need a JDK. If your machine has no system JDK, install one and
  export `JAVA_HOME` to it before every build.
- If you edit files on a second machine (for example through a remote
  agent's file tools), note that the VM-side file tools may only touch a
  local copy: write the real files back through the machine's own file
  channel using a relative path under that machine's home, then verify
  byte-for-byte with an upload round-trip and an md5 comparison.
- The work may run in a terminal window shared with other tasks. Verify
  where a paste landed by reading the log file it should have produced,
  never by the tool receipt alone. A fresh terminal usually takes focus
  most reliably. A remote-control session may expire after about 9
  minutes, so reopen it and reactivate the window when it lapses.
- The build VM may not reach your server directly. Use the machine that
  can reach it, plus scp with your SSH key, when a server file is
  involved.

## Before starting

- Read the app's handover doc first. That is the house rule for the app.
- Read the latest implementation record for the previous round. It holds
  the exact remaining baseline counts and the next round's suggestions.
- Do not touch any `docs/` file or the handover doc while implementing.
  Merge the record into the handover doc as a separate step afterwards.
- Never publish to Play and never bump the version in a lint round.

## Procedure

- Set `R2_APP` to the absolute path of your app checkout. All scripts in
  `scripts/` take the app root from `R2_APP` and refuse to run without
  it — there is no hardcoded project path default. Also set your Java
  package path: the scripts assume
  `app/src/main/java/<your-package-path>/`; edit the `JAVA` line at the
  top of each script once for your package.
- Dry-run every script on copies under `/tmp` first and require zero
  failures before running it on the real checkout.
- Fix one category at a time and run `./gradlew clean assembleDebug`
  after each step. Require BUILD SUCCESSFUL before moving on.
- For L1 WrongConstant replacements, use only value-identical
  substitutions from `references/wrongconstant-map.md`. Never guess a
  constant value.
- For MissingSuperCall, verify each fragment before deleting its
  override: it must extend plain `androidx.fragment.app.Fragment`, the
  repo must have no `ViewModelProvider`, `viewModels`, or
  `new ViewModel` usage, and the override must return an empty
  CreationExtras singleton referenced only by those overrides. If any of
  that fails, leave the finding in the baseline and record why.
- For layout HardcodedText, run `scripts/r2-l2-layout.py`. It covers
  `text`, `hint`, `contentDescription`, and menu `title`. Reuse an
  existing string resource before creating a new one. New resource names
  follow `<layout>_<attr>_<nn>` in first-appearance order.
- For Java SetTextI18n, run `scripts/r2-l2-java.py`. Check `%d` versus
  `%s` at each site against the argument type. Pick the `getString`
  receiver from the context: plain `getString` in an activity or
  fragment, `Outer.this.getString` inside an anonymous inner class,
  `context.getString` in a helper. The shipped table is a worked example
  from one app — replace its entries with your own `setText` sites
  (same columns: file, old snippet, new snippet, resource name, resource
  value). Do not ship the example strings as if they were yours.
- For a service catalog (a switch on a display name returning price /
  description / process / notice), replace the switch with a static
  `Map<String, CatalogEntry>` keyed by the name literal, because
  `R.string` cannot be a String case label. Extract price, description,
  process, and notice into `service_catalog_<slug>_*` resources and keep
  `productId` and `priceNum` as literals. Verify equivalence with
  `scripts/r2-catalog-check.py` against the real files after the change,
  not against a trial copy, and require zero failures across every entry
  plus the default entry. `scripts/r2-catalog.py` is a template: its
  parsing/generation logic is reusable, but its entry table is an example
  from one app's catalog — replace the slug map and the example entries
  with your own catalog.
- For Gradle deprecations, change Groovy space assignment to `=`
  assignment in `app/build.gradle` (`namespace`, `buildConfig`,
  `viewBinding`, `checkReleaseBuilds`, `abortOnError`). Leave
  `Configuration.setVisible` alone if it is called inside your AGP
  version: fixing it needs an AGP upgrade.
- Rebuild the baseline with `./gradlew updateLintBaseline`, then run
  `./gradlew lintDebug` and require "no new issues".
- Count the baseline by unique `(id, file, line)` keys and check the
  arithmetic: old unique keys minus removed keys plus new keys must equal
  the new baseline total. Report both counts: issues and location keys
  differ when an issue carries 2 locations (example: 689 issues / 692
  keys before, 109 / 110 after). New keys that appear as a side effect of
  extraction (TypographyDashes, TypographyEllipsis, Typos from
  resource-level checks, UnusedResources from dead layouts, DefaultLocale
  lines that only moved) stay in the baseline. Never change display text
  during extraction to silence one.
- Deleting dead vendored resources: build the delete list from the
  baseline's UnusedResources entries, then verify before deleting —
  (1) filter the list by on-disk existence, because the baseline can hold
  phantom entries for files already gone (example: 4 phantom layouts);
  (2) check AAR presence only against the resolved dependency versions in
  `app/build.gradle`, never against any AAR in the Gradle cache (example:
  two versions of the same library cached, only one resolved; also check
  qualifier dirs such as `res/drawable-v23/` and `res/layout-land/`,
  which an exact-path match misses); (3) grep the whole `app/src/main`
  for references to each name that no AAR provides — a reference from
  another file that is itself being deleted is fine, any other reference
  blocks deletion; (4) grep Java/Kotlin for `R.drawable` / `R.layout`
  references to every file on the list. If your `gradle.properties` sets
  `android.nonTransitiveRClass=true`, app code can only see the app's own
  `R` class: a vendored copy referenced by app code must stay even when
  the library provides the same name (example: two `material_ic_*`
  drawables broke the build until restored). The clean build after
  deletion is the final check: restore, one by one, whatever the build
  error names. Baseline paths are module-relative (`src/main/res/...`);
  prefix `app/` for `git rm` from the repo root. macOS xargs has no `-a`;
  pass the list with `$(cat file)`.
- After `updateLintBaseline`, expect "added" keys that are the same issues
  at shifted lines, not new problems: layout edits since the last baseline
  shift whole files by +1, and values deletions shift later lines down by
  the exact number of lines removed (example: TypographyDashes 246→244,
  475→471). Verify each added key this way instead of treating it as a
  regression.
- Commit and push with `pull --rebase` first and no force push. (App repo
  only — the companion website repo forbids `pull --rebase` because its
  sitemap files carry the immutable flag.) End with
  a clean worktree. Write the implementation record to your audit-notes
  folder before merging it into the handover doc.

## Known limits

- Lint only flags `setText` literals that contain Latin letters. Pure
  non-Latin or pure numeric literals are not flagged, so clear those with
  a full repo grep for `setText("` and manual extraction instead of
  trusting the lint numbers.
- MissingClass for classes that a library supplies at packaging time is a
  lint-model artifact. Leave it in the baseline.
- Do not delete a dead layout without first confirming there is no dynamic
  `R.layout` or reflection reference to it anywhere.
- A vendored resource that app Java/Kotlin code references cannot be
  deleted even if the library ships the same name:
  `android.nonTransitiveRClass=true` means the app's `R` class holds only
  the app's own resources. Leave such files and their PrivateResource
  entries in the baseline; removing them properly means changing the code
  reference to the library's `R` class, which is a code change, not a
  lint deletion.
- The baseline can contain phantom entries for files that no longer exist
  on disk. They vanish on the next `updateLintBaseline`; never hand-edit
  the baseline to remove them, and filter any delete list by on-disk
  existence first.
- Typography and spelling warnings change visible text (`-` to `–`,
  `...` to `…`, `Ok` to `OK`). Do them with a copy-review round, never
  inside an extraction round.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Status

- Created under the rule: work repeated 2+ times is saved as a reusable
  skill. Three lint rounds on one app are the proof (baseline ~1230 →
  ~110).
- status: available
