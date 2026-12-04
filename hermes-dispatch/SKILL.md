# Hermes dispatch — 把任务派给另一台机器上的 Hermes agent

## Purpose

Muse 派活给 Hermes 的标准流程：写任务简报文件 → 建看板任务 → 指派执行者 →
推一次派发 → 等结果文件 → 读回验证。Hermes 与 Muse 不互通记忆和文件，
所有上下文必须写进任务简报里。

## When to use

- 需要把一个 Mac 本地任务交给 Hermes 独立执行（不再占共享终端窗口），
  尤其是多任务并行、长耗时任务。
- 不要用 Hermes 做需要 Muse 记忆、聊天上下文或 VM 上文件的活——先把
  需要的上下文写进简报文件再派。
- 不要用 Hermes 绕地区/风控限制。不要让它碰密码、密钥、2FA。

## Verified facts

- Hermes 常驻运行：网关 + 看板自动派发，约 60 秒一轮，最多 10 并发；
  模型走你自己的中转服务（例如一个本地 OpenAI 兼容 relay，如 Magpie）；
  本地 Web UI 在 http://127.0.0.1:<your-port>；CLI 在
  `~/<your-path>/hermes`。
- **派发入口是看板**：`hermes kanban`（SQLite 持久化，默认 board `default`）。
  不要直接写 kanban.db——走 CLI。
- **必须指派执行者**：只建任务不指派，派发会跳过（`Skipped (unassigned)`），
  任务在 ready 挂着不动。执行者见 `hermes kanban assignees`。
  只指派已配好模型的 profile；没配模型的 profile 指派后会 spawn_failed。
- **没有 fallback 链**：`hermes fallback list` 为空时，主供应商挂了不会自动切。
- 派发后网关 60 秒内会自己领走；等不及就手动推一次 `hermes kanban dispatch`。
- worker 在隔离工作区跑：`~/.hermes/kanban/workspaces/<task-id>`；
  scratch 工作区任务完成即删，**结果必须写到工作区之外的约定路径**。

## Dispatch protocol

1. 在 Mac 上写任务简报（`files.write`）：
   `~/<your-path>/hermes-handoffs/<slug>/task.md`。写清：你是谁（Muse）、
   任务目标、要读/要改的绝对路径、约束（只读/不改/不提交/不联网）、
   完成标准、结果写到 `~/<your-path>/hermes-handoffs/<slug>/result.md`
   的格式、写完后在任务上评论「完成，见 result.md」并标记完成。
2. 建任务（在自己的终端里；长正文走 `--body-file`，不要拼进命令行）：
   `hermes kanban create '<标题>' --body-file <task.md 的绝对路径> --created-by Muse --idempotency-key muse-<slug> --max-runtime 30m --json`
   返回 JSON，记下 `id`。
3. 指派：`hermes kanban assign <id> <profile>`
   （默认只有已配模型的 profile 能跑；换别的 profile 前先确认它配了模型）。
4. 推派发：`hermes kanban dispatch`，看输出 `Spawned: 1` 才算领走。
   若 `Spawned: 0` 且无 Skipped 行，看 `hermes kanban show <id>` 的 Diagnostics。
5. 等结果：`files.list` 看 result.md 有没有出现；或
   `hermes kanban show <id>` 看 status（running / review / done / blocked）。
   小任务一般 2–5 分钟。`hermes kanban log <id>` 看 worker 日志，
   `hermes kanban runs <id>` 看各轮结果。
6. 读回验证：`files.read`/`files.upload` 读 result.md，逐项核对完成标准，
   再向用户汇报。不要只看 status=done 就算数。
7. **设到期检查**：Hermes 没有“做完自动推消息给 Muse”的通道——worker
   只能写 result.md、改任务状态，Muse 必须主动去查；VM 侧的 hook 也够不着
   Mac 上的 result.md，所以用短间隔轮询代替自动汇报。派发后立即建一个
   一次性 cron（runonce，约派发后 20 分钟），到期查任务状态 + 读 result.md
   核对 + 主动向用户汇报（做完报结果，还在跑报状态并另约 15 分钟后复查，
   blocked 报原因）。20 分钟的依据：实测多轮任务分别约 13–21 分钟做完；
   不要用 60 分钟——任务做完了还要白白晾几十分钟才报。不要等用户来问。

## Recovery

- 任务 blocked 后：修好原因再 `hermes kanban unblock <id>` 回到 ready，
  重新 assign + dispatch 即可重跑，不用重建任务。
- 终端供应商错误（exit 78，`terminal_provider`）是粘性失败，不会自动重试，
  必须先修供应商配置（额度/密钥）再 unblock。
- 连续失败 2 次触发熔断（failure_limit=2），任务进 blocked。
- `--max-retries N` 可改单任务重试上限；`--goal` 让 worker 在 judge 判定
  完成前多轮继续（适合一次跑不完的开放任务）；`--skill <名>` 强制 worker
  加载某技能；`--workspace dir:/绝对路径` 让 worker 在指定目录原地干活
  （会直接改那个目录，谨慎用；默认 scratch 最安全）。

## Known blockers

- **模型中转配置**：default profile 必须指到你实际充值/可用的模型中转
  服务（OpenAI 兼容 relay），不要让它直连一个余额不足的供应商——
  worker 会反复报 403，而充值充在另一边。先备份 `~/.hermes/config.yaml`，
  再把文件顶部的 `model:` 块改成你的模型名 / provider / base_url /
  api_key（其余行不动）；`files.read` 回读核对后，`hermes -p default status`
  应显示正确的 Model / Provider / Gateway running，relay 的 `/v1/models`
  应含该模型。改完后新派任务默认就走该中转，不用再逐任务 set-model。
  注意：`auxiliary.*` 里的 compression / curator / session_search /
  title_generation 可能仍指着别的供应商，它们报错不影响主任务。
- **改配置必须重启网关才生效**：只改 config.yaml 文件不够——网关进程
  一直拿着旧配置在内存里跑，改文件它根本不读。`hermes status` 每次都
  重读文件，看着是对的，别只信它。修法：`hermes gateway restart`
  （launchd 托管，会自动拉起；会断开当时的活跃会话），重启后
  `hermes gateway status` 应显示新 PID，网关日志出现
  `Model context warmed: <your-model>` 即证明新配置已加载。
  教训：**以后改完 Hermes 配置，先看 `hermes gateway status` 的
  PID 启动时间，再直接重启网关并核对日志里的 warmed 模型行，
  别只信 `hermes status`。**
- **换模型没落到任何 profile 上**：用户说换好了模型，重试仍崩同一个
  403——原因可能是他改的是另一个 profile，不是 default。下次重试前先核对
  `hermes -p default status` 的 Model 行；若他换的是别的 profile，就把
  任务 assign 到那个 profile，或用 `hermes kanban set-model` 把新模型
  钉在任务卡上再派。没配模型的 profile 无法顶替；不要猜模型名去
  set-model，错了也是失败一轮。
- **试跑验证**：首次打通派发链路时，用 `--provider <your-relay>` +
  你的模型做一次小试跑（`hermes kanban set-model <id> <model>
  --provider <your-relay>` → unblock → assign → dispatch，
  Spawned: 1，数分钟后 result.md 写出，任务状态 done），逐项核对
  result.md 内容后再批量派任务。

## Terminal rules (this workflow's own lessons)

- 共享终端单槽位多任务共用：动手前先确认目标终端空闲；只用自己的终端，
  绝不碰别的任务正在用的终端。
- **observation 被 evicted 时不要直接打字**：工具会 fallback 到最新的
  observation，但焦点可能已是别的任务的终端。先重新点选目标终端标签，
  确认回执 `resolved_control` 是目标终端再打字。串进去的未执行输入用
  回车执行掉（无害命令）或清掉，不要留在输入行里污染别人的下一条命令。
- `computer.session` 约 9 分钟过期，过期重开；会话过期后先 activate
  再点标签。
- 长命令先 `echo ok` 热身，确认回执后再发正文；输出写文件再 `files.upload`
  拉回读，不要靠截图 OCR 认长输出。
- **任务 id 不要从截图 OCR 认**：以 `kanban create --json`
  返回的 id 为准，或查 `~/.hermes/kanban.db` 的 tasks 表；截图小字号下
  相似字符极易看错，assign/show 会连报 no such task。
- **kanban create 的 title 是位置参数**：`hermes kanban create '<标题>' --body-file …`；漏了 title 报 `error: the following arguments are required: title`，写成 `--title …` 报 `error: unrecognized arguments: --title`——两种报错都指同一回事，别当成别的故障。
- **长命令不要直接 type 进终端**：一次 `type` 约 64 字符就可能被截断
  （长命令只进一半、停在输入行未执行）；且 AX 文本框的残值是陈旧
  镜像——以截图上的实际输入行为准。办法：把命令写进 `.sh` 文件
  （`files.write`），终端只敲一行短命令 `bash <脚本路径>` 执行；输出
  `tee` 到文件再 `files.read` 读回，不要截图 OCR 认输出。
  派发本身只需 3 条短命令时，用脚本法一次跑完，别开长会话。
