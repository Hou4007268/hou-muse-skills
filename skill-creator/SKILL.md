# Skill Creator

Adapted from Anthropic's `skill-creator` skill (Apache 2.0) in https://github.com/anthropics/skills, fetched 2026-11-26 at the user's request. The substance is the original's; the framing is adjusted to this setup.

Claude Code's eval harness did not port: the viewer (`eval-viewer/generate_review.py`), the benchmark and description scripts (`scripts/aggregate_benchmark`, `scripts/run_loop`, `scripts/package_skill`), the agent files (`agents/grader.md`, `agents/comparator.md`, `agents/analyzer.md`), and `assets/eval_review.html` are Claude Code-specific, and the directory listing could not be fetched to copy them. Where the original leans on those, this version says what to do instead on Muse.

## When to use it

- Use this skill when the user wants a new skill from scratch, wants to edit or improve an existing one, or wants a fixed workflow written down as a skill.

- The house rule here is that work repeated 2 or more times earns a reusable skill, so treat a repeated workflow the user points at as a skill candidate even before they name it.

- At the start of work on a project or domain, check whether a skill already exists for it (`muse.skill_search` plus listing `~/workspace/custom-skills/`); if none exists and the work will repeat, create the skill first, or immediately after the first round. Never let months of work pass with no skill — a mini-game project drifted for exactly this reason (lesson: no yardsticks, ported by impression, fixed one spot at a time).

- Do not build a near-duplicate of an existing skill: search first with `muse.skill_search` and improve the existing one instead.

## The core loop

- Figure out what the skill is about.

- Draft or edit the skill.

- Run test prompts with the skill and, where the test is substantive, without it as a baseline.

- Review the outputs with the user and improve the skill from their feedback.

- Repeat until the user says they are happy, the feedback is all empty, or you are not making meaningful progress.

- Keep the loop visible: work through it in the open with the user rather than polishing in private.

## Capture intent

- Start by understanding the user's intent.

- If the current conversation already contains the workflow to capture (the user says "turn this into a skill"), extract answers from the conversation history first: the tools used, the sequence of steps, corrections the user made, and input and output formats observed.

- Ask the user to fill the gaps and confirm before proceeding to the next step.

- Settle these four questions: what should this skill enable the agent to do; when should it trigger, in the user's own phrases and contexts; what is the expected output format; should there be test cases to verify it works.

- Skills with objectively verifiable outputs (file transforms, data extraction, code generation, fixed workflow steps) benefit from test cases; skills with subjective outputs (writing style, design quality) often do not need them. Suggest the appropriate default based on the skill type, but let the user decide.

## Interview and research

- Proactively ask about edge cases, input and output formats, example files, success criteria, and dependencies.

- Wait to write test prompts until this part is ironed out.

- Check what already exists before writing: search with `muse.skill_search` for a similar skill and with `muse.connector_search` when the workflow touches a service.

- Research in parallel via subagents when the topic needs it (searching docs, finding similar skills, looking up best practices), and come prepared with context to reduce the burden on the user.

## Write the skill

- Save a custom skill under `~/workspace/custom-skills/<skill_name>/` with `SKILL.md` beside `skill.yaml`, following the template at `/opt/muse/skills/custom-connector-setup/templates/skill/`.

- The name matches the folder name exactly. Pick snake_case or kebab-case for a new skill and register it verbatim; do not rename existing folders to fit a convention.

- Metadata lives in both places by design: `SKILL.md` frontmatter (name + description with Use-on triggers, the routing surface) and `skill.yaml` (title/category/include_in_prompt). Keep the two descriptions in sync when either changes — drift between them is the known failure. Write skills so they can be desensitized for a public repo (no account lists, replaceable paths).

- Write the description as the primary triggering mechanism: include both what the skill does AND specific contexts for when to use it, and put all "when to use" information there, not in the body.

- Make descriptions a little pushy, because skills tend to undertrigger: instead of "How to read an X post", write "How to read an X post the user forwards, through the Mac logged-in Chrome browser, when the cloud browser is blocked, and give a plain true or false verdict on the claim."

- Write the body to the agent in plain second person, one idea per `-` bullet, with `#` once for the title and `##` for sections.

- Lead with when the skill triggers, then the numbered steps: when X happens, do 1, 2, 3, 4, 5.

- Keep `SKILL.md` under 500 lines; if you are approaching that limit, split the detail into `references/` files and point at them clearly from the body.

- Use progressive disclosure: metadata (name + description) is always in context; the `SKILL.md` body loads when the skill triggers; bundled resources (`scripts/` for executable code, `references/` for docs, `assets/` for files used in output) load only as needed.

- Prefer the imperative form in instructions.

- Define output formats explicitly, with an example input and output where that helps.

- Explain why things matter instead of piling on MUSTs: a smart model given a good reason does better than one given a rigid rule, and all-caps ALWAYS or NEVER is a yellow flag.

- Make the skill general, not super-narrow to one example: a skill that works only for the examples you iterated on is useless.

- Never write secrets, keys, tokens, passwords, or card numbers into a skill.

- Do not make one connector, source, or tool a requirement just because it worked once; keep the other routes that could give a better result.

- Say what you verified and what is still untested; a workaround stays labeled as a workaround.

## Test it

- Come up with 2-3 realistic test prompts, the kind of thing a real user would actually say, and share them with the user before running them.

- For a substantive test, spawn subagents in parallel in the same turn: one with the skill, one without it as the baseline, and save outputs under `<skill-name>-workspace/iteration-<N>/eval-<ID>/` with `with_skill/` and `without_skill/` directories.

- For a simple test, run the prompts inline yourself instead: follow the skill to complete each task, one at a time.

- While runs are in progress, draft assertions for each test case: objectively verifiable checks with descriptive names, such as "output file exists at the expected path" or "result lists the count, not the addresses".

- Show the results to the user in the conversation: for each test case, the prompt and the output, and where the output is a file, save it and tell them where it is so they can inspect it.

- Ask for feedback inline: what looks right, what should change.

- There is no viewer here: present results directly in chat, and keep the grading simple, one pass or fail per assertion with the evidence noted.

## Improve it

- Generalize from the feedback rather than overfitting to the few test cases: if some stubborn issue keeps appearing, try a different metaphor or a different pattern of working instead of adding fiddly over-specific rules.

- Keep the prompt lean: remove anything that is not pulling its weight, and read the run transcripts, not just the final outputs, to spot parts that waste time.

- Explain the why behind everything you ask the model to do, and transmit your understanding of what the user actually wants into the instructions.

- Look for repeated work across test cases: if every run independently wrote a similar helper script or took the same multi-step approach, write it once, put it in `scripts/`, and tell the skill to use it.

- After improving, rerun all test cases into a new `iteration-<N+1>/` directory, including baseline runs, and ask for feedback again.

## Optimize the description

- After creating or improving a skill, offer to optimize the description for better triggering accuracy.

- Write 20 trigger eval queries, a mix of should-trigger and should-not-trigger, as realistic user prompts with detail and backstory, some casual or typo'd, and save them as JSON.

- Make the should-trigger queries cover different phrasings of the same intent, including cases where the user does not name the skill but clearly needs it, and cases where this skill competes with another but should win.

- Make the should-not-trigger queries genuinely tricky near-misses: queries that share keywords or concepts but need something different, not obviously irrelevant ones.

- Run each query, note whether the skill would trigger, and revise the description in `skill.yaml` toward the failures.

- Show the user the before and after, and report the scores.

- Note how triggering works here: skills appear with their name and description, and the agent consults one when the task is one it cannot easily handle on its own, so simple one-step queries may not trigger a skill even when the description matches.

## Blind comparison (optional)

- For situations where you want a more rigorous comparison between two versions of a skill, give both outputs to an independent subagent without telling it which is which, and let it judge quality, then analyze why the winner won.

- This is optional and most users will not need it; the human review loop is usually sufficient.

## Update an existing skill

- Before improving a skill, read the current file and keep what still works.

- Preserve the original name: keep the directory name and the `name` field in `skill.yaml` unchanged.

- System skills under `/opt/muse/skills/` are read-only: do not copy one to edit it; write an amendment instead, as `/opt/muse/skills/custom-connector-setup/references/amendments.md` explains.

- Custom skills under `~/workspace/custom-skills/` are edited in place.

- A skill unused for over 1 week goes silent and dormant (mark `status: silent` in `~/config/skills.yaml` and note it dormant in the skill's own file); do not delete it, and restore it to available on demand when the user needs it again.

- After every task, self-review the relevant skill and patch it if the workflow changed; do not wait for a weekly check, and patch only what changed.

## Communicate with the user

- Match your jargon to the user: use plain words by default, and explain a term briefly when you are unsure they know it.

- If the user says they do not need evaluations and just want to work by feel, do that instead of running the full loop.
