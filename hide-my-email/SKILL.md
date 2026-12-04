# Hide My Email — 自动生成 iCloud+ 隐藏邮件地址

## Purpose

Generate Hide My Email addresses on your own Mac, with randomly
generated labels, and save them to a local file for ready use.
Runs on a schedule (e.g. every 2 hours, 5 addresses per run).
Forwarding is global: every address forwards to the same destination
mailbox configured in your Apple account — it cannot be set per
address, and it can only be changed to another email already verified
in that Apple account.

## When to use

- A scheduled Hide My Email run, or any one-off request to generate
  more addresses.
- Do NOT use a Hide My Email address as a standalone login account: it
  is a forwarding alias with no separate password; sign-in still goes
  through the Apple ID.

## Setup facts (verified by repeated runs)

- Mac: your paired Mac. If it is offline, skip the run and tell the
  user the Mac is offline; do not force the operation.
- Use the iCloud domain that matches the Apple ID's region
  (e.g. iCloud.com.cn for a China Apple ID, iCloud.com elsewhere).
- Desktop file: `~/<your-path>/隐藏邮件地址.txt` (or any path you
  choose — keep it consistent across runs).
- Labels are randomly generated, e.g. `HME-YYYYMMDD-NN`. Do not use
  real names or a fixed pattern. The user may also edit this file by
  hand, so unlabeled entries may be manual adds — ask before removing
  or changing them.

## Procedure

1. Confirm the Mac is online.
2. Prefer Safari: open the iCloud Hide My Email page and create a new
   address with a random label. If the browser route fails, fall back
   to Mac System Settings > Apple ID > iCloud > Hide My Email >
   "Create new address". If the iCloud+ Safari window is gone, type
   the iCloud home URL in the start page's address bar and press
   Return — the login state usually shows directly.
3. Generate 5 per run, confirming each one.
   - Computer-control quirk: a "创建电子邮件地址" click may return
     `evidence_error` even though the click landed — re-observe to
     confirm instead of replaying it (never replay dispatched input).
     An "添加" click may fail with `stale_observation` (input not
     sent) — re-observe and retry with the fresh observation_id.
   - Label field quirk: `paste` into the label textfield may not
     land (receipt unverified, field stays empty). `fill` may not
     land either (outcome_unknown, field stays empty even though it
     ends up focused). Reliable pattern (verified, all 5 landed first
     try): click the label textfield first (click_element with its
     element_number from the fresh dialog observation), then `type`
     the label WITHOUT element_number. A `type` WITH element_number
     may only focus the field and send no text (error
     observation_required) — if that happens, just type again without
     element_number, do not re-click. The "创建电子邮件地址" button only appears after a
     label is entered.
   - Session expiry: a computer session expires after ~9 minutes, and
     a 5-address run takes longer — start a fresh session mid-run,
     re-activate the Safari window, and continue; already-created
     addresses are safe in the account. Sessions can expire much
     faster in some rounds — after a create click, an "添加" click,
     or a "返回" click, the next observe may already report no active
     session (several restarts in one run are normal). Treat any
     observe that reports no active session as the same event:
     restart the session, activate Safari, confirm the state from the
     fresh observation, and continue; nothing created is lost.
   - Apple ID session expiry / re-login block: the Safari iCloud
     session can expire between rounds — the iCloud+ page shows
     登录 again. Clicking 登录, then "通过密码登录", opens a macOS
     "通过Apple登录" sheet asking for the Mac user's login password.
     The System Settings route can instead open an "更新Apple账户设置
     — 部分账户服务要求你重新登录" sheet asking for the Apple ID
     password. Neither password is available to the agent: never guess
     or type one, cancel the sheet and stop the run at 0/5, and report
     that the user needs to sign in once on the Mac (Safari iCloud
     home, or System Settings > Apple ID). Later runs should then work
     without re-login as before. Do not change the schedule frequency
     over this; it is a login block, not a rate limit. Note: even with
     the iCloud login saved in a secure vault, computer control cannot
     inject it into the macOS native sheet — the sheet asks for the Mac
     local user login password, not the Apple ID password. Only the
     user typing it on the Mac (or re-logging in via System Settings
     with the Apple ID password) unblocks the Mac route; a cloud
     browser route is the alternative.
   - Verified web route: Safari iCloud home → "前往 iCloud 设置页面"
     → "iCloud+ 功能" → the 隐藏邮件地址 section shows the live count
     ("N 个使用中 / 0 个已停用") → "Show more options for 隐藏邮件地址"
     opens the management panel → "添加" opens the create dialog. The
     count on that page is the account truth — verify against this
     page after re-login and do not silently add entries to the file.
   - "Show more options" button quirk: `click_element` on the
     popupbutton may open the Safari page menu instead of the
     management panel (the AX click gets routed to the page-menu
     button). Reliable entry: coordinate-click the ••• circle at the
     card's bottom-right (0-1000 window coords, e.g. around
     [297, 635]) — it opens the panel directly. If the button click
     misfires again, close the menu (Escape or click the card area)
     and use that coordinate on the ••• circle instead of re-clicking
     the button.
   - List already expanded: the ••• click may do nothing because the
     page already shows the address list expanded — the management
     panel is already open. Check first: if the list and an "Add"
     button are already visible, click "Add" directly instead of the
     ••• circle.
   - Safari sheet button clicks: `click_element` by element_number on
     sheet buttons can return `clicked_covering_surface` with no
     effect even after raising the window; `click_element` by label
     works (route `sheet_label_press`). If a label is ambiguous (two
     取消), Escape dismisses the topmost sheet, or use the
     element_number of the sheet's own button. System Settings sheet
     buttons do respond to number clicks.
   - Count discrepancy: System Settings may show a different count
     than the desktop file. Note the gap; verify against the address
     list after re-login and do not silently add entries to the file.
   - The "添加" button's element number shifts between list reloads:
     re-observe the list before clicking it each time, never reuse a
     number from an earlier list view.
   - The label textfield's element number also shifts between dialog
     opens: always take the numbers from the fresh observation of
     that dialog, never from an earlier address's dialog.
   - The desktop file has a header block ending in "共 N 个地址": keep
     that count in sync with the number of addresses in the file when
     appending.
   - Channel contention: another task using the same Mac's computer
     channel can steal the front window, causing `computer_busy` and
     `stale_observation`; re-activate the Safari window (background
     input is fine) and retry with a fresh observation_id. Do not
     replay input that was already dispatched.
   - Pause after unconfirmed result: if a `computer.observe` times out
     (120s), the channel can pause with "an earlier action's result
     could not be confirmed" and stays paused until the user sends a
     new message from that Mac — a scheduled run cannot resume it.
     Stop the run, save whatever succeeded to the desktop file, and
     report the pause; the missing address(es) wait for the next
     round. Sessions also expire after ~9 minutes; start a fresh one
     when needed.
   - Partial type: a `type` can dispatch only part of the text (field
     stopped mid-label). Observe the field value first; type only the
     undelivered remainder — never retype the whole label, which would
     duplicate the landed prefix.
   - Outcome_unknown type: a `type` can fail with `outcome_unknown`
     ("input target closed or changed before dispatch") and send
     nothing. Observe the field first: if it is still empty, the text
     never landed and typing it once now is safe; if any text landed,
     type only the missing remainder.
   - Evidence_error while the page is still loading: a label-field
     click or a `type` can fail with `evidence_error` ("app or browser
     page isn't verified yet ... a page that is still loading clears
     on its own") even though the input actually landed. Re-observe
     with `computer.observe` mode=current first: if the field is
     focused / the text is in place, continue without replaying; only
     type the missing remainder if the observation shows it absent.
     Same rule as the create-click evidence_error — never replay
     dispatched input blindly.
   - Transient node_offline: a click can fail with the Mac briefly
     offline; check the device list — if it is back online,
     re-observe to confirm the click never landed, then retry it once.
4. Append each new address to the desktop file, preserving existing
   content. Format per line:
   `YYYY-MM-DD HH:MM | 标签 | 新地址`
   Read the file back to verify the append.
5. Report in chat only: how many addresses were created in this
   run, and the total count now in the file (count only, too much
   detail to read). Do not list the new addresses or their labels
   in chat.

## Rate limits — stop, do not retry

- If any limit message appears ("You've hit the limit", "Try again
  later", "Email Address Limit Reached", "当前可创建的地址数量已达到
  上限", or System Settings "无法完成你的请求"), stop the run
  immediately. Do not retry and do not try to catch up next run.
  Report how many succeeded in this run.
- This is a rolling-window limit, not a fixed daily cap: e.g. one
  round may make only 1 of 5 before hitting the limit, then the next
  rounds succeed 5/5. Running too frequently (e.g. every 30 minutes,
  5 per run) triggers the limit repeatedly; spacing runs out (e.g.
  every 2 hours) avoids it.
- Do not change the schedule frequency yourself; wait for the user to
  confirm a change.
- Community reports (not Apple-official) put the total Hide My Email
  cap around 750 addresses. Do not treat 750 as an official limit.
- Count check: if the System Settings count and the web count
  diverge, note the discrepancy; do not silently "fix" the file.

## Never do

- Never delete an address to make room: deactivation can be undone,
  deletion is permanent.
- Never ask the user for a verification code for this task.
- Never invent addresses or claim success when a run failed; report
  the failure and the next step.

## Status

- Created under the rule: work repeated 2+ times is saved as a
  reusable skill; a skill unused for over 1 week is set to
  silent/dormant, not deleted, and restored on demand.
- status: available
