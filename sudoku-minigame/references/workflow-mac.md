# Workflow and build-machine operations (Canvas mini-game)

> Sanitized for publication. The original describes one developer's VM →
> Mac → WeChat pipeline. All personal paths, account names, device ids,
> dates, byte counts, hashes and filing specifics have been replaced with
> placeholders. The pipeline shape and the failure lessons are unchanged.
> Replace "build machine" with your own machine and "platform CLI" with
> your platform's tooling.

## Standard pipeline: edit in the dev VM, verify on the build machine

1. Edit code only in the dev VM. The source of truth is
   `~/<your-project>/`. Don't touch the build machine's files directly,
   don't touch the reference build (read-only对照), don't submit anything
   to the platform.
2. After every file change run `node --check`. Add a regression assertion
   to the smoke test for every fix and run the suite until fully green
   before continuing. (The example suite was 156/156 at one point and grows
   with each fix — go by the actual run, not by a remembered number.)
3. Package: `cd ~/<your-project> && zip -r ~/<your-project>.zip . -x ...`
   (use the actual command for the run), record byte size and md5.
4. Transfer to the build machine: use the file channel's write into the
   build machine's project directory (`~/<your-project-path>/`). The
   relative path must be under the VM home — absolute paths are rejected.
   Files under `/tmp` must be copied into the workspace first.
5. After writing, upload the build machine's file back and compare md5
   byte-for-byte. A tool "ok" alone doesn't count. Uploads land in the VM
   under `~/uploads/<uuid>/`, not under the workspace uploads folder.
6. On the build machine, unzip (delete the zip after verifying), then open
   the project with the platform CLI and compile — zero errors before any
   preview. The compile command shape is
   `<platform-devtools>/wechatidecli open --project "<build-machine project dir>"`.
   GUI import doesn't work — the background mode can't open the OS file
   picker, don't try it. "Zero errors" means 0 items in the problems panel
   + no project errors in the build log: red console text whose stack is
   entirely inside the devtools app bundle is the tool's own internal error,
   not a project error — don't chase it. The devtools resource tree doesn't
   refresh on external changes (a deleted zip may still show in the tree) —
   trust the terminal `ls`, not the tree.
7. Screenshot-verify (looks comfortable first, sizes second), then send the
   preview QR code. Preview codes expire in ~25 minutes — only send a fresh
   one when the user says they're ready, never in advance. Don't tap upload
   here — that's for submission.
8. Taps in the simulator may not fire (background-input clicks don't become
   touch events). Navigation issues are judged on a real device — don't keep
   re-tapping in the simulator.

## Channel failure: file writes report a destroyed channel

- Symptom: file writes fail with a channel-destroyed error, repeatedly.
  Connection health checks on both channels report healthy, and repairing
  via the machine's own repair (web target) doesn't help. Health showing
  healthy ≠ the write channel working.
- Fix in the original setup: repair through the recovery device's
  connection repair with the native target (repairing the native gateway
  through the surviving web channel). It worked immediately after the
  repair.
- Lesson: if the web repair doesn't fix it, switch to the native channel
  repair — don't hammer the same command. The fallback when repair fails is
  remote storage plus the user downloading the file.

## Shared-terminal operations

- The controllable terminal on the build machine is one shared window;
  other projects use it too. Confirm it is idle before using it.
- A fresh terminal can stop at a shell init prompt (insecure directories):
  answer `y` to continue. In that terminal `y` is also a file manager's
  entry key — if you land in the file manager, press `q` to exit. Confirm
  the reply landed (screenshot shows the `y` typed and a fresh prompt)
  before treating it as done. An unconfirmed `y` can linger in the input
  buffer and corrupt the next command (seen: it turned another task's
  command into a nonsense command and broke a gate command).
- A fresh terminal may default to an SSH session to a cloud server — don't
  run build-machine-local paths in it. Run `hostname; pwd` first to confirm.
- Clicking the terminal content area once only selects the terminal tab;
  typing is rejected. Double-click the content area to focus the input box
  before typing.
- After a split view, focus is unreliable: a receipt saying "resolved to
  terminal N" can't be trusted — keystrokes land in whichever pane holds
  keyboard focus. In a shared split window, screenshot to confirm your
  command landed in your target pane before pressing Return. While another
  project is active in that window, don't type in it — open a fresh
  terminal (Ctrl+Shift+`) for your own work.
- A remote-control session expires after about 9 minutes; expiry reports
  "no target window is bound" — reopen the session and reactivate the
  window. Every action needs the latest observation id, or it goes stale.
  The control channel is single-slot and shared with other tasks; when
  another task holds it you get a busy error — wait. File operations and
  observation still work while waiting. Use background input (activate
  without bringing to front) while the user is active on the machine, to
  reduce disturbance.
- Don't type commands in a shared terminal while the user is active on the
  machine. Crosstalk has happened (commands landing inside the user's own
  typing) — only work in a clean terminal.

## Version bumps

- Before bumping a version, grep the whole tree for the old version number
  and check every hit one by one. Never truncate grep output with head — a
  truncated grep has hidden missed assertions before.
- Before writing test files back, grep for hardcoded paths. Test files can
  hardcode a dev-VM absolute path that would overwrite the build machine's
  good version (which uses build-machine absolute paths). Standardize on
  `process.cwd()` before writing back.
- A shared library file under `/tmp` gets cleaned by the OS and the VM —
  check it exists before a regression or gate run; if missing, copy it from
  the tests directory.

## Filing-related files

- Filing status and remaining steps live in a state file in the workspace;
  the filing upload script lives on the build machine (with a VM copy).
  Filing step 2 takes ~10 working days for review; step 3 needs an SMS
  verification code after step 2 passes — don't touch step 3 now.
- Filing screenshots (9 in the example) live on the build machine's desktop
  (with a VM copy). Each must carry the game name, be within the platform's
  size range (example: 60KB–5MB), and all 9 must differ from each other. A
  screenshot near the lower size bound can pass or fail depending on whether
  the platform counts bytes as 60,000 or 61,440 — if one sits on the line,
  submit a higher-quality re-encode of the same pixels (same content, larger
  file), not a different image.
- The filing step-2 upload component has a race: a small file uploads so
  fast it finishes before the component's async image validation completes,
  and the file stalls in the upload queue unsubmitted. Pushing entries into
  the component's file lists manually or calling its callback doesn't bypass
  the check (validation reads data the component notified to the parent form
  through the normal flow, not the display layer). The working path is
  delete-and-re-upload through the normal flow.

## Platform settings todos

- Still owed: UGC declaration, order-center path, privacy authorization
  popup, name-search restriction re-check (the account once showed a
  search-restriction notice; worth re-checking after verification), and
  real-name verification if applicable.
- Software copyright: code is complete, materials can be prepared. About 60
  days from acceptance. The application form, source program and software
  document must agree on name, version and date. Review is stricter in the
  current year — mostly AI-written code risks rejection for lack of
  originality; the example game's code is largely AI-written, which is a
  known risk.
- The privacy guidance is generated and updated, and the age rating has
  passed review. The day rewarded ads are connected, the privacy guidance
  must be updated together (F6).
