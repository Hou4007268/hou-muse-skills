# WeChat official account publishing

> Sanitized for publication. The original was written for one specific
> account and one specific Mac + VPS publishing chain. All account names,
> personal paths, server paths, SSH key paths, dates, cron names and
> per-article history have been replaced with placeholders or generalized.
> The method — build HTML + cover locally, create the draft through the
> WeChat API, dedupe by title, verify in the draft box — and the
> de-AI-writing standard below are unchanged and are the publishable core.
> The builder / cover / publish scripts named below live in the original
> author's project folder and are NOT part of this skill: bring your own
> equivalents (a Markdown-to-article-HTML builder, a 900×383 cover
> generator, and a script that calls the draft API).

## When this skill triggers

- Use this skill when the user asks to publish a WeChat official account
  article, update a draft already in the draft box, or fix anything in
  the publish chain.
- The account in the original setup is a personal unverified subscription
  account. It has no group-send API, so the chain only gets articles into
  the draft box and the user sends them by hand on the phone or in the
  WeChat backend. If your account is verified or a service account, the
  last step differs — check what your account type can do before assuming
  this chain fits.
- The original account lost recommendation eligibility for misleading
  titles, so every title must stay factual and carry search terms. Never
  use absolute or emotional titles (patterns like "never", "will ruin
  you"). This is the "factual line". The old line of rewritten emotional
  essays is paused — a standing lesson, not a one-off: titles that
  over-promise get the account flagged.

## Publish a new article

- Start from the Markdown draft in the article folder and keep the
  builder format intact. Subheads: numbered `1 - ` (old format, still
  works, builds the article-outline grid) or unnumbered `## ` (renders as
  a plain bold subhead, no number, no outline entry — use this when a
  numbered list would read like AI structure). The two can mix in one
  article.
- A standalone bold line at the start becomes the opening quote block and
  one at the end becomes the closing quote block — both are OPTIONAL. The
  builder renders no lead/closing block when the lines are absent, so only
  write them when the line is genuinely good, never as filler. Then sign
  off after `---` with your account name. Without the sign-off the builder
  falls back to its default signature — set yours explicitly.
- Build the article HTML from the project root with your builder script,
  e.g. `python3 <your-publish-tools>/build_article_html.py <draft>.md -o <article-folder>/article.html`.
- Build the cover with your cover script and check the output cover is
  900 by 383.
- The builder strips hyperlinks, so add any site links afterwards by
  replacing the bare URLs in article.html with anchor tags in Python,
  then count the anchors to confirm the number matches the links you
  intended.
- Publish from the article folder with your publish script, e.g.
  `<your-publish-tools>/publish.sh article.html assets/cover.jpg <your-account-name>`.
  In the original chain the Mac script rsyncs both files to the VPS
  incoming folder, then runs the VPS publish script over SSH with the key
  at `~/<your-path-to-ssh-key>`.
- Wait about two minutes after the draft is created before you check the
  draft box, because a fresh draft takes that long to show up in
  batchget, and a draft-get before that returns "invalid media id".

## Update an existing draft

- Edit the Markdown draft, rebuild the HTML and the cover, then publish
  again through the same chain. Publishing again creates a new draft and
  the dedupe step removes the older copies with the same title.
- After the new draft is confirmed in the draft box, delete the old draft
  by media id only when you have the id from an API response, never from
  a hand-copied note. Confirm with batchget that only the new draft with
  that title remains.
- Append the update to the publish record in the article folder, noting
  what changed, the new media id and the old draft deletion.

## Verify before calling it done

- Pull the draft text with draft-get and check the facts that matter,
  such as dates and weekdays, appear the right number of times and the
  old wrong values appear zero times.
- Run batchget and confirm exactly one draft carries the title and the
  draft-box total is back to the count you expect.
- Check the server ledger has a new line for the title and media id.
- Report the new media id and the verification results to the user, and
  say plainly that group sending is still theirs to do by hand.

## De-AI-writing standard v2

> This section is the most portable part of the skill: it is a
> house standard synthesized from four public sources (listed at the
> end), not from any one account's history. It applies to any
> Chinese-language article draft, not only to the original account's
> topics. The dated "user decided" framing of the original has been
> removed; the rules stand on their own.

First, a boundary: the builder script is your own code — if a format
rule gets in the way, change the builder. Numbered subheads and
bold lead/closing lines are builder conventions, not platform
requirements. The original builder was changed this way (added `## `
unnumbered subheads that don't enter the outline; lead/closing bold
lines were already optional), with old drafts verified byte-identical
after the change. If a format blocks good writing again, change the
builder — don't use the format as an excuse.

### Process: diagnose first, then rewrite
- Before rewriting, list the AI-tells in this draft (which rules, in
  which paragraphs), then rewrite; afterwards say what changed (which
  stock phrases were cut, which long sentences were split), so a human
  can confirm nothing was wrongly deleted. Don't silently rewrite and
  hand it over.
- Don't optimize for an AI-detector score. Detector results are unstable;
  the goal is writing that reads human, not writing that fools a detector.

### Structure is the main battlefield
- The most stubborn AI tell is not word choice, it's structure: the reader
  can guess the next sentence from the last one. Evenly spaced numbered
  sections, three-to-four-line paragraphs, one summary sentence per
  section — that is structure tell.
- Subheads shouldn't be parallel summary sentences. Vary their length;
  they can be questions or colloquial phrases, and shouldn't be forced
  into couplets. Prefer unnumbered `## ` subheads; use numbered `1 - `
  only when the content genuinely is steps or a list.
- Don't itemize similar information in identical patterns: a seven-day
  overview shouldn't be seven sentences in the same pattern (date +
  lunar date + term + clash + one comment). Expand 2–3 key days, fold the
  rest into one passing sentence; vary sentence pattern and length.
- The bold opening line shouldn't summarize data or restate the title:
  restating the title in the next sentence, or previewing "next I'll
  cover three dimensions", are classic AI tells. Replace with one human
  sentence: a concrete scene, a direct judgment, or the question the
  reader is already wrestling with.

### Must delete
- Mechanical transitions: "meanwhile", "in addition", "in summary", "on
  this basis", "worth noting".
- Empty openings: "with the development of…", "in today's…".
- Parallelism piles, forced three points, chicken-soup golden sentences,
  hollow big words (empower, build, closed loop, all-round, bright
  future), correct-but-empty statements.
- Hollow intensifiers: "crucial", "indispensable", "significantly improves".
- Fake antithesis: "not A but B" (cut when it was assembled for effect).
- Slogan endings: "let us together…", "the future is promising", "wait
  and see".
- Chatbot residue: "of course", "hope this helps".

### Must change
- Split long sentences and long paragraphs; one sentence, one point, no
  stacked synonyms.
- Active voice over passive; use "you", not "we".
- Uneven rhythm: mix long and short sentences, allow one-sentence
  paragraphs, allow colloquial words like "frankly" / "actually" /
  "what matters is"; don't use "firstly / secondly / finally / in
  conclusion".
- After every number or date, say what it means for the reader (a weekend
  means people can come, a weekday is easier to book, book early, prices
  will rise) — don't just list.
- At least one concrete, verifiable tip per article (how far ahead to
  book, what happens if you're late, which Saturday is tightest). Don't
  invent personal experiences or cases.
- The closing bold line shouldn't summarize or elevate — give one concrete
  action (a link to check, a countdown timetable) and stop.
- Real writing isn't firing on every sentence: allow slack. Don't turn
  every line into a golden sentence.

### Red lines (change the expression, never the content)
- Every fact, number, citation, date and source stays exactly as is —
  not one word changed or deleted.
- Never add a fact, number or example that wasn't in the original. When
  the original has no concrete information, prefer deleting the
  unsupported claim over inventing "concreteness".
- Examples, pitfalls and mnemonics that can be copied verbatim: delete
  none of them.
- Jargon can't be fixed by swapping synonyms: don't just change one
  buzzword into another and stop — both sentences carry no information.
  Check what the jargon swallowed (who did what, to whom, with what
  result, what evidence) and put the information back into the sentence;
  if there is no answer, delete the sentence.

### Density judgment (avoid false positives)
- Judge by density, not by single occurrence: parallelism, idioms and
  transitions are used by real writers too. Only call it stock phrasing
  when it appears densely several times within ~200 words and would still
  fit if the topic changed. Don't condemn a draft for one dash, one
  formal word, or one list.

### Three self-check questions for the finished draft
- Can you guess the last sentence from the first? If yes, rewrite.
- With the author's name covered, could anyone have written this? If yes,
  rewrite.
- Is there at least one sentence someone would want to screenshot? If no,
  rewrite.

### Sources
- holygeek00/humanizer-zh-cn (33 classes of Chinese AI-writing patterns;
  fork of blader/humanizer): https://github.com/holygeek00/humanizer-zh-cn
- taxueseek/plainspoken-writing (plainspoken writing; 25-dimension map,
  judge by density not occurrence, Gricean maxims, revision hand, style
  blade three questions): https://github.com/taxueseek/plainspoken-writing
- blader/humanizer (upstream English version, 26 patterns, based on
  Wikipedia "Signs of AI writing"): https://github.com/blader/humanizer
- Juejin: "Open-source an AI content pipeline: from topic selection to
  official-account draft box" (six must-delete, six must-change, four red
  lines; mark facts needing verification): https://juejin.cn/post/7710123265188593704
- Also referenced: a Chinese blog's hands-on de-AI-writing tutorial
  ("the truly stubborn AI tell is structure", "don't treat detector
  score as the goal", learn a person's style from their own writing):
  https://www.xiaomaw.cn/6575.html
- Still to add: voice calibration — once you have 2–3 approved final
  drafts, use them as voice samples (sentence length, tone, word habits)
  and calibrate new drafts against them; don't use a draft that was once
  flagged for misleading titles as a voice sample.

## Links and referral compliance

- Technical reality: a personal unverified subscription account can't put
  clickable external links in the body — only a verified service account
  can link externally in the body; a subscription account's body can only
  link to other articles on the same platform. An unverified account's
  only clickable external entry is the single "read original" link at the
  end, or a QR code embedded in the body. Drafts built through the API
  strip hyperlinks anyway, so the draft's readers see plain-text URLs
  they can only copy — that in itself is not a violation.
- The real risk is the platform's rule against违规导流 (rule 3.3.3 in the
  official-account operating rules): using a title on a sensitive topic to
  attract clicks when the article's main purpose is to push readers to
  another page, third-party page or mini program. Penalties run from
  deletion to loss of followers, loss of features, or a ban. Topics that
  the platform itself labels as superstition-adjacent (fortune dates,
  BaZi, moving-day guides in the original account's case) sit exactly on
  that wording, so treat any such topic as high-risk.
- Compliance boundary (four rules, check each draft against them):
  1. The article itself must be substantive: dates genuinely verified,
     the reader gets the answer without clicking anything; links are only
     a "check more if you like" reference, never the point of the article.
  2. One link per article, at the end / in the references, never at the
     top as a hook; no click-bait wording ("click to see your exclusive
     lucky day", "you'll miss out if you don't click").
  3. Only link free tool pages. Paid-service links (naming, date
     selection, paid consultations) never go in — that is using sensitive
     content to sell services, which trips two rules at once.
  4. Don't collect personal information inside the article (the external
     link rules treat "provide your birth date / phone number to use this
     feature" as a violation).
- The safer option: put the link only in "read original" and don't mention
  jumping anywhere in the body. A QR code in the body is a common
  practice but is bound by the same no-inducement rule — the wording
  around it must not induce clicks.
- Sources for the rules above are third-party write-ups, not the platform's
  own text; for the authoritative wording, check the official account
  platform's rules-and-cases section in its own app.

## Lessons from real runs

- The dedupe script keeps the first id in the batchget list because
  batchget returns the newest draft first. An older version kept the last
  id and deleted the new draft instead. Keep a backup beside the script
  when you fix dedupe logic.
- Run the draft script only after sourcing the server env file, or it
  fails with missing app-id / app-secret variables. The publish script
  should source it.
- A draft built a minute ago may not appear in batchget yet. Wait two
  minutes and check again before calling it a failure.
- WeChat drafts drop hyperlinks from the body text, so links live only in
  article.html and readers see plain-text URLs in the draft. This is
  platform behaviour, not a bug in the chain.
- The Mac copy of the builder script can lose its +x bit (direct run fails
  with permission denied). Run it via `python3 <script> …` instead of
  fixing the bit each time.
- The builder renders a trailing HTML comment in the .md
  (`<!-- verification notes… -->`) as VISIBLE article text: it appears
  escaped (`&lt;!-- … --&gt;`) in a span right after the sign-off, and a
  URL inside the comment gets anchor-converted too (so the link count
  doubles). Keep internal notes in the .md, but strip the comment from
  article.html before publishing — a regex removing the escaped comment
  works on the escaped form — then re-verify: comment 0, anchors 1.
- Media ids are long. Never hand-copy one for a lookup. Take it from
  batchget output inside the script or command.
- A draft/delete that returns "invalid media id" does not always mean the
  id was wrong: the draft may already have been removed before the call.
  Do not repeat the delete. Run batchget and let the outcome decide:
  total back to the expected count and the title absent means the draft
  is gone.
- Long commands sent to a shared terminal by typing can arrive truncated
  or garbled in the input line (seen twice: a ~370-char command lost its
  trailing quote and dropped into `>` continuation; a short command
  arrived scrambled). Write long commands to a script file and run the
  file instead; screenshot the input line and confirm it reads right
  before pressing Return; discard a garbled line with Ctrl+C, never
  execute it.
- Daily auto-write (a scheduled run each morning): each run takes the
  first pending title from the title library, checks the server ledger /
  draft box for whether a draft was already pushed that day (skip silently
  if so), otherwise writes the next article through the full chain (fresh
  facts, build, cover, push, verify, record) and reports to the writing
  side chat. If the title library is empty, it reports once that new
  titles are needed and never invents titles. It never touches the other
  morning automation.
- Second daily article (same schedule, second piece each day; in the
  original this was an elderly-counseling essay positioned as "a
  consultant as a local-style counselor" — the article answers a question,
  it does not tell a fortune): one real dilemma per piece, opened with the
  question itself, addressed to "you"; no determinism ("fated"), no
  absolutes ("will certainly"); the specialty topic only explains why it
  feels stuck, never as the verdict; ends with one concrete action for
  tonight, no golden-sentence close. Titles name the specific situation,
  never an assertion or a secret (good: a title quoting the exact dilemma;
  bad: a title promising an outcome — the misleading-title pattern that
  got the original account flagged). ~1000–1500 words. Topics: the user's
  real consultation questions first; otherwise a topic from the viral pool
  (topic only, never the sensational title or wording); used topics are
  logged in a tracker file. Compliance: complete in itself, no paid-service
  links, no "add me for a detailed reading", no birth-data collection; no
  link unless a free tool page genuinely fits. Same build/push/verify/
  record chain as the main article, pushed second (both articles share
  article.html and cover.jpg on the build machine — push the main article
  first, then overwrite with the second).
- Trust API return values over copied notes. An old media id was once
  miscopied by one character in the publish record, and only the API value
  was right.

## Paths and files

- Build-machine project root: `~/<your-project-path>/`, with the tool
  folder `<your-publish-tools>/` inside it.
- The article folder for the factual line is `<your-article-folder>/`
  under the project root. It holds the Markdown draft, article.html, the
  assets folder with cover.jpg, and the publish record.
- On the server the chain lives in `/opt/<your-publish-tools>/` with the
  publish script, the dedupe script, the ledger log and `.env`. The
  server-side draft script lives at your API-service scripts path. The
  server publish script checks the ledger for the title first and warns
  when that title was published before, because a group-sent draft
  vanishes from the draft box and an empty box does not mean it was never
  sent.
- The terminal window is shared with other tasks, so check the terminal
  is idle before you type, open a fresh terminal for your own work and
  never type into a terminal another task is using.
- Write build-machine files through the machine's own file channel and
  verify byte-for-byte with an upload round-trip and md5, because the
  VM-side file tools only touch the VM copy.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [WeChat Official Accounts Platform](https://mp.weixin.qq.com/) is where the user sends a draft by hand, because the unverified account has no group-send API. Carry the draft title and media id into that step and verify the draft is the new one before the user taps send.
