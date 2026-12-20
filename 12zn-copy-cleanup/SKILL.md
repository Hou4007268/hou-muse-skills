# Website copy cleanup (internal jargon leaking to users)

> Sanitized for publication. The original was written for one specific
> website; all project-specific names, hosts, paths, dates, commit ids and
> run history have been replaced with placeholders. The method — scan,
> classify, exact-match replace with count assertions, verify live — is
> unchanged. Rename this skill to match your own site when you adopt it.

## Purpose

Scan a whole website's visible copy and rewrite developer/internal wording
into language users understand: version numbers and version codes, internal
knowledge-base ids, round/iteration wording ("this round", "retrieved N
terms"), implementation terms ("server", "frontend", "backend", "field",
"API"), and implementation details ("random number", "Julian day number").
Example result from one site: a first audit round found ~27 issues across
~190 pages; a second scan-and-fix round hit ~100 matches and replaced ~40
across ~18 pages.

## When to use

- A user says some copy "reads like internal wording", or asks to check
  everywhere, not just the spot they saw.
- After a new page or feature ships, re-check visible copy for the same
  kind of leak.
- Only change wording, never functionality, pricing, or calculation rules.
  Where the meaning is unclear and a rewrite could change it (methodology
  terms, formula derivations), list it and wait for a decision instead of
  rewriting on your own.

## Environment facts

- The site lives on your server (`<your-user>@<your-server>:/var/www/html`
  in the original setup), in a git work tree in a private repo
  (`<your-github-user>/<your-repo>`). Site files may carry the immutable
  attribute (`chattr +i`): clear it before editing and restore it after;
  sitemap files may carry the same flag plus uncommitted `lastmod`
  refreshes — leave them alone and never submit a `lastmod` refresh as if
  it were your own change.
- If you edit site files from a second machine, use that machine's file
  write path and verify byte-for-byte with an md5 round-trip after the
  write; never trust a tool's "ok" alone. Then copy to the server over
  SSH (key at `~/<your-path-to-ssh-key>`) and verify md5 on the server.
- If several tasks share one terminal window, confirm the target terminal
  is idle (screenshot it) before typing, use a freshly opened clean
  terminal for your own work, and wait if the window is busy — never
  crowd in. A fresh terminal may stop at a shell init prompt; answer it
  and confirm the reply landed before typing commands.
- A CDN cache purge may fail with 401 (token lacks the purge permission).
  Don't fight it — verify the live site directly with curl instead.

## Procedure

1. Read the project handover record first (house rule: read before
   touching anything): a local copy under `~/<your-project-docs>/` and
   the copy on the server.
2. Scan: fetch the sitemaps (about 190 pages in the example), extract
   visible text (strip script/style), and match patterns. Patterns should
   include at least: round/iteration wording, internal note ids
   (`note\s*\d+`), "retrieved/verified N terms", version numbers and
   version codes, "server" (except in a privacy page, where it is a
   compliance disclosure), frontend, backend, internal, field, function,
   variable, interface, call; plus Julian day number / JDN, random number,
   `?date=`, "code" (excluding verification codes), database, cache,
   deploy, open source, API, CDN, JSON-LD, TODO/FIXME, "failed to load",
   `v\d+\.\d+`; scan non-default-language pages too (server/internal/
   field/function/variable). Keep the scan script and its report next to
   the project (example: `~/<your-project>/jargon-fix/scan.py` and its
   report file).
3. Classify: clearly leaked wording (internal round numbers, note ids,
   retrieval counts, version numbers, "server") gets rewritten; unclear
   meaning goes on a list for a decision. Deliberately keep: the server
   disclosure in the privacy page, honest statements such as a test page's
   "never sent to the server", and colloquial titles.
4. Read each page's original text before editing it — never rewrite from
   memory. For an app-download page, verify the real current version
   first (md5 the downloadable package, or query the version API); never
   invent a version number. If the page's JavaScript rewrites the version
   line dynamically from an API, change the static copy and the JS
   template together.
5. Fix with a script: exact-string replacement plus per-pattern count
   assertions (mismatch = error, nothing written to disk). Dry-run first
   (`--check`); only apply when everything passes. Back up originals to
   a dated directory under `/tmp/` before applying.
6. Deploy: `git fetch` (only proceed when HEAD matches the remote's main
   branch; do not run `git pull --rebase` in this website repo — the
   sitemap files carry the immutable flag and the worktree usually has a
   pre-existing sitemap modification, so a rebase collides with both; the
   companion app repo uses the opposite rule); clear the immutable flag
   → apply → restore the flag → confirm with `lsattr`; check
   `git --no-pager status --short` (it should list only the pages you
   changed plus any pre-existing sitemap modification); commit only the
   pages you changed (do not stage the sitemap) and push; verify the live
   site directly with curl — new wording present, old strings gone.
7. Add a section to the handover record: what changed (before/after for
   each spot), why, the verification commands and their output, and how to
   roll back (`git revert` plus the backup directory). Sync the status
   line at the top. Commit it separately (message includes the section
   number) and push; verify the local copy's md5 against the server's.

## Known traps

- **git in an interactive terminal opens the `less` pager**: after
  `git diff --stat` the terminal sits in `less` and later typed commands
  get eaten as pager keys, making the terminal look "stuck"; worse, a
  piped command can write stray files into the work tree. **Always run
  interactive git with `--no-pager` (or `GIT_PAGER=cat`).** After every
  git operation, check `git --no-pager status --short` for unexpected
  `??` files.
- If a terminal `type` receipt says `dispatched_unconfirmed`, do not
  re-send — screenshot first to check whether the text already landed
  in the input line. Before pressing Return, confirm the receipt names
  your target terminal.
- A methodology intro line containing a newline plus a `<b>` tag will not
  match an exact-string search — handle it with a whitespace/dash
  tolerant regex, then verify by reading the diff.
- Internal ids can also live in code comments (example: `note N` ids
  inside `/* */` comments). Those are developer notes, not visible copy —
  leave them alone, and make the re-check grep distinguish comments from
  visible text.
- URL parameters can appear in `<script>` (parameter parsing and
  redirect code), not in visible copy — leave those alone too.

## Status

- Created under the rule: work repeated 2+ times is saved as a reusable
  skill.
- status: available
