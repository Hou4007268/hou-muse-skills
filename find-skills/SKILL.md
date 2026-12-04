# Find Skills

从 `vercel-labs/skills` 的 find-skills 提炼（MIT，2026-12-04 取回，仓库 42,208★），按这边的安装方式改写过：发现流程照原文，安装不走 `npx skills add`（那是给 Claude 类 agent 的全局安装，不进我们的技能登记），走下面的第五步。

## 什么时候用

用户出现下面这些意思时用这个技能：

- 问 "how do I do X"，X 可能是个有现成技能的常见活
- 说 "find a skill for X"、"is there a skill for X"
- 问 "can you do X"，X 是个专门能力
- 想扩展能力，或提到某个领域希望有人帮忙（设计、测试、部署等）

## 发现流程

### 1. 先弄清要什么

- 领域（React、测试、设计、部署……）
- 具体任务（写测试、做动画、审 PR……）
- 是不是常见到可能已经有技能

### 2. 先查排行榜，不直接搜

先看 [skills.sh](https://skills.sh/) 排行榜：按总安装量排，最热门、最经过实战检验的在上面。排行榜上没有再去搜。

### 3. 再搜索

只读搜索，不安装：

```bash
npx skills find [query] [--owner <owner>]
```

- 关键词要具体："react testing" 比光 "testing" 好
- 换词试："deploy" 不行试 "deployment"、"ci-cd"
- 热门来源先看 `vercel-labs/agent-skills`、`ComposioHQ/awesome-claude-skills`

常用类别与搜词：Web 开发（react/nextjs/typescript/css/tailwind）、测试（testing/jest/playwright/e2e）、DevOps（deploy/docker/kubernetes/ci-cd）、文档（docs/readme/changelog/api-docs）、代码质量（review/lint/refactor/best-practices）、设计（ui/ux/design-system/accessibility）、效率（workflow/automation/git）。

### 4. 推荐前先验质量

不要只看搜索结果就推荐，必须核实：

1. **安装量**：优先 1K+ 安装的；100 以下的要谨慎。
2. **来源口碑**：官方来源（`vercel-labs`、`anthropics`、`microsoft`）比不知名作者可信。
3. **GitHub 星数**：来源仓库 <100 星的要怀疑。

核实办法：GitHub API 查仓库星数与更新时间，读回 SKILL.md 原文看它到底让 agent 做什么。

### 5. 给用户看选项，等点头再装

找到后向用户报：技能名和作用、安装量和来源、了解更多链接（skills.sh 上的页面）。**只报，不装。**

用户点头后，按这边的规矩装：

1. 从 GitHub 取回该技能的 SKILL.md 全文读一遍。
2. 只提炼规则，用自己的话写进 `~/workspace/custom-skills/<技能名>/SKILL.md`；原文不整段搬，脚本不搬（hallmark / apple-design 就是这么装的）。
3. 写 `skill.yaml`（name、title、description、category、include_in_prompt: false）。
4. 在 `~/config/skills.yaml` 按字母顺序登记（`  <技能名>:\n    status: available`）。
5. 在研究笔记里记一行（`~/workspace/research_notes/INDEX.md`），说明来源与核实结果。

**不跑 `npx skills add -g -y`**：它装进 Claude 类 agent 的全局目录，不进我们的登记；`-y` 还跳过了确认。我们的安装永远要用户先点头。

### 6. 找不到时

1. 明说没找到相关技能。
2. 直接用通用能力帮用户做这件事。
3. 如果这活经常重复，提议按 skill-creator 的办法新建一个自己的技能。

## 来源

- 原技能：`vercel-labs/skills` 仓库 `skills/find-skills/SKILL.md`（全文只有一个文件，5,472 字节）。
- 配套工具：Skills CLI（`npx skills`：find / add / update）、目录 https://skills.sh/。
- 核实笔记：`~/workspace/research_notes/<topic>/note.md`。
