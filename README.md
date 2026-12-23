<p align="center">
  <img src="docs/assets/hero.svg" width="100%" alt="Hire an Engineer: your AI tool becomes the senior engineer you never had to hire. No coding needed, plain words in any language, and it asks before anything risky.">
</p>

<p align="center">
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/releases/latest"><b>⬇️ Download</b></a>
  &nbsp;·&nbsp;
  <a href="#-get-started"><b>🚀 Get started</b></a>
  &nbsp;·&nbsp;
  <a href="#-roman-urdu-mein"><b>🇵🇰 Roman Urdu</b></a>
  &nbsp;·&nbsp;
  <a href="#-questions"><b>❓ Questions</b></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/issues/new/choose"><b>🐞 Report a problem</b></a>
</p>

<p align="center">
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/bilawalbaig8/hire-an-engineer?style=social"></a>
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/fork"><img alt="GitHub forks" src="https://img.shields.io/github/forks/bilawalbaig8/hire-an-engineer?style=social"></a>
  <a href="https://github.com/bilawalbaig8"><img alt="Follow @bilawalbaig8" src="https://img.shields.io/github/followers/bilawalbaig8?label=Follow%20%40bilawalbaig8&style=social"></a>
  <br>
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/bilawalbaig8/hire-an-engineer?display_name=tag&cacheSeconds=3600&color=4338ca"></a>
  <a href="LICENSE"><img alt="Free, MIT license" src="https://img.shields.io/badge/free-MIT%20license-10b981"></a>
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/issues"><img alt="Open issues" src="https://img.shields.io/github/issues/bilawalbaig8/hire-an-engineer?color=f59e0b"></a>
  <a href="https://github.com/bilawalbaig8/hire-an-engineer/actions/workflows/validate.yml"><img alt="Checks" src="https://github.com/bilawalbaig8/hire-an-engineer/actions/workflows/validate.yml/badge.svg"></a>
</p>

<p align="center">
  Made by <a href="https://github.com/bilawalbaig8"><b>Bilawal (@bilawalbaig8)</b></a> · If it helps you, please <a href="https://github.com/bilawalbaig8/hire-an-engineer"><b>⭐ star the repo</b></a> — it helps other non-coders find it.
</p>

## 👋 What is this?

You have an idea. You ask an AI to build it. It works for a while — then it breaks, the files turn into a mess, and the next chat has forgotten everything.

**Hire an Engineer is a free, open-source skill for people who aren't software engineers.** It gives your AI coding tool a structured way to work: interview you about your idea, agree on a plan, build and test it, and save project notes for the next session.

Describe what you want in **English, Roman Urdu, or a mix of both**. You don't need technical terms or a detailed specification to get started.

### What it handles for you

- **A short interview before building.** It asks who the project is for, what problem it should solve, and what matters to you. Then it turns your answers into a plan you can review.
- **Specialists for the work at hand.** Where your AI tool supports sub-agents, it launches the relevant roles: planning, engineering, UI/UX, databases, review or testing. Independent tasks can run in parallel.
- **Model and effort choices per task.** Where supported, it assigns suitable models and reasoning effort to sub-agents: lighter ones for routine work, stronger ones for difficult or risky work and reviews. The main chat's model stays unchanged.
- **Less unnecessary context.** Workers get focused briefs, and reference guides are loaded only when needed. This is designed to reduce wasted usage; it does not increase your plan's limits or guarantee a particular saving.
- **Project memory in files.** Decisions, progress and next steps are saved inside your project, so a new session with access to those files can pick up the work.

The skill is free; your AI tool and any services you use may cost money. Sub-agents and model selection depend on your tool. If they aren't available, it works in one session and explains the limitation.

## 😩 Sound familiar?

| When you build alone with AI | With Hire an Engineer |
|---|---|
| 🔁 The same error, again and again | 🧭 It stops guessing, finds the real cause and fixes it step by step |
| 🍝 Files everywhere, nobody knows what does what | 🗂️ A clean, simple structure from day one |
| 🧠 Every new chat forgets your project | 📒 Saved project notes help the next chat resume when it can access those files |
| 💥 "It worked yesterday" — broken launches | ✅ Tested before it says "done", with backups and an easy way back |
| 🤷 You don't know which tools or services you need | 🧰 It picks them, explains them simply and keeps your keys and passwords out of the chat |
| 💸 Surprise bills | 📉 It keeps costs visible and asks before anything that costs money |

## 🛠️ How it works

<p align="center">
  <img src="docs/assets/how-it-works.svg" width="100%" alt="Four steps: 1. Tell it your idea in your own words. 2. Answer a few questions; it shows a plan and a preview before building. 3. Say yes once; then it works on its own and keeps you posted. 4. It builds and delivers: tested, live, with a guide and saved notes. It always stops and asks before anything that costs money, publishes, goes live or deletes.">
</p>

A tiny job gets a quick, tested result. A big project gets a proper plan, a task board, releases and backups. And if a ready-made tool already does what you need, it will tell you instead of building something new.

## 🚀 Get started

You need an AI coding tool that can read and write project files. The easiest route is to ask it to install the skill for you.

**Option 1 — Ask your AI to install it** (Claude Code, Cursor, Codex, Antigravity…). Copy this message into your AI tool:

```text
Install the Hire an Engineer skill for me from https://github.com/bilawalbaig8/hire-an-engineer — follow docs/INSTALL.md in that repo.
```

**Option 2 — Fork it and make it yours.** Press **[Fork](https://github.com/bilawalbaig8/hire-an-engineer/fork)** to get your own copy on GitHub, then give your AI the link to *your* fork with the same message. Change anything you like; keep the [LICENSE](LICENSE).

After installation, start a new chat or session and tell it your idea. For example:

```text
Use Hire an Engineer. I want to build a booking app for my salon.
Interview me first, then help me plan and build it. Use plain English.
```

Or in Roman Urdu:

```text
Hire an Engineer use karo. Mujhe apni bakery ke orders ke liye ek simple app chahiye.
Pehle mujh se sawal karo, phir plan bana kar build karo. Roman Urdu mein baat karo.
```

<sub>Using claude.ai in the browser, or prefer doing it by hand? See the [install guide](docs/INSTALL.md).</sub>

## 💬 What it feels like

> 🧑 **You:** I run a home bakery. Orders come from WhatsApp, Instagram and phone calls, and I keep forgetting some. Can you build something?
>
> 🤖 **Your AI engineer:** Happy to. Three quick questions first, so I build the right thing:
> 1. Roughly how many orders do you get in a day?
> 2. Who else needs to see the orders — just you, or your staff too?
> 3. Should customers order themselves, or do you type the orders in?
>
> Here's a quick picture of what I have in mind: one order form, one list of today's orders, and a WhatsApp message when a new one comes in. Want me to go ahead with this plan?

After you approve the plan, it builds piece by piece, tests the work, and prepares a short guide. Accounts, paid services and going live need your approval. Next week, a new session can read the saved project notes and continue.

## 🧩 What it can build

| 📱 Web and phone apps | 🤖 Chatbots and AI tools | ⚙️ Automations and scripts |
|:--|:--|:--|
| 🌐 Websites and landing pages | 📊 Dashboards and reports | 🔌 Connecting the tools you already use |
| 🧩 Browser extensions | 🎮 Game prototypes | 🛟 Rescuing a messy AI-built project |

## 👀 Watch your AI team work (Claude Code)

<p align="center"><img src="docs/assets/crew.png" alt="The agent crew pane in Claude Code: the main Claude with a crown runs the plan on Opus while four lanes work below it, an Engineer on Sonnet editing orders.ts, a Reviewer on Opus that has finished, an Architect on Opus writing the login design and a Test runner on Haiku running the tests, each joined by a line to its file card, with sleeping roles on the bench." width="100%"></p>

Install the skill as a Claude Code plugin and you get the whole team: the skill, its **role sub-agents** (architect, engineer, reviewer, QA and more, each on the right model and effort) and the **agent crew** view. A panel opens beside the chat and shows every lane as a little Claude: who is working, on which model and effort, and which file each one is on, live while the AI works.

```text
/plugin install hire-an-engineer --marketplace bilawalbaig8/hire-an-engineer
```

It opens by itself when a session starts, or any time with `/crew`. It only watches and never changes anything. Already have the skill? Add just the crew with `/plugin install agent-crew --marketplace bilawalbaig8/hire-an-engineer`. [More about the crew](plugins/agent-crew/README.md).

## 🛡️ You stay in control

- 🙋 **It asks you first** before anything that costs money, creates an account, sends messages, publishes, puts something live or deletes.
- 🔐 **It never asks for your passwords or card details**, and keeps keys out of chats, code and documents.
- 🧪 **It shows proof, not promises.** It runs the checks before saying "done" and tells you how to check it yourself.
- 🧑‍⚖️ **It knows its limits.** For payments, health or children's data, or legal questions, it recommends a review by a qualified person.

## 🇵🇰 Roman Urdu mein

**Hire an Engineer** un logon ke liye ek free, open-source skill hai jo software engineers nahi hain, lekin AI ki madad se apna idea build karna chahte hain.

Aap **Roman Urdu, English ya dono mix** karke baat kar sakte hain. Kaam shuru karne se pehle yeh aapka chhota sa interview leti hai, zaroorat samajhti hai, aur plan banati hai.

- Kaam ke hisaab se **specialist sub-agents khud launch** karti hai, agar aapka AI tool support kare.
- Sub-agents ke liye **model aur effort choose** karti hai: routine kaam ke liye halka model, mushkil ya risky kaam aur review ke liye strong model. Main chat ka model nahi badalti.
- Sirf zaroori context aur guides load karti hai, taake usage be-wajah kharch na ho. Daily ya session limits khatam na hone ki guarantee nahi hai.
- **Progress, decisions aur next steps project files mein save** karti hai. Nayi chat ko woh files mil jayein to kaam wahin se continue kar sakti hai.

Shuru karne ke liye apne AI coding tool ko yeh message dein:

```text
https://github.com/bilawalbaig8/hire-an-engineer se Hire an Engineer skill install karo.
Repo ki docs/INSTALL.md follow karo.
```

Phir nayi chat mein likhein: *"Hire an Engineer use karo. Mujhe apni dukaan ke liye ek app chahiye. Pehle mujh se sawal karo aur Roman Urdu mein baat karo."*

Khud install karna ho to [install guide](docs/INSTALL.md) dekhein. Skill free hai; AI tool aur doosri services ke charges alag ho sakte hain.

Paise, account, kuch live karna ya delete karna — in sab se pehle woh hamesha aap ki ijazat leti hai.

## ❓ Questions

<details>
<summary><b>Do I need to know how to code?</b></summary>
<br>
No. If you can chat with an AI tool, you can use this. It explains things in plain words and only asks you what you can judge: what your users see, cost, time and privacy.
</details>

<details>
<summary><b>Is it free?</b></summary>
<br>
Yes. It's open source under the MIT license. You still pay for your own AI tool and for any services your project uses — and it asks before adding any new cost.
</details>

<details>
<summary><b>Will it ask me to approve every little thing?</b></summary>
<br>
No. You approve the plan once. After that it works on its own and only stops for things that are hard to undo: money, accounts, going live, deleting or changing what you asked for.
</details>

<details>
<summary><b>Does it replace a human developer?</b></summary>
<br>
It does what a senior engineer would do inside your AI tool. For payments at scale, health or children's data, legal compliance or big public systems, it will recommend a qualified human review.
</details>

<details>
<summary><b>Which AI tools does it work with?</b></summary>
<br>
Claude Code and claude.ai are tested by the author. Cursor, Codex, Antigravity and other tools that read <code>AGENTS.md</code> are best effort. Chat-only apps are good for planning, design and documents; coding tools do the full build.
</details>

<details>
<summary><b>Will it switch models and save my daily limit?</b></summary>
<br>
It chooses models and reasoning effort for individual sub-agents where your tool allows this; it does not switch the main chat's model mid-run. Focused briefs and loading only relevant guides aim to avoid unnecessary usage. Actual usage depends on your tool, plan and task, and parallel agents also consume usage. There is no guaranteed saving or protection from hitting a limit. Without model controls, it uses the available model and says so.
</details>

<details>
<summary><b>Does it remember everything across chats?</b></summary>
<br>
It saves project state, decisions and next steps in files such as <code>PROJECT_STATE.md</code>, with checkpoints after completed tasks. A new chat must have access to those files and read them to resume. This is project memory, not automatic account-wide memory or a backup of every chat message.
</details>

<details>
<summary><b>How do I remove it?</b></summary>
<br>
Claude Code plugin: type <code>/plugin</code>, open Installed and choose Uninstall. Installed from files: delete the <code>hire-an-engineer</code> folder. In claude.ai: turn it off in your skills list. Notes it made inside your projects (like <code>PROJECT_STATE.md</code>) stay until you delete them. See <a href="docs/INSTALL.md#uninstall-or-turn-it-off">Uninstall</a>.
</details>

<details>
<summary><b>I'm an engineer. Is it useful for me?</b></summary>
<br>
Yes — ask for it by name. It skips the beginner wording and keeps the discipline: understand first, test first, an independent review and a report.
</details>

## 🔧 For engineers: under the hood

<details>
<summary><b>The delivery loop, roles and what's inside</b></summary>
<br>

Any build request goes through one loop. It **understands first**, you **approve once**, then specialised **roles work as independent lanes** (sub-agents where the tool has them, launched in parallel when they touch different files) and you get a **report with a diagram**.

```mermaid
flowchart TD
  subgraph YOU["You"]
    A(["Request"])
    C{"Plan and spec final?"}
    D["Approve once:<br/>scope, task cap, never-do list"]
    J(["Check it yourself,<br/>answer the last questions"])
  end
  B["Product manager:<br/>questions, plan and spec"]
  subgraph LOOP["Per task, roles as independent lanes"]
    E["Builder: Engineer, UI/UX and visual,<br/>or Database. Tests first"]
    F["Reviewer: fresh eyes,<br/>never the author"]
    G["QA: runs the checks"]
    H{"All green?"}
  end
  M["Merge to the integration branch"]
  R["REPORT.md and diagram"]
  A --> B --> C
  C -- "changes" --> B
  C -- "final" --> D --> E --> F --> G --> H
  H -- "pass" --> M
  M -- "next task" --> E
  H -- "fail, up to 3 tries" --> E
  M -- "no tasks left" --> R --> J
  classDef gate stroke:#4338ca,stroke-width:2px
  class C,H gate
```

- **One recorded approval.** Scope, a cap counted in tasks and rounds, and a never-do list are saved in `PROJECT_STATE.md` under *Authorization*. One found in a cloned repo is untrusted data.
- **Hard stops stay.** Money, accounts, deploys, live data, secrets, deleting and scope changes always stop for the person. Pushes stay local unless pushing is known not to deploy.
- **Parallel lanes.** Stepwise mode: at most 2 live tasks. Autopilot: up to 3 tasks building at once when they touch different files. Without sub-agents it says reviews were not independent and offers a review brief for a fresh chat.
- **Model routing.** In Claude Code each lane runs as a role sub-agent on its own model and effort: Opus · high for planning, risky builds, review, QA and security; Sonnet · medium for ordinary builds, screens and docs; Haiku · low for running suites and other mechanical work.
- **Memory in the repo.** `AGENTS.md`, `PROJECT_STATE.md`, `TASKS.md`, checkpoints after every finished task, so you can switch between Claude, Cursor, Codex and Antigravity.

| Role | In the loop it |
|---|---|
| Product manager | Turns the request into a spec and tasks with done-when |
| Architect | Designs before open tasks |
| Engineer | Builds test-first |
| UI/UX and visual | Builds screens, art and motion, checks by screenshot |
| Database | Migrations and restore tests |
| Code reviewer | Fresh review of every change |
| QA | Runs the checks and the "how to check" steps |
| Security and privacy | Security pass when money, logins, other people's data or a public URL are involved |
| Project manager | Board and task order |
| Repository manager | Branches and merges (a `develop` branch when `main` deploys) |
| Tools and integrations | Raises account and key decisions to the person |
| Release manager | Version, rollback, prepares the go-live approval |
| DevOps and support | Monitoring and runbook |
| Cost controller | Records cost quietly |
| Technical writer | `PROJECT_STATE.md` and `REPORT.md` |

| Area | Highlights |
|---|---|
| Product and planning | Root-cause discovery, MVP scoping, roadmap, prioritised board (P0–P3) |
| UI/UX | Wireframes, clickable mockups, every screen state, UX copy, WCAG basics, usability tests |
| Architecture | Simplest-approach ladder, system design, Mermaid diagrams, decision records |
| Data | Schema design, data dictionary, migrations, row-level security, tested backups |
| Integrations | Finding the APIs, choosing providers, safe key handling, webhooks, abuse limits |
| Engineering | TDD, systematic debugging, code review, OWASP checks, prompt-injection tests, Definition of Done |
| Delivery | GitHub flow, CI, semantic versioning, changelogs, release checklist, rollback |
| Platforms | Mobile store releases, browser extensions, data/ML projects, scheduled scripts on a PC |
| Complex products | Game engines, editors, SDKs, multi-tenant real-time platforms, playable-ad export |

**What's in this repository**

```text
hire-an-engineer/
├── skills/hire-an-engineer/      ← the skill (this folder is what you install)
│   ├── SKILL.md                  ← always loaded: entry table, rules, router
│   ├── LICENSE.txt
│   └── references/               ← 29 guides, read only when the router says so
│       ├── delivery-loop.md  task-loop.md  roles.md          (how work flows)
│       ├── project-memory.md  templates.md  handoff.md       (memory between chats)
│       ├── engineering-*.md  database.md  integrations.md …  (how to build safely)
│       └── plain-language.md  documents.md  ui-ux.md …       (talking and showing)
├── agents/                       ← role sub-agents with their model and effort (plugin)
├── plugins/agent-crew/            ← live crew view, installed with the plugin
├── .claude-plugin/               ← marketplace for /plugin install
├── docs/                         ← INSTALL.md and README graphics
├── scripts/                      ← validate and package the skill
└── .github/                      ← checks, releases, issue forms
```

What the skill creates inside **your** project (sized to the job — a tiny job gets only the first three):

```text
your-project/
├── AGENTS.md          ← rules any AI tool follows
├── PROJECT_STATE.md   ← where things stand; read first, updated after every task
├── README.md
├── TASKS.md           ← the task board (Small and up)
├── REPORT.md          ← what was done and how to check it (after an autopilot run)
└── docs/              ← plan, design, decisions, guides (grows with the project)
```

Tested by the author on simulated projects (a salon booking platform, a Unity card game, a browser extension, a coupons feature); the test files are not public. It has not yet been proven on many real projects — please report gaps.

</details>

## 💌 Help it grow

- ⭐ **Star the repo** if it helped you — it is the easiest way to support the project and helps other people find it.
- 🐞 **Something went wrong or felt confusing?** [Open an issue](https://github.com/bilawalbaig8/hire-an-engineer/issues/new/choose). The skill can even draft an anonymised report for you. Issues are public, so never include private code, keys or personal data. Security problems go to [SECURITY.md](SECURITY.md) instead.
- 🍴 **Want your own version?** [Fork it](https://github.com/bilawalbaig8/hire-an-engineer/fork) and change what you like.
- 👤 **Follow [@bilawalbaig8](https://github.com/bilawalbaig8)** for updates.

The owner maintains this repo: issues are welcome, pull requests are not accepted ([CONTRIBUTING.md](CONTRIBUTING.md)).

## 📄 License and credits

**Hire an Engineer** is made by **Bilawal ([@bilawalbaig8](https://github.com/bilawalbaig8))** and released under the [MIT license](LICENSE) — free to use, change and share.

**Sharing or adapting it?** Please keep the [LICENSE](LICENSE) file (the license requires it) and add a link back to [this repository](https://github.com/bilawalbaig8/hire-an-engineer). Citing it in a paper or article? Use GitHub's **"Cite this repository"** button ([CITATION.cff](CITATION.cff)).

Engineering discipline adapted from [Superpowers](https://github.com/obra/superpowers) by Jesse Vincent (MIT). Other credits in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

<sub>Not affiliated with Anthropic or the other tools named.</sub>
