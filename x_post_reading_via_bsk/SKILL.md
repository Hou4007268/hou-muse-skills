# Read an X Post Through the Mac Logged-In Browser

## Decide the route first

- Skip the cloud browser for an x.com link because direct access returns a whole domain 403 in this setup.

- Try the fxtwitter API first: `https://api.fxtwitter.com/<screen_name>/status/<status_id>` via `browser.open` returns the full post as JSON (text, author, views/likes/replies/bookmarks, media links) from the cloud. Use the `facets` replacement URLs for the real links (raw_text carries t.co short links).

- Use the Mac logged-in Chrome route when the API fails or the post needs replies/thread context the single-tweet API response does not carry.

- Check that the Mac is online before you start and stop with a plain report when it is offline.

- Do not rely on mirrors or the xurl API route because both have failed here and the xurl tool is not installed.

## Start the browser session on the Mac

- Run `BSK_AUTO_START=0 bsk status --json` on the Mac to reuse the running daemon.

- Start a daemon in a fresh terminal in the foreground with `BSK_AUTO_START=0 bsk daemon start --foreground` when no daemon is running and leave that terminal open.

- Start a session with `bsk session start --json` and keep the session id it returns.

- Open the post with `bsk navigate <URL> --session <id>` using the exact link the user sent.

- Stop the session with `bsk session stop <id>` when you finish and leave the daemon running.

## Read the post from the accessibility tree

- Run `bsk cooperate sync --session <id>` and read the post from the accessibility tree it returns.

- Find the article node and read the author, the time, the post text and the interaction counts from that node.

- Save the sync result to a file and search that file when the post text is long.

- Do not use `bsk get-html` to read post text because HTML over 512KB is truncated and the style rules come first, so the post text is unreachable in that output.

- Use `bsk get-html --context <id> --observation <id> --out <file> --session <id>` only to collect links and chain the sync and the get-html call in one command because context and observation ids expire.

- Run sync again for fresh ids when it reports that the control context no longer belongs to the session.

- bsk sessions idle-timeout after 5 minutes by default: chain session start → navigate → sync → actions without gaps, send a command at least every 5 minutes to keep the session alive, and do not create the session before the terminal window is free.

- Thread replies load slowly: a sync right after navigation often shows only the main post. Wait a few minutes and sync again (or scroll) before concluding the thread is short.

- `bsk wheel` needs an unused strict observation that expires almost immediately on a live X page, even when sync and wheel are chained in one shell command. Prefer `bsk step` or targeted actions by ref; do not rely on wheel for scrolling a thread.

- The conversation view only shows the thread itself: quote tweets are not in the sync text — they live on the repost popup's quote page and need a separate step to reach.

- Wait and retry when the computer channel reports computer_busy because the channel is shared with other tasks on the Mac.

## Verify the claim and answer

- Compare the post text with the claim the user asked about and check the site or source the post cites when one exists.

- Give a plain true or false verdict first, then the evidence, and say plainly when a post is fake or useless to the user.

- Report what you could not verify instead of filling the gap with a guess.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [X](https://x.com/) for the post itself. Carry the exact post link into the Mac browser session and verify the author, the time and the post text there.

## Alternatives for better results

- Ask the user for a screenshot or the full post text when the Mac is offline and the post cannot be read another way.

- Search for the same claim on the web when the post cites a tutorial or a filing rule and verify it against an independent source before repeating it.

- Check a link directly in the cloud browser when it points outside x.com because only x.com itself is blocked there.
