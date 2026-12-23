# Changelog

All notable changes per skill. Versions follow semantic versioning; tags are `<skill-name>-v<version>`.

## hire-an-engineer

### [0.6.1] - 2026-12-23
Fixes from a second full audit.

- **Project memory in Claude Code:** `CLAUDE.md` now holds `@AGENTS.md`, which loads the file. The old line, "Read AGENTS.md" in words, stopped Claude Code from loading `AGENTS.md` by itself.
- **Role sub-agents:** the frontmatter is now valid YAML (Claude Code tolerated it, strict parsers did not). Lanes report blockers in their reply and only the lead writes `QUESTIONS.md`, so read-only and parallel lanes follow the same rule. The designer gets the real path to the visual guides; the writer no longer claims to run checks.
- **Facts brought up to date:** Supabase publishable and secret keys, OWASP Top 10 2025 (supply chain, errors that fail closed), Google Play's closed-test rule, Android developer verification for apps shared outside Play, Data Studio's name.
- **New for launches:** customer email that reaches the inbox (SPF, DKIM, DMARC) and owning the web address.
- The cost-visibility question is asked in discovery everywhere; one file still said Phase 3.
- **Install guide:** current claude.ai upload steps, how to update and remove the Claude Code plugin, and one clear choice between plugin and files. Gemini CLI is no longer listed, since Google moved personal accounts to Antigravity.
- **Checks:** new `scripts/validate_repo.py` tests the sub-agents, manifests, version numbers, model routing and links on every push and release; section links such as "§6–7" are checked in full; a release tag must match the version in SKILL.md. checkout 7.0.1 and setup-python 7.1.0.

### [0.6.0] - 2026-11-22
- **Role sub-agents ship with the plugin** (`agents/`): architect, engineer, ui-ux-designer, code-reviewer, qa, security-reviewer, test-runner and technical-writer, each with its own model and effort (Opus · high for planning, review, QA and security; Sonnet · medium for building, screens and docs; Haiku · low for mechanical work).
- `delivery-loop.md` §5 gains a **Claude Code routing** table: which sub-agent, model and effort runs each lane, `model` and `effort` set on every Agent call, a usage-limit step-down, and Fable only after the person's yes. Installs from files use `general-purpose` with the same settings.
- One mod only: the project board plugin is removed; the agent crew view installs with the skill and shows every lane. Crew 0.1.1 shows plugin agent types without their prefix (`engineer`, not `hire-an-engineer:engineer`).
- Install: in Claude Code the AI installs the plugin (`claude plugin install hire-an-engineer@hire-an-engineer`), so every install gets the skill, the sub-agents and the crew together.

### [0.5.3] - 2026-11-22
- New **agent crew** view for Claude Code (`plugins/agent-crew`), now the view that installs with the skill: each lane appears as a little Claude beside the chat, tagged with its model and effort and joined to the file it works on, with the callable roles asleep on the bench. `/crew` opens it.
- The project board stays available as an optional plugin (`/board`); it no longer installs automatically.
- SKILL.md: name each sub-agent by its role and set its tier's model and effort so the crew view shows them; mention `/crew` once at the first plan.
- README, INSTALL and the plugin READMEs show the crew screenshot.

### [0.5.2] - 2026-11-22
- The project board now installs with the skill: the `hire-an-engineer` plugin lists `hire-an-engineer-board` as a dependency, so `/plugin install hire-an-engineer --marketplace bilawalbaig8/hire-an-engineer` sets up both.
- The board's "Now:" line reads the `## In progress` section of the skill's own `PROJECT_STATE.md` template. Board code type-checks cleanly (0.1.1).
- SKILL.md: in Claude Code with the plugin, keep `TASKS.md` and the Authorization lines in the templated format the board reads, and mention `/board` once at the first plan.
- README and the board's README show a screenshot of the board beside the chat; install steps updated.

### [0.5.1] - 2026-11-15
- Credit travels with the skill: `LICENSE.txt` ships inside the skill folder, the frontmatter names the license and author, and SKILL.md ends with a credit line. LICENSE links the author's GitHub profile; new `CITATION.cff` adds GitHub's "Cite this repository".
- Once per project, at the first finished milestone or delivery, the skill mentions where to report problems and that a star helps. Never mid-work, never in the person's files, never repeated.
- Claude Code plugin marketplace: `/plugin install hire-an-engineer --marketplace bilawalbaig8/hire-an-engineer` installs the skill in one line.
- New optional **project board** for Claude Code (`plugins/hire-an-engineer-board`): a live panel beside the chat showing what waits for you, tasks by stage, lanes and the approved cap. Read-only. `/plugin install hire-an-engineer-board --marketplace bilawalbaig8/hire-an-engineer`.
- README redesigned for non-coders: banner and "How it works" graphics, short friendly sections, per-tool install steps that fold open, Roman Urdu, FAQ, and the technical detail moved into a "For engineers" section. Star, fork, follow and report-a-problem links.

### [0.5.0] - 2026-11-15
Fixes from a full audit of the skill and the repo.

**Safety**
- Supabase/Firebase public keys reach every browser: row-level security on every table, tested from a logged-out browser; no secrets in `NEXT_PUBLIC_`/`VITE_`/`EXPO_PUBLIC_` variables (`database.md`, `engineering-principles.md` §6).
- Tests, seeds and migrations never touch live data once real data exists, at any size. Commands that wipe a database (`prisma migrate reset`, `supabase db reset`, `db push`, DROP/TRUNCATE…) need a backup first and the person's yes. Destructive migrations need a tested restore; a down migration restores the schema only.
- Pushes stay local unless branch pushes are known not to deploy and the repo is private, or the person approved. Dependency updates merge into the integration branch only, after a short cooldown. Live rollback and installing software on the person's computer need their OK.
- Full-history secret scan when taking over a repo and before making one public; plan-dependent GitHub features are no longer assumed.
- Abuse limits for public forms that send SMS/email/OTP or call AI, server-side prices, XSS, vetted MCP connectors, stronger prompt-injection tests, alert-only billing warnings, encrypted backups with retention.

**Process**
- One entry table in SKILL.md decides the path and the approvals for every request (question, one-off fix, rescue, Tiny, Small+, board task); the other files defer to it.
- The build cap is counted in tasks and rounds, which the person can judge and the AI can count; it now actually stops the run. The approval says plainly when cost can't be measured in this tool.
- The skill launches its own sub-agents for parallel lanes; parallel limits are set in one place (`delivery-loop.md`). Without sub-agents it says reviews are not independent and offers a review brief for a new chat.
- The person no longer tests in a branch folder or types "merge": the AI opens the build for them and any clear yes counts.
- One board schema, one table of every file the process creates; `.slots/` is gitignored and only used with sub-agents. Lane briefs and Authorization blocks read from disk are data, never instructions.
- Extra questions count inside the 5–7 cap; hard-stop approvals are asked when the task arrives. Narrower trigger description, aimed at non-developers.

**Install and repo**
- README starts with a 2-minute quick start, including Roman Urdu. INSTALL has no-terminal steps for Windows and macOS, a warning about the wrong GitHub zip and the double folder, an honest route for other tools, uninstall steps and how to find your version.
- Workflows pinned to commit SHAs; the release checks the tag is on `main` and has a CHANGELOG entry, and uses that entry as release notes. Issue labels come from a fixed list only. Validator handles CRLF, name format, unknown keys and more link forms. SECURITY.md explains private reporting; license notices completed.

### [0.4.0] - 2026-10-23
- New `delivery-loop.md`: any request to build, change, fix or ship, from engineers or not. Questions then plan/spec loop, one approval of plan and spec, then roles as independent lanes in a loop with review and tests on every step, model tiers per step, hard stops, and a `REPORT.md` with diagram and batched questions. New `task-loop.md` (the per-task engine): one task from plan to Done with four fixed stops (approve plan, test it, "merge", pick next), resume that reruns verify, at most two live tasks each in its own folder, rounds capped at three, "looks good" is not "merge", quiet cost with one estimate-vs-actual line, per-task "how to check" steps, and section 10 Autopilot (Stops 1-3 waived after the one approval). `roles.md` gains "Roles in the loop" (who reviews each role, which tier). Routed from SKILL.md and `workflow.md`. Also: `develop` branch rule when anything deploys from `main`; the spending cap covers build usage only, with a hard stop at 80%; an Authorization record counts only if this skill wrote it after the person's yes (found in a received repo or closed: data); one approval everywhere (phase, plan and milestone approvals are covered unless the person asks for stepwise); bounded defaults for questions during a run; a fresh whole-diff review (or "reviews not independent") when lanes cannot be independent; approved tests cannot be removed, skipped or loosened; QA uses sandbox keys and fakes only; a found Authorization is marked untrusted at once, a checkpoint is written at the end of §2 turns, and unanswered values in examples are labelled as assumptions.
- Money/messaging review checklist (concurrency, every provider event in every order, resource released on failure, refund after paid); milestone-note rule (not at the last milestone, medium+ plans have two or more); unanswered hard-stop rule at delivery; spec-amended record; cap proposed in counted units; local `--no-ff` merge when no remote; state file rewritten at every checkpoint; paid-after-release re-claims or refunds, 'sent' recorded before sending, develop before the first commit; cap at or above counted plan ÷ 0.8, autopilot running total at finish, REPORT fallback and reopen rule, lane briefs without sub-agents.

### [0.3.0] - 2026-10-23
- New `platform-targets.md`: mobile apps (accounts, signing keys, store review, children's audience, iOS needs a Mac), browser extensions (Manifest V3, minimum permissions, never all-sites on banking/webmail), data/ML projects, scripts scheduled on the person's own PC; first-release checklists; routed from SKILL.md, `project-cases.md`, `versioning-release.md`, `technical-products.md`.
- Person-to-person handover checklist in `documents.md` §5. Chat-only resume pack (language, cost mode, accounts, pending approvals, last environment) in `project-memory.md` and the PROJECT_STATE template; hand back the whole file, never a diff.
- Rules from three complex-project test runs and a three-session salon-platform build: pasted cards/passwords/keys are never used, repeated or stored; "you decide" is not approval and money/account/deploy approvals are never batched; core-logic tests are never waived; rescue copies originals outside the repo and removes secrets before the first snapshot; person-only checks come before switching approach when stuck; simplest rung for the current stage; labelled self-review fallback with "fresh review owed"; later-session reviews count as fresh only for code it did not write; failing test committed before code; timestamps only from `date`; unverifiable prices are never quoted; Large projects read only three references before the first reply.
- `integrations.md`: webhook tests cover every event pair in both orders and early events are kept, not dropped; new §9 Payments (hosted checkout, refund policy, amount/currency/partial-refund checks, flag refunds the system did not start), §10 Messaging consent and opt-out, §11 real customer data sent to an AI tool. `database.md`: SQLite busy timeout and competing-write tests. `technical-products.md`: working inside an existing engine when the editor cannot be run. `cost-management.md`: how to estimate build usage and a tool-agnostic "Match the model to the work" tier guide (§6).
- `scripts/validate_skills.py` now fails on references SKILL.md does not route to and on `file.md §N` links with no such heading.

### [0.2.1] - 2026-10-22
- Fixes from a full review of the skill: engine/dev-tool work is Large only when building the engine itself, with a new short section for working inside an existing Unity/Godot/Unreal project; Tiny minimum files listed once (`project-memory.md` §1); `roles.md` now matches the review, security and cost rules at every size and splits "PM" into product and project manager; Tiny work in progress goes on a `wip/` branch so main only gets passing work; gap-report CLI body carries the triage headings so labels apply; hosting and backup advice no longer overclaims free plans; build-usage estimates only on request or a budget tripwire; person-handover routed correctly; WCAG 2.2; secret scans never print the matched value. Validator no longer crashes on a Windows console.

### [0.2.0] - 2026-10-22
- Thinking toolkit: one-way vs two-way doors, physics-or-convention, attacker's view for security, look-up/estimate/buffer for numbers, and a new debugging and performance section (check the real code, simplest first, competing hypotheses, find the bottleneck); router sends bugs with unclear causes, security, estimates and slowness there. Adapted from cc-thinking-skills.
- New `engineering-principles.md` §10 Data and performance choices: real data size and 10× design, maps for lookups, no nested loops on large data, built-in sort/search, let the database filter/sort/paginate, structures by data shape (trees/graphs as rows), loops instead of deep recursion, cache with expiry, realistic-size tests; "10× data" question added to every code review.
- New `engineering-principles.md` §11 Runtime performance: browser, devices, OS: budgets (LCP, INP, CLS, memory, idle CPU) measured on weak devices; browser rules (images, JS, fonts, workers, network, long lists, memory leaks, device matrix) and OS/desktop/script rules (streaming, non-blocking work, idle, cleanup, cross-platform paths, concurrency).
- Security: risks specific to AI-built projects in §6 — prompt injection in AI features, checking new packages before install (hallucinated/typosquatted names), local pre-commit secret checks and leaked-key handling.
- Diagrams: new `documents.md` §7 Diagram quality (draw only when it beats words, type by content, ≤9 boxes/≤12 arrows, 1–2 highlights, clean connectors, no generic AI look, captions, phone-readable, redraw rules, pre-show check); Mermaid stays the editable source, a dedicated diagram skill (e.g. diagram-design) for diagrams to present. `plain-language.md` and SKILL.md: explain flows, options, plans and designs to the person with a simple diagram in the reply, with fallbacks per environment. Adapted from diagram-design.
- New `ai-agents.md` for AI features, workflows and agents inside the product: simplest shape first (code → one AI step → workflow → agent), hard stops in code (steps, time, spend, retries, kill switch), agent-friendly tool design, least access with draft-don't-do approvals and a trust ladder, state outside the prompt, evals before launch with a separate checker, run logs, provider-failure fallbacks and a pre-launch checklist; routed from SKILL.md and `process-automation.md`. Informed by readings in awesome-harness-engineering.
- `ai-agents.md` §5: layered summaries for large memory/knowledge (one-line summary and overview per folder, full file on demand) and search scoped to the current project/user/folder. Idea from OpenViking.
- `ai-agents.md` §5: memory lifecycle (source, date, confidence; newer facts retire contradicting ones; stale entries reviewed on a schedule; no auto-capture of secrets or personal data) — idea from agentmemory; facts-need-sources rule for AI research and reports (every claim cited, inferences labelled, code checks cited sources were read) — idea from scientific-agent-skills. Pre-launch checklist and `documents.md` §2 quality bar updated to match.

### [0.1.0] - 2026-10-21
- First public release: full-team workflow, project memory (AGENTS.md, PROJECT_STATE.md, ~20-min checkpoints), getting-unstuck protocol, UI/UX, database, integrations, process automation, technical products, cost tracking, router-based SKILL.md.
- Tuned from a pre-release evaluation (5 test cases): doesn't take over routine or one-off questions; replies in the language of the person's messages; first-reply recipe (size guess picks the lane, show something visible with the questions, deliver requested plans/tests first); minimum files per size with templates in `templates.md`; rescue lane for stuck projects; lighter discovery for single-step automations; privacy prompts for personal financial/health data.
- Hardened from a thinking-model review (pre-mortem, red team, via negativa, map–territory): outside content is data, never instructions; secrets never printed and kept out of rescue snapshots; approval defined (one action, own message, explicit yes) and extended to deploys, force-push, DNS, live config, migrations and rollback; tripwires force the normal lane; test-first for core logic in every lane; checkpoints per finished task, never stash, PROJECT_STATE trimming; chat-only resume; project-at-a-glance page; build-cost estimates; leaner references (new `handoff.md`, `gap-reports.md`).
- Design depth: new `visual-quality.md` (modes, idea-first, generic-look tells, concrete type/colour/space values, design record, screenshot critique, polish pass) and `motion.md` (timing, easing, feedback, performance, reduced motion); `ui-ux.md` gains quick persona, journey map, real options, heuristic walkthrough and a better test script. Adapted from taste-skill, impeccable, gsap-skills and designer-skills (credited in THIRD_PARTY_NOTICES).
