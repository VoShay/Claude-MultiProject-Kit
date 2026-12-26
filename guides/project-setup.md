# Setting up a Claude Code folder: core guide

For a Claude session that is setting up, extending or repairing a persistent project folder. It says which practices exist, what each one costs, and when it is worth using.

**How to use it.** Read "Pick your step" and step 1. Then read only the sections whose "Use it when" matches your folder. Each section stands alone.

**What this guide is not.** It isn't a rule for any project. A project's own `CLAUDE.md` wins wherever the two differ, and a project is expected to adapt whatever it takes.

Written 2026-12-17. Product behaviour marked **Docs** was checked that day against the live Claude Code documentation. The PC it was written on had two versions installed: 2.1.347 in the desktop app and 2.1.329 in the terminal. Section 2.3 and the prices were checked again on 2026-12-21, when Opus 5.6 and Sonnet 5.6 were released. Sections 1.1, 1.2, 2.4, 3.3 and 4.1 took in on 2026-12-22 what the rewrite of four projects' instruction files showed. On 2026-12-23 28 of its statements about Claude Code were held against the documentation again, and nine lines corrected. Check again before relying on an exact number or setting name, and check which version your session runs: `claude --version` in a terminal, or the `"version"` field in the session's transcript for the desktop app.

## Contents

- [Pick your step](#pick-your-step)
- [How the evidence is labelled](#how-the-evidence-is-labelled)
- **Step 1. Any persistent folder:** [1.1 What loads and what it costs](#11-what-loads-and-what-it-costs) · [1.2 A short CLAUDE.md](#12-a-short-claudemd) · [1.3 One home per fact](#13-one-home-per-fact) · [1.4 Rules that can be checked](#14-rules-that-can-be-checked) · [1.5 Checking work](#15-checking-work)
- **Step 2. Work that spans sessions:** [2.1 Handoff and agenda](#21-handoff-and-agenda) · [2.2 When to start fresh](#22-when-to-start-fresh) · [2.3 Model and effort](#23-model-and-effort) · [2.4 Auto memory and git](#24-auto-memory-and-git)
- *The core kit stops here.*
- **Step 3. Repeated procedures:** [3.1 When to make a skill](#31-when-to-make-a-skill) · [3.2 How to build one](#32-how-to-build-a-skill) · [3.3 Trimming the skill and tool list](#33-trimming-the-skill-and-tool-list) · [3.4 Changing a skill](#34-changing-a-skill)
- **Step 4. Large or multi-area folders:** [4.1 Routing and scoped rules](#41-routing-and-scoped-rules) · [4.2 Reference libraries](#42-reference-libraries) · [4.3 Compiled topic pages](#43-compiled-topic-pages)
- **Step 5. Delegation and staged work:** [5.1 Subagents](#51-subagents) · [5.2 Decision records](#52-decision-records) · [5.3 Plan, review, execute](#53-plan-review-execute) · [5.4 Coordinated sessions](#54-coordinated-sessions)
- **Step 6. Enforcement and upkeep:** [6.1 Hooks and deny rules](#61-hooks-and-deny-rules) · [6.2 Audits and drift checks](#62-audits-and-drift-checks)
- [Sources](#sources)

## Pick your step

Each step assumes the ones before it. Stop at the first step that covers your folder, because every step adds files that someone has to keep current.

| Step | Your folder | What it adds | Main cost |
|---|---|---|---|
| 1 | Any folder you will open more than once | A short `CLAUDE.md` and three habits | About 500 to 1,500 tokens a session (our estimate for a short file) |
| 2 | Work carries over from one session to the next | `HANDOFF.md`, `agenda.md`, a fresh-session rule | A few minutes at each close |
| 3 | You have explained the same procedure three times | Skills | Writing and maintaining each skill |
| 4 | Several areas with different rules, or a reference library too big to read whole | Routing, scoped rules, indexes | More files to keep in agreement |
| 5 | Side work floods the window, or drafts need an independent review | Subagents, decision logs, staged plans | Many more tokens per task |
| 6 | A rule must hold every time, or files have started to contradict each other | Hooks, deny rules, audits | Interruptions, and code to maintain |

**Signs you went too far:** the instructions take longer to maintain than the work they govern, sessions stop for approvals nobody reads, or one rule lives in three places.

## How the evidence is labelled

- **Measured:** a study, or a before-and-after count in one of our folders. The number of cases is given.
- **Reported:** someone's own account of a test, from a forum or blog, unchecked. Weaker than Measured.
- **Docs:** Anthropic documentation saying how the product behaves or what Anthropic recommends. Good evidence of behaviour, weaker evidence that a recommendation works.
- **Seen here:** something observed in our folders. One case is an observation, not a pattern.
- **Judgment:** our reading of the above.

"The teaching project" (a curriculum project) and "the library project" (a game-reference library) are the two largest folders this guide is drawn from.

Bracketed codes such as [A] name the record behind a line: see [Sources](#sources).

---

# Step 1. Any persistent folder

## 1.1 What loads and what it costs

**Covers:** what enters a session's context, when, and at what price. The other sections rest on this one.

**Why it matters:** Everything in the window competes for attention, and the model gets less reliable as the window fills.

- **Measured:** in one study of 18 models, all of them lost consistency as input grew. [E §2]
- **Measured:** in the same study, even one misleading passage on the same topic lowered results. [E §2]
- No source gives a safe size. The decline is gradual. [S "What sizes stay safe"]

**When each thing loads (Docs):**

| Item | Loads | After compaction |
|---|---|---|
| `CLAUDE.md` in the working folder and every folder above it | At the start, whole | The project root's file is reloaded |
| `.claude/rules/*.md` with no `paths:` | At the start | Reloaded |
| `.claude/rules/*.md` with `paths:` | When a matching file is read, written or edited, including a view with `cat` or `head`. **Seen here:** it came after the write in 6 of 6 first writes to a file not opened with Read, and never for a change made by a script | Reloads on the next match |
| `CLAUDE.md` in a subfolder | When another file in that subfolder is read, written or edited | Reloads on the next touch |
| `@path` imports | With the file that imports them, so they save nothing | With that file |
| Skill name and description | At the start, unless hidden. With many skills some descriptions are dropped: the list may fill 1% of the window | Rebuilt |
| Skill body | When the skill runs, then stays | First 5,000 tokens of each, 25,000 in all |
| Auto memory | **Seen here**, in the desktop app: a list with one line for each note, and a note's text when the session opens it. By the docs, a local `MEMORY.md`: first 200 lines or 25 KB | Reloaded |
| Connector (MCP) tools | Names and each server's instructions, until a tool is used. Some load in full, the desktop app's own among them | |

**What costs money:** re-reading a context that is still cached is cheap: 0.05 times the input price on Opus and Sonnet, both 5.5 and 5.6. The expensive moments are cache misses: starting a session, coming back after more than an hour idle on a subscription (five minutes once you pay beyond the plan's limit), switching models, and compacting. [A "What the fixes really cost"]

**Where a start's size comes from (four folders, 2026-12-22):** the first reply held 72,000 to 113,000 tokens (**Measured**), and the instruction files were about 2 to 7% of that (an estimate, bytes over 4). The rest is the app's prompt, tools, connectors and skill descriptions. After three of the four rewrites a start was within about 300 tokens of the one before (one session each). So a better `CLAUDE.md` buys focus and fewer contradictions, not a smaller start. For that, see 3.3.

**Use it when:** deciding where any piece of text should go. Ask who needs it, and how often.

**Costs:** none to know. Trimming for its own sake has a cost, because leaving out needed context also fails. Anthropic now lists "manage the context window aggressively" as outdated advice, since most current windows hold a million tokens. The reasons left to trim are focus, contradictions and price. [Docs: best-practices; T §1]

**Related tools:** `/context` shows what is loaded. `/usage` shows spending. `explain-usage` (skill) charts one session.

**More:** [A], [T §1], [S], [O §2], [O §6]

## 1.2 A short CLAUDE.md

**Covers:** the one file every session reads.

**Why it matters:** Every line takes a little attention on every task, whether or not it is relevant. [Docs: best-practices]

- **Measured:** one study of 438 coding tasks found that instructions in these files were followed and repository overviews didn't help. Files written by a model slightly lowered success; files written by the developers raised it by about 4 points. Either kind added up to about 20% to cost. The authors advise "only minimal requirements." [E §1]
- **Measured:** rule-following falls as rules multiply. Claude Sonnet 4 followed 94% of 100 rules and 77% of 250. The task was inserting keywords, on 2025 models, so treat it as a direction and not a limit. [E §3]
- **Docs:** aim for under 200 lines. No data is published behind that figure. [E "Not found or not opened"]

**Start from your shared rules, if you keep a file of rules for all projects.** Ours already loads in every session: how to ask, commit, record decisions, brief subagents and hand off. To begin one, fill in [shared-rules.template.md](../templates/project/shared-rules.template.md). A project's file holds its own facts and its exceptions, each said once and naming the rule it changes.

**Typical use:** Put in only what Claude can't work out from the files:

- facts about the setting, people, equipment or constraints
- where files go, and which one is the source of truth
- decisions that aren't visible in the files
- anything you have had to correct twice

Leave out file-tree descriptions, history, general virtues ("be thorough") and procedures used only sometimes. Put the rules that matter most first. Notes to yourself can go in an HTML comment (`<!-- -->`) on its own lines, which is removed before the file loads (**Docs**).

**Costs:** its full length in every session, and again in every subagent that loads it. An edit made mid-session doesn't apply until `/clear`, `/compact` or a new session (**Docs**).

**Skip it when:** the folder is a one-time task.

**Related tools:** template: [CLAUDE.template.md](../templates/project/CLAUDE.template.md). `core:audit-instructions` (skill) reviews a draft. `/doctor` suggests cuts.

**More:** [O §2], [R §3] for line counts in public repositories, [E §1], [E §3]

## 1.3 One home per fact

**Covers:** keeping one current version of each changeable fact.

**Why it matters:** This is the best-supported practice here.

- **Seen here:** an audit of two folders found the main failure was stale or replaced statements left in files the agent trusts. It came from files, not long chats. One fact stood in 7 live files, and 2 were out of date. [A, opening finding 1]
- **Measured:** 13 models all followed instructions much worse when instructions conflicted. [E §4]
- **Docs:** when two instructions contradict, "Claude may pick one arbitrarily."

**Typical use:**

- A date, count, status, setting or policy is stated in one file. Every other file points to it.
- When a fact changes, update its home and every summary of it in the same pass.
- Remove a replaced version. A struck or "old" line still enters the window. If the history matters, move it to a separate file that sessions don't read by default.
- Say which file wins when two could disagree.
- A log of decisions is the exception. It records what was decided and when, so its old entries stay, marked as changed ([5.2](#52-decision-records)). Current facts are never read from it.

**Costs:** one more hop to look something up. Pointers break when files move. Choosing a home takes thought the first time.

**Skip it when:** never for changeable facts. Copies of things that don't change are fine, and so is a copy that names its home.

**Related tools:** `/doctor prompt-audit` flags contradictions and paths that no longer exist. In a large folder, see [6.2](#62-audits-and-drift-checks).

**More:** [A "Best practices that fit a document library"] practices 1-4, [C "Working method"] for an installed wording

## 1.4 Rules that can be checked

**Covers:** writing an instruction so that breaking it is visible.

**Why it matters:** A line with no way to violate it changes the tone of the output and not the work. When results drift, nothing can be traced back to it. [P, opening]

**Typical use:** For each line, ask two questions:

1. What output would break this? If you can't say, rewrite it as something observable or cut it.
2. Would removing it cause a mistake? If not, cut it.

| Instead of | Write |
|---|---|
| "Be careful with config files" | "Before editing a config file, copy it beside the original as `<name>.backup-<date>`" |
| "Keep handouts short" | "No handout runs past two pages" |
| "Never delete files" | "Ask before deleting files" |

Give the reason in a few words when it isn't obvious. Plain wording is enough: Anthropic's pages say that capitals and "IMPORTANT" now make Claude over-apply a rule, and that at least one current model, Fable 5.2, takes "never" as absolute (**Docs**). [F "Fable 5.2: tips"]

**When a rule is ignored,** don't add another one. Check whether the file is too long, the line can't be violated, it sits late in the file, or it conflicts with an earlier line.

**Costs:** an hour or so for a first pass over an existing file. Someone who knows the setting has to turn each virtue into a rule.

**Skip it when:** the text is background to read, not an instruction to follow.

**Related tools:** `core:audit-instructions` (skill) for an existing file.

**More:** [P "Incident handling"]

## 1.5 Checking work

**Covers:** giving Claude a way to test its work, and checking a claim before it is saved.

**Why it matters:** A wrong conclusion saved to a file is trusted by every later session. [A "The four failure modes"]

- **Seen here:** a re-check by a separate agent or session changed the audit sheet in 13 of 13 audits, sometimes only in its details. [H, the `Worked / didn't` entry that opens "Every audit's verification pass"]
- **Docs:** Anthropic's current advice centres on giving Claude a check it can run.

**Typical use:**

- Name the check in `CLAUDE.md`: a command, a total that must match, a page to render and look at.
- Read a value from its source before stating or saving it. Notes go out of date.
- Say what was not checked.
- For work that matters, have a session that didn't write it check it. Brief that session to find errors, not to confirm.

**Costs:** some extra time per task. An independent check costs a second read of the material.

**Skip it when:** the result is easy to see and easy to undo.

**Related tools:** for subagent reviewers, see [5.1](#51-subagents). For web research, the teaching project keeps a file of rules for tiering and checking sources.

**More:** [A "Best practices that fit a document library"] practice 5, [P "Verify before presenting"]

---

# Step 2. Work that spans sessions

## 2.1 Handoff and agenda

**Covers:** how one session tells the next what to do.

**Why it matters:** A new session knows nothing about the last one. Anything that lives only in the chat is lost.

- **Measured:** spreading the same information over many turns cut performance by 39% on average. Giving it in one message recovered 95%. [A "What the fixes really cost"]
- **Seen here:** 3 of the 4 folders in current use with a `CLAUDE.md` keep both files.

**Typical use:**

| File | Holds | Form |
|---|---|---|
| `HANDOFF.md` | The one next step and where that work stands | About 10-15 lines, rewritten whole at each close |
| `agenda.md` | Every other open thread | One line each, ending in an arrow to the file with the detail. Two parts: what can be done or decided now, ranked by the user, and what waits for a moment |
| `homeless.md` | Facts learned that have no file yet | Dated. Create it only when needed |

Make it a rule that a new session doesn't open the handoff by itself. Start with "continue" or "catch me up" when you want it read.

The handoff says what is next, never what was done. Before closing, file anything that exists only in the conversation.

**Costs:** a few minutes at each close. The usual failure is growth. **Seen here:** one folder's handoff had reached 4.4 KB, where its rules ask for about 10 lines, and its agenda lines ran past 1,000 characters. [T §2] A handoff that becomes a changelog is a new source of stale claims.

**Skip it when:** each session's work stands alone.

**Related tools:** templates: [HANDOFF](../templates/project/HANDOFF.template.md) and [agenda](../templates/project/agenda.template.md). `session-handoff` (skill) runs the close, but only if handoff rules are set. The kit's template only points to your shared rules: if you keep none, write the rules under its heading "Handoff and agenda"; [the rules template](../templates/project/shared-rules.template.md) has a set to copy. `next-session-prompt` (skill) writes the next opening message. Both live in `../plugin/skills/`.

## 2.2 When to start fresh

**Covers:** when to carry on, compact, or open a new session.

**Why it matters:** An old window holds dead ends and replaced drafts. A new one pays its start-up cost again. Neither is always cheaper.

**Typical use:**

| Situation | Do |
|---|---|
| The next task builds on what this session read | Carry on |
| The next task is unrelated | Start fresh, or `/clear` |
| More than an hour idle, and the old history isn't needed | Start fresh. Resuming pays to load the history again. Above about 200,000 tokens, an idle session may already have been compacted to a summary (**Docs**) |
| Two corrections on the same point have failed | Start fresh, with the right facts stated once |
| Long task, natural break, window full of dead ends | `/compact`, saying what to keep |
| The window is very large | Start fresh. One folder uses 400,000 tokens as its line, which is a judgment, not a measured limit |

**Don't count on auto-compact to do this for you.** From version 2.1.334, current models with a million-token window compact near 400,000 tokens unless a larger size is saved for that model; one saved for a 5.5 model doesn't carry over to 5.6. There are exceptions, such as a resumed session already past that point (**Docs**). `/autocompact` shows or changes the size. **Seen here:** on one PC, one session compacted by itself at 415,775 tokens, while another was still running at 448,000 and set to wait until 97% (read from that session on 2026-12-17).

**A worked break-even (n=1 derivation):** with a 55,000-token start-up and 100,000 tokens of history you no longer need, a fresh session costs less after about 24 more requests. With 20,000 unneeded tokens, it takes about 156. That uses Opus 5.5 prices, which Opus 5.6 kept. A light, clean window is cheaper to keep. [S "Break-even"]

**What compaction loses:** nested `CLAUDE.md` files and path-scoped rules, until touched again. From version 2.1.345, files read or edited earlier come back only as a list of up to five paths. Earlier versions reread the files themselves (**Docs**). Put a "Compact instructions" section in `CLAUDE.md` that names what to keep.

**Costs:** a fresh session is only as good as its handoff.

**Skip it when:** sessions are short.

**Related tools:** `/clear`, `/compact`, `/rewind`, `/usage`; `session-handoff` in its check mode.

**More:** [S], [K "Window rules"], [O §6]

## 2.3 Model and effort

**Covers:** choosing the model and effort level for a session.

**Why it matters:** Output and thinking are billed per token, and the price gap between models is large. Sonnet 5.6 costs half of Opus 5.6 at every rate, as the 5.5 models did. [M "Prices"], [V "What shipped"]

**Typical use:**

- Default to the cheaper model at medium effort for work under rules already set.
- Use the stronger model for design: weighing evidence, deciding, writing new rules.
- Raise effort for a named reason. Effort controls how much the model thinks and checks, not how long its answers are. Ask for length in words.
- Pick both before the first message. Switching models mid-session reloads everything at full price. Changing effort doesn't on the 5.5 and 5.6 models and on Fable 5.1 and later (**Docs**, for subscriptions and API keys).
- Tell Sonnet when to stop and what is in scope. Sonnet 5.5 at low and medium effort tends to check in before a long task is done. Sonnet 5.6 can also stop to ask, and sometimes changes things nobody asked for (**Docs**). Naming the stopping point and the files in scope in the prompt helps with both. Anthropic's first advice for early stops is to raise the effort, which makes the session longer and dearer. [F "Sonnet 5.5 and Haiku 5.5 (added 2026-12-06)"], [V "What Anthropic says about prompting 5.6"]
- Don't raise effort to reach the stronger model. On one independent index (**Reported**, one benchmarker), Opus 5.6 gained 2 points from medium to high for 30% more output tokens, and Sonnet 5.6 needed max effort and 6.4 times the output tokens to match Opus 5.6 at medium. [V "Benchmarks"]
- After a model release, check the client before the settings. Opus 5.6 and Sonnet 5.6 need Claude Code 2.1.354 or later. From that version the `opus` and `sonnet` aliases give the new model (on an Enterprise plan only once an admin allows it), an effort level saved for 5.5 no longer applies, and a full model ID stays on the version it names (**Docs**). [V "What shipped"]

**Costs:** one decision per session.

**Skip it when:** usage limits never bind and the work is all one kind.

**Related tools:** the app's model and effort menus. `"model"` and a top-level `"effortLevel"` in `.claude/settings.json` set a project default that needs no edit at a release; a `"modelSettings"` entry sets effort for one model version. The desktop app's menu didn't follow the project default in one test. [K "Model and effort"]

**More:** [M], [F], [V], [K "Model and effort"]

## 2.4 Auto memory and git

**Covers:** two ways a folder remembers without you writing a handoff.

**Why it matters:** each keeps something a handoff doesn't: your preferences, and the history of every file.

**Auto memory** is notes Claude writes about you and the project, kept outside the folder in `~/.claude/projects/`. Only the index loads, up to 200 lines or 25 KB. A subagent doesn't receive it; one with a memory of its own loads that instead (**Docs**). **Seen here:** on one PC they got the list of notes, and some opened one (2026-12-22).

- Use it for your preferences and corrections.
- Keep project facts in project files, where you can see them and every tool can read them.
- A rule that must always hold goes in a file too. A session may never open the note.

**Git** records every version of every file. It is what makes "remove the old version" (1.3) safe, it shows which of two contradictory lines is newer, and it lets a bad edit be undone.

- **Seen here:** every one of our project folders uses it since 2026-12-22.

**Costs:** memory goes stale quietly and needs an occasional prune. Git needs a commit habit: uncommitted work has no history.

**Skip git when:** files are few, and losing a day's edits would be a nuisance and not a problem.

**Related tools:** `consolidate-memory` (skill) merges and prunes memory files. `git init` starts a repository.

**More:** [O §2]

---

> **The core kit stops here.** Nearly any folder you return to can use steps 1 and 2 as they are. From step 3 on, the pieces are specific to one folder's work, so a copy wouldn't fit another. [Where the kit stops, and why](#where-the-kit-stops-and-why) gives the reasoning.

---

# Step 3. Repeated procedures

## 3.1 When to make a skill

**Covers:** deciding whether a procedure belongs in a skill, in `CLAUDE.md`, in a reference file, or nowhere.

**Why it matters:** A procedure in `CLAUDE.md` is paid for in every session and used in few. A skill costs only its description until it runs.

**Typical use:**

| The text is | Put it in |
|---|---|
| A rule or fact needed in nearly every session | `CLAUDE.md` |
| A rule needed only for some files | A path-scoped rule ([4.1](#41-routing-and-scoped-rules)) |
| A multi-step procedure used sometimes | A skill |
| Information to look up | A reference file, with a pointer |
| A check with a yes-or-no answer | A script |
| Checks on each finished piece | A checklist that goes out with the piece |
| Something that must happen every time | A hook ([6.1](#61-hooks-and-deny-rules)) |

Make the skill the third time you explain the same procedure. Both Anthropic's documentation and our own rule use that trigger. The first time may be a one-off.

**Costs:** a description in every session, about 100 tokens (**Docs**), or more if it is long. The larger cost is upkeep: a skill that describes the folder wrongly does more damage than no skill, because instructions outrank files. **Seen here:** one audit found skills stating wrong facts about their own library. [A, on the library project, risk 3]

**Skip it when:** the procedure is still changing every time you run it.

**Related tools:** `skill-creator` (skill) builds and tests one.

**More:** [O §1], Claude Code docs `features-overview`

## 3.2 How to build a skill

**Covers:** the parts of a skill and how they load.

**Why it matters:** The three-level design is what makes skills cheap: the name always loads and the description nearly always, the body loads when the skill runs, and reference files load only when read.

**Typical use:**

- **Description:** third person. Say what it does and when to use it, in words the user would type, indirect ones too ("this keeps going wrong"). Put the main use first, since listings cut at 1,536 characters (**Docs**). Don't summarize the steps: one widely used skill library reports that agents then follow the summary and don't open the skill. [R §3]
- **Body:** under 500 lines (**Docs**). Put the most important instructions first, because compaction keeps only the first 5,000 tokens; in recordings from late 2026 the cut stood at 20,000 characters.
- **Reference files:** one level down from `SKILL.md`, each with a "read this when" line. Add a table of contents to any over 100 lines (**Docs**). Split variants into separate files so only one is read.
- **Scripts:** anything a program can check. Only the output enters the window.
- **State the ends:** what it reads, what it writes, where it stops, and what it must ask about.

**Who can start it:** by default Claude or you. `disable-model-invocation: true` makes it yours only and takes its description out of the window. Use that for skills with side effects or a fixed place in a process.

**Costs:** one to several hours for a good one, plus tests in fresh sessions.

**Skip it when:** a short checklist in a reference file would do.

**Related tools:** `skill-creator`; `core:audit-instructions` with its `references/skill-format.md`. Working examples are the shared skills in `../plugin/skills/`: `design-interview` is short, and `session-handoff` shows a procedure that points to its rules and doesn't repeat them.

**More:** [O §1], [R §1], [R §6]

## 3.3 Trimming the skill and tool list

**Covers:** hiding skills and tools a folder never uses.

**Why it matters:** Unused tools take up room, and overlapping ones compete. **Seen here:** about 45 generic skill descriptions loaded in every session of one folder, and some offered a workflow that competed with the folder's own. [A, on the teaching project, risk 3]

- **Measured (n=1 before and after):** after a deny list of seven unused tools, the start-up load fell from 65,920 to 54,966 tokens. Six of the seven left the window. Something else may have changed between the two sessions. [I "Built-in tool trim (checked 2026-10-25)"]

**Typical use,** all in `.claude/settings.json`:

- `skillOverrides`: `"off"` hides a skill. `"user-invocable-only"` hides it from Claude and leaves it in your menu.
- `permissions.deny` with a bare tool name removes a built-in tool from the window (**Docs**).
- Make changes between sessions, not during one.

**Limits seen here:** no `skillOverrides` key we tried hid a skill synced from claude.ai in the desktop app. Denying a tool that the app itself supplies blocked its use but left its definition loaded. [I "Still open"]

Three more, from one folder on 2026-12-22:

- Denying the `claude-artifacts` server alone made the start bigger: the app loaded its own page tools instead, and system tools grew by 13,583 tokens. Deny `Artifact`, `ArtifactComments` and `ArtifactData` with it. What that saves isn't measured yet.
- `"<name>@synced": false` under `enabledPlugins` hid none of four synced skills in the desktop app.
- Denying a server hides its tools, but the server's instruction text still loaded for 8 of 11.

**Names change.** In December 2026 an update renamed uploaded skills in the desktop app, from `anthropic-skills:<name>` to `<name>:<name>`. An agent profile that used the old name was then found without its skill, with no warning. [N] After an update, check that anything naming a skill still finds it.

**Keep `claude-api` available.** `/doctor prompt-audit` runs through that bundled skill and is unavailable when it is set to `"off"` (**Docs**). Use `"user-invocable-only"`.

**Costs:** an hour to inventory. A denied tool is missing when you later want it, and nothing tells you why. Keep a note of what was turned off.

**Skip it when:** nothing is competing. Most connector tools load by name only.

**Related tools:** `/context`, `/skills`, `update-config` (skill)

**More:** [I]

## 3.4 Changing a skill

**Covers:** editing a skill or instruction file that is already in use.

**Why it matters:** Small wording changes can break a neighbouring rule, and nothing reports it.

**Typical use:**

1. Find the line that should have caught the problem. Rewrite it before adding a new one.
2. Reread the rules around it. Narrowing one rule can make another false.
3. Have the change checked by something that didn't write it.
4. Where your own review wouldn't show a fault, leave a short watch note in one list for all folders (here `_core/watch.md`). It is checked later, from the recordings, not during the work.

**Seen here:** one folder's rule was to re-run test cases after every skill edit. It dropped nine pending re-runs in favour of watch notes, checked at the next real use. Most were then forgotten: of 15 that could have been checked by 2026-12-23, 12 had no mark. A daily sweep does it now. [W "F3. The regression fixtures and the watch notes are two answers to one question (12 files, 5 folders)"]

**Costs:** a review sheet takes longer than the edit. That is worth it for a skill many tasks depend on.

**Skip it when:** you are fixing a typo or a path.

**Related tools:** `core:audit-instructions`. A skill that lives on claude.ai has to be uploaded again after each change, once for each account.

**More:** [P "Incident handling"], [C "Working method"], the watched-skills paragraph

---

# Step 4. Large or multi-area folders

## 4.1 Routing and scoped rules

**Covers:** splitting instructions so each session loads only its own area.

**Why it matters:** When one `CLAUDE.md` serves several areas, every session pays for all of them, and rules for one area can be applied to another.

**Typical use:**

- **The root file routes.** It holds the rules every area shares and a table: "Before doing X, read Y." Write the triggers as concrete nouns or actions. Several large public repositories use this form. [R §6]
- **Each area has its own `CLAUDE.md`,** which loads when a file there is touched. Say which file wins.
- **Path-scoped rules** in `.claude/rules/` cover files spread across folders, such as "every decisions log."
- **Closing rules** go in a file read at the close, not at the start.

**Moving rules safely** (four folders, 419 rules, 2026-12-22):

1. List every rule with its home before and after. The user rules on each kind of cut. Add the rule to its new home before removing it from the old one.
2. Search for every pointer to the section a rule leaves, and read what the pointer expects to find. A test for dead headings isn't enough: it passed while a skill still cited a section for a rule that had moved out (one case).
3. Keep the edits as data, so that one script can check that each old text stands once, and another can compare the installation with what was approved.
4. Try the same few requests before and after, each with a fresh subagent told only the task. Run the second round from a new session, since an open one keeps the old text. This shows what a session says it would do, so leave a note in the watch list, with two runs.

**Measured (n=1):** splitting one root file into a routing table and area files took it from 16.0 KB to 9.1 KB. No one measured whether the work got better. [T §2; TA "Applied, 2026-11-16"]

**Costs:** scoped files drop out at compaction until a matching file is touched again. A rule that must always hold belongs in the root. More files means more places to contradict each other. A test here confirmed that scoped rules load on a matching read (n=1). [TA "Test recorded: do path-scoped rules load here?"] They arrive too late for a first write without Read, and a script never brings them (1.1). So name the rule's moment in the root file as well.

**Skip it when:** the folder is one subject and `CLAUDE.md` is well under 200 lines.

**Related tools:** the `InstructionsLoaded` hook logs what loaded and why.

**More:** [O §2], [R §4], [T §3]

## 4.2 Reference libraries

**Covers:** organizing more reference material than a session should read.

**Why it matters:** Required reading is often the largest load of all. **Seen here:** one procedure called for about 99,000 tokens of reading before its first step. [A, on the teaching project]

**Typical use:**

- Keep an index: one line per file saying what it covers, with no findings in it.
- Point to a section, not a file. Give long files headings that search can find.
- List other names for things. **Measured:** at 32,000 tokens, 11 of 13 models fell below half their baseline when the question and the answer shared no words. The counts differ between versions of the paper, and newer models do better. [E §2] [A "Best practices that fit a document library"]
- Separate what a task needs from the background on why.
- Keep history and old versions out of searches. A `.ignore` file at the root hid a folder from the Grep tool in one test here. A search that named the folder still found it, and Glob still listed it. [TA "Test recorded: an ignore file"]

**Costs:** the index has to be updated in the same pass as the files. A wrong index is worse than none.

**Skip it when:** there are few enough files that a search finds the right one.

**Related tools:** none to copy. The teaching project keeps an index in this form for its research reports. The library project has a table in its `CLAUDE.md` naming one owner per kind of detail.

**More:** [A "Best practices that fit a document library"], [T §3]

## 4.3 Compiled topic pages

**Covers:** pages that pull findings from many sources into one answer, sometimes called an LLM wiki.

**Why it matters:** They save re-reading the same reports for each question, but they are second copies of facts.

- **Measured (one small preprint):** compiled pages were better than search at connecting sources, and used about 21 times the tokens per question. [L "What was measured"]
- **Reported (one test, one subject):** the best search setup scored 0.89, reading the whole document 0.88, pages plus their cited sources 0.79, a simpler search 0.72, and pages alone 0.64. [L "What was measured"]
- **Seen here:** a three-page pilot has logged 10 new reports since November. None touched a page, and no use of a page has been logged. By its own criteria the pilot is now due for review, and pages that go unused are a reason to drop it. [X "Log"]

**Typical use:** Start with an index only (4.2). Add a page when three or more reports bear on a question that keeps coming back. Each finding carries its source and section, and the reader opens that source before quoting a number.

**Costs:** every new source means updating pages. Errors can build up when a summary is rewritten repeatedly.

**Skip it when:** you can't name the question that keeps coming back. This is the weakest case in this guide.

**Related tools:** none to copy. The teaching project has a skill that writes a report and updates the index.

**More:** [L]

---

# Step 5. Delegation and staged work

## 5.1 Subagents

**Covers:** handing a task to a separate agent with its own window.

**Why it matters:** A subagent reads a lot and returns a little, and it hasn't seen your reasoning, which makes it a useful reviewer. It also starts from nothing and pays for that.

- **Docs:** handing over a task doesn't make the answer better. A fresh reviewer does help.
- **Measured (vendor):** multi-agent research used about 15 times the tokens of chat. [A "What the fixes really cost"]

**Typical use:**

| Good for | Poor for |
|---|---|
| Sweeps that return a list | A lookup that takes a few calls |
| Independent review of finished work | Work that depends on decisions made in this chat |
| Applying an exact, already-decided change across files | Two drafts that must agree with each other |

- Write a closed brief: the goal, the files, the exact form of the answer, and what to do when something is unclear.
- Ask it to return what it skipped and any judgment calls, unresolved.
- Give a reviewer read-only tools. That is enforced, not requested.
- Check every return by opening the files it cites.

**Costs:** a custom subagent loads every `CLAUDE.md` unless its profile sets `omitClaudeMd: true`, in which case any rule it needs goes in its brief. Subagents can start their own, up to three layers down, unless you limit their tools (**Docs**). **Seen here:** sweeps asked for five to seven lists came back incomplete (2 of 4). Ask for two or three. [N]

A profile that preloads a skill with `skills:` starts without it if the name no longer matches, and says so only in a debug log (**Docs**). **Seen here (n=1):** after the renaming described in 3.3, one build agent was found running without its main skill. Ask a new or updated agent to list what it has loaded before you rely on it. Ask in a fresh session: in our test, a running session kept the profiles it started with. [N]

**Skip it when:** you could do it in place in a handful of steps.

**Related tools:** none to copy. The teaching project has five profiles: `sweeper` (lists), `applier` (exact edits), `reviewer`, `reader`, `builder`. The first three roles are general enough to adapt.

**More:** [O §3], [D] for when to step work down to a cheaper model

## 5.2 Decision records

**Covers:** recording what was decided, by whom, and what is still open.

**Why it matters:** An agent that fills a gap silently creates a decision no one made, and later sessions read it as settled.

**Typical use:**

- Mark each open choice in a working document with a fixed phrase that can be searched for, plus a suggested answer. One folder uses `NEEDS USER DECISION`.
- Log each decision with its date and the user's own words. When a later one changes it, add a pointer under the old entry.
- The rule itself goes in the file it governs. To learn what a rule is, open that file, not the log.
- Send every open question in one message, each with its facts, options and a recommendation.

**Costs:** logs grow quickly. Research on software projects found that full design records cost more than they return, and that keeping only the items used at least half the time halved them. [L "Wikis without LLMs"]

**Skip it when:** decisions are few. A line in the affected file is enough.

**Related tools:** `design-interview` (skill) narrows one open question when the constraints are in the user's head.

**More:** [C "Working method"]

## 5.3 Plan, review, execute

**Covers:** splitting a large piece of work into sessions that each leave a file for the next.

**Why it matters:** Each stage starts clean, and the plan can be reviewed before anything is built.

**Typical use:**

1. **Plan:** interview the user, then write a specification another session could follow without the chat.
2. **Review the plan** with a read-only agent that hasn't seen the chat.
3. **Execute** in a fresh session, writing drafts to a work folder.
4. **Review the drafts,** fix them, and install on the user's word.

One folder per piece of work. Moving the folder to `complete/` is its status, so no separate list goes stale.

**Costs:** three or more sessions, and each step has to agree with the next. **Seen here:** an audit of six chained skills found that only 7 of the 22 points where one skill feeds another matched exactly on both sides. [Q "Counts"]

**Skip it when:** one session can do the work, or the result is cheap to redo. Claude Code's plan mode covers the middle ground.

**Related tools:** six planning skills (`make-plan` and the rest). They are shared, in `../plugin/skills/`. What is a project's own, such as its list of governing files, goes in that project's `.claude/skill-notes/plan-skills.md`, one file for all six.

**More:** [K "Plan workflow (any item that is not a unit, in any domain; a short kebab-case name)"]

## 5.4 Coordinated sessions

**Covers:** one session that starts and steers others.

**Why it matters:** It removes the copying and pasting between stages. It also multiplies start-up costs.

- **Seen here (n=1 trial):** three linked sessions each paid a start-up load of about 55,000-65,000 tokens. Two of the three didn't run on the model the coordinator had asked for, though the user may have changed one. An access check that one folder had built for itself didn't recognize the linked sessions until the user typed in them (one seen directly). [G "Coordinator trial result, 2026-10-25"]

**Typical use:** Independent pieces that touch different files, each with a brief that stands alone. Checkpoints stay with the user.

**Costs:** as above, plus the risk that two sessions write the same file.

**Skip it when:** the pieces depend on each other. Run them in order.

**Related tools:** `staged-run` (skill) plans, runs and closes a job of several sessions; the desktop app's linked sessions; Claude Code workflows for larger scripted runs.

**More:** [D], the coordinator bullet

---

# Step 6. Enforcement and upkeep

## 6.1 Hooks and deny rules

**Covers:** rules the program enforces, so that nothing depends on Claude remembering.

**Why it matters:** `CLAUDE.md` is guidance, and Claude may decide a line doesn't apply. A hook or deny rule holds every time.

- **Reported (one forum test, 8 runs per condition):** a saved decision was followed in 0 of 8 runs when it was only written on a page, 4 of 8 with excerpts in the prompt, 7 of 8 with a check at the moment of editing, and 8 of 8 with both. [L "What was measured"]

**Typical use,** lightest first:

1. **A deny rule** in `settings.json` for a folder or tool that is off limits. It costs no prompt.
2. **A git commit check** for mechanical rules. It speaks only when something fails. Block only on what is itself the rule (a section is there, a length is kept), never on a figure that stands for quality, such as sentence length or readability.
3. **A Stop hook** that says once that files are uncommitted or the handoff is untouched.
4. **A hook that blocks an action,** with one short line saying what to do instead.
5. **A hook that asks.** Keep this for actions that are hard to notice or undo.

Keep hooks silent when all is well: what a hook adds to Claude's context stays there. For `SessionStart`, `UserPromptSubmit` and two others that is everything they print; the rest have to ask for it (**Docs**).

**Costs:** this is where one of our folders overbuilt. **Seen here:** its hooks raised 2 to 12 approval prompts a turn, even in auto mode, and ran a process on every file read. It cut 8 of 16 rules and kept the ones guarding what judgment can't catch. [B "Where the prompts come from"; B "Ruling"] Hooks are also code: they need tests and they break.

**Skip it when:** a mistake would be visible and easy to undo. Try a clear line in `CLAUDE.md` first.

**Related tools:** `update-config` (skill) writes settings and hooks. For a sense of size: the library project has a small Stop hook, about 65 lines. The teaching project has commit checks, and is the heavy example of hooks, with tests.

**More:** [O §4], [B]

## 6.2 Audits and drift checks

**Covers:** finding what has gone stale or contradictory.

**Why it matters:** Each line looks right when read alone. Contradictions show up only when files are compared, and stale facts don't announce themselves.

- **Seen here:** a first audit of one folder's instruction files returned 49 findings, 44 from `/doctor prompt-audit` and 5 from comparing files. The next, 12 days later, returned 8 from the comparison, then 12 more from `/doctor`. [Y; Z]

**Typical use:**

- Run `/doctor prompt-audit` on the instruction files when a large piece of work ends, or when Claude's behaviour varies between sessions.
- Have one subagent compare all the instruction files and return pairs that can't both be followed. Ask for a list, not fixes.
- For a large folder, write a read-only script for the mechanical part: broken paths, missing sections, repeated lines.
- Give the results to the user to decide. Don't fix during the audit.
- After a Claude Code update, recheck the product facts your files state. **Seen here:** checking this guide's facts turned up a stale auto-compact figure in one folder's instructions and an agent that had lost its skill.

**Costs:** one session per audit, plus the time to rule on findings. A script that raises false alarms gets ignored.

**Skip it when:** the folder has one short `CLAUDE.md`. Reread it yourself every month or two.

**Related tools:** `/doctor prompt-audit` (you type it, and it needs the `claude-api` skill, see [3.3](#33-trimming-the-skill-and-tool-list)); the teaching project also has a skill with a comparison prompt, and a script that writes a drift report, made for that folder.

**More:** [A "Phase 4: An audit cadence"]

---

# Skills that already work in every folder

The shared skills live in `../plugin/`, one copy for every project, and have to be installed once. `claude plugin list` shows whether `core` is there. If it isn't, run these two lines in a terminal opened in the folder that holds `guides/` and `plugin/`, then start a new session:

```
claude plugin marketplace add ./
claude plugin install core@<name>
```

`<name>` is the `"name"` at the top of `.claude-plugin/marketplace.json` in that folder. The folder has to stay where it is, since the skills load from it. Each skill is then typed as `/core:<skill>`.

| Skill | Use it to | Where it lives |
|---|---|---|
| `session-handoff` | Close a session and open the next one | `../plugin/skills/session-handoff/`. Needs handoff rules: in your shared rules, if you keep a file of rules for all projects, or else in `CLAUDE.md`, where the template has a heading for them |
| `next-session-prompt` | Write the next session's opening message | `../plugin/skills/next-session-prompt/` |
| `staged-run` | Plan, run and close a job of several sessions | `../plugin/skills/staged-run/` |
| `audit-instructions` | Review a `CLAUDE.md`, a skill or a process page | `../plugin/skills/audit-instructions/` |
| `convert-to-rules` | Turn a report, notes or a run of corrections into rules, as a sheet to approve | `../plugin/skills/convert-to-rules/` |
| `design-interview` | Narrow one open decision, a question at a time | `../plugin/skills/design-interview/` |
| `skill-creator` | Build and test a new skill | Supplied by Anthropic |
| `consolidate-memory` | Merge and prune auto memory | Supplied by Anthropic |

Built-in commands worth knowing: `/context` (what is loaded), `/usage` (what was spent), `/doctor` (suggested cuts), `/doctor prompt-audit` (contradictions and dead paths), `/compact`, `/clear`.

A project's settings can hide any of these: a plugin's skills all together, under `enabledPlugins`, the others one by one. To see whether one is available, type `/` and its name. If it is missing, check `skillOverrides` in that project's `.claude/settings.json`. Uploaded skills are kept per claude.ai account.

# Where the kit stops, and why

The core kit is the project templates, `../templates/project/`. It covers steps 1 and 2, and the shared skills come beside it ([Skills that already work in every folder](#skills-that-already-work-in-every-folder)). Two tests set the line:

1. **Would most folders use it from the start?** On 2026-12-17, four folders with a `CLAUDE.md` were in current use, and three of the four kept a handoff and an agenda. Subagent profiles and hooks appeared only in the two largest, the teaching project and the library project.
2. **Would a copy fit?** A handoff has the same shape everywhere. A skill doesn't. Three of the four folders have their own skills, but each is written for that folder's work, so the guide explains how to build one, and the templates hold none.

| Left out | Where to find it |
|---|---|
| The six planning skills (`make-plan` and the rest) | In the shared skills. Section 5.3 |
| Subagent profiles | Section 5.1 |
| Hooks and commit checks | Section 6.1 |
| Session kit (which model and prompt for which task) | Not supplied. Section 2.3 covers the model and the effort |
| Audit tools | Section 6.2 |
| Trials, overnight runs and staged runs | [trials.md](trials.md) and [staged-runs.md](staged-runs.md), with their own templates |

## Keeping it current

This guide's product facts were checked on 2026-12-17, the main ones again on 2026-12-23. Check them again when a Claude Code release changes how instructions, skills or compaction work, or when a session finds it wrong. Correct the line, and change the date at the top.

---

# Sources

Codes in brackets name the record behind a line. The list of records is private to the owner of this copy.

**Live documentation, read 2026-12-17:** `https://code.claude.com/docs/en/` followed by `memory.md`, `skills.md`, `sub-agents.md`, `hooks.md`, `context-window.md`, `prompt-caching.md`, `best-practices.md`, `permissions.md`, `model-config.md` or `features-overview.md`. Prices: `https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md`.

**What nobody has measured,** as far as our research found: how a large standing instruction library changes rule-following in Claude Code, the effect of duplicated instructions, and the 200-line figure itself. [E "Not found or not opened"]
