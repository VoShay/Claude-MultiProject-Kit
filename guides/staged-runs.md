# Staged runs: one staging session, several sub sessions, and their subagents

For a job made of several separate parts, each too big or too different to share one session. One session plans, paces and checks. Each part gets a session of its own, and those sessions hand the bulk work to subagents. The user rules on what comes out.

It is drawn from four runs in three projects, and a marker says which project:

- **(Library)**, the library project: a game-reference library, which is a set of reference notes and the skills that maintain them. Its trials of 2026-12-21 and 22 gave most of this page, and "seen here" means them unless a line says otherwise. They tested documents, instructions and a review process, not code. It also ran a queue of seven jobs on 2026-12-22.
- **(Teaching)**, the teaching project: a curriculum project. It ran a two-job trial on 2026-12-21.
- **(Tools)**, the tools project: a set of analysis tools. It ran a night of code trials, 2026-12-21 to 22: one staging session and three sub sessions, with nothing typed for seven and a half hours.

Use this beside [trials.md](trials.md): that file says how to run one trial fairly, and this one says how to run many at once.

**What this is not.** It isn't a rule for any project. A project's own `CLAUDE.md` wins wherever the two differ.

Written 2026-12-22, while the last parts of the library project's run were still going. Labels such as **Measured**, **Seen here** and **Judgment** mean what they do in [the guide](trials.md#how-the-evidence-is-labelled). **Advice without a label is judgment.** The two tables under [The record](#the-record) are what happened.

## Contents

- [The shape](#the-shape) · [When it is worth it](#when-it-is-worth-it) · [A queue of ruled jobs](#a-queue-of-ruled-jobs) · [What you need](#what-you-need) · [Set one up](#set-one-up)
- Before the start: [S1 Rule first, then run](#s1-rule-first-then-run) · [S2 Start every session in the first turn](#s2-start-every-session-in-the-first-turn) · [S3 One brief file](#s3-one-brief-file) · [S4 Who may write where](#s4-who-may-write-where)
- While it runs: [S5 Pace](#s5-pace) · [S6 Fewer wakes](#s6-fewer-wakes) · [S7 Keep the test clean](#s7-keep-the-test-clean) · [S8 A report is not proof](#s8-a-report-is-not-proof) · [S9 Bringing rulings to the user](#s9-bringing-rulings-to-the-user)
- Getting more from it: [S10 Models and effort](#s10-models-and-effort) · [S11 Let one part feed the next](#s11-let-one-part-feed-the-next) · [S12 Stopping, resuming and closing](#s12-stopping-resuming-and-closing)
- The record: [What the run gave](#what-the-run-gave) · [What went wrong](#what-went-wrong) · [Still unproven](#still-unproven) · [Sources](#sources)

## The shape

| Layer | Does | Never does |
|---|---|---|
| **The user** | Rules on the plan before it starts, and on results as they come | Has to carry messages between sessions |
| **Staging session**, one | Holds the plan, the log and the page the user reads. Starts the others, sets the pace, has each result checked, brings rulings to the user and passes them on | Runs a part's tests, unless the part is very small, or approves anything in the user's place |
| **Sub session**, one for each part | Designs its part's test, briefs its subagents, judges what they return, writes up the result | Writes outside its own folder |
| **Subagent**, many | One closed job: a read, a draft, an answer, a check | Decides what a result means |

The point of the middle layer is judgment. If a part needs no judgment between its runs, it doesn't need a session: give it to subagents.

## When it is worth it

**Take it when** all of these hold:

- there are several parts, and each asks a question of its own
- most of them can run without waiting for another
- together they would overfill one session's window, or take hours
- the user wants something to rule on, and not a finished change
- each part is worth a session. **Measured (Teaching):** a session spends 55,000 to 80,000 tokens before any work, so put small parts together. The tools project's stood at 76,000 at their first reply and at roughly 180,000 to 230,000 two minutes later, once they had read their orders (**Measured**), so keep each part's reading list short

**Use something smaller when:**

| You have | Use |
|---|---|
| One question, however many runs it takes | One session and subagents: guide [A14](trials.md#a14-subagents-as-testers) |
| Many ideas about one thing, tried one after another | The cycle: guide [A4](trials.md#a4-one-idea-one-entry-one-verdict) |
| Jobs already ruled on, to be done one after another | [A queue of ruled jobs](#a-queue-of-ruled-jobs) |
| Several drafts of one thing to choose from | One session and subagents, with a blind pick ([S7](#s7-keep-the-test-clean)) |

**Smallest useful version (Judgment):** a one-page plan with the user's rulings, two or three sub sessions, one log, and the rule that the staging session opens the evidence before it reports anything.

## A queue of ruled jobs

The same three layers can work through a list of jobs the user has already approved, while they are away. This is the teaching project's version. What differs:

| | Several questions at once | A queue of ruled jobs |
|---|---|---|
| What the user approves | The plan and its decisions | One card for each job, in order |
| Working at once | Two sub sessions | One, so that a fault is easy to trace |
| The project's files | Read-only until the run ends | Changed by each job, within its card's list of files |
| Checking a finished part | In full, always ([S8](#s8-a-report-is-not-proof)) | Three quick checks for every job: the commit exists, it holds only the card's files, the log entry is closed. In full when the user will rule on the result or a later job rests on it |
| A part fails its check, or waits for a ruling | It goes on the user's page, and what rests on it waits | It is marked so in the log, and the staging session doesn't repair it. Nothing that rests on it starts; the next job that doesn't rest on it does |
| A job that needs a ruling | Goes on the page, and the part may wait | Goes on the page and is left, and the next one that doesn't rest on it starts |
| What tested subagents may see ([S7](#s7-keep-the-test-clean)) | Matters throughout | Matters only for a job that is itself a test |

**Seen here (Teaching):** two jobs ran in about ten minutes with nothing typed after the opening message. The staging session grew by about 9,000 and 13,000 tokens. The second job needed little from the first, so handing work across is barely tested.

**Seen here (Library, 2026-12-22), one run:** seven jobs, one at a time, in about 50 minutes, and then three small follow-ups after the user's rulings in about ten. Several jobs changed files that an earlier one had changed. The five-hour bar went from 60% to 77%, with other projects' work in it. Three things to take from it:

- **Small ruled jobs go fast when the wording is settled first.** Most of the wording was written and ruled beforehand, with a script that placed it and a rehearsal on a copy. No job had to stop.
- **Have the staging session write its own check for each job that others rest on.** It rebuilt the changed files from the approved wording and compared them with what was committed, and planted faults to prove the check. It found no fault in the jobs. Three of its own scripts had a fault at first, so prove each one before believing it.
- **Send a small follow-up back to the session that did the job.** It knows its files. Three follow-ups each took one message and a few minutes.

## What you need

The run used the Claude desktop app's Code tab, with these tools. The names were right in December 2026. If one is missing, look for its replacement before planning around it.

| To | Tool | Notes |
|---|---|---|
| Start a sub session | `start_session` | `initiation` "user_asked", `context` "fresh", `use_worktree` false to share the folder, `wake_when_done` true so that the staging session hears when it stops, and the `effort` |
| Read a session's model, effort and permission mode, or its own id ("self") | `get_session` | |
| Stop the notes from a sub session | `detach_session` | can't be undone; its messages still arrive |
| Message a session | `SendMessage` | to its `local_` id, never its display name |
| Read the usage bars | `get_usage` | |
| Wait | a shell command such as `sleep`, run in the background | its end opens a new turn |
| Run a heavy job on the PC | a shared queue for heavy jobs, started in the background. You need one of your own | one line for every session, one heavy job at a time. Each job is given its expected minutes and memory. Its end wakes the session |
| Read the usage bar from a script or a subagent | a small script of your own | the one used here gives an estimate from the session logs. Exit code 0 under 60%, 1 to 80%, 2 above, 3 no reading. A session first stores a true reading, with the time of the reset |
| Read what a subagent did | its transcript, under the user's `.claude/projects/<project>/<session>/subagents/` | each reply records its model and effort |

**Two rules of the app to plan around (Seen here, in planning).** A session can start another only at or below its own effort. And with Remote Control on (the user steering from a phone or browser), it may refuse a start on any turn the user didn't type. One start was accepted on the turn that a sub session's end had opened **(Teaching,** once**)**, so the rule isn't absolute. Don't plan on it.

Without `start_session`, the user can open the sub sessions by hand from the same briefs.

## Set one up

The `staged-run` skill holds the steps and the templates. Give it the run you have in mind: `/staged-run plan <run>`. The templates are in [its templates file](../plugin/skills/staged-run/templates.md). This page keeps the reasons, the evidence and the costs.

---

# Before the start

## S1 Rule first, then run

**Covers:** what the user settles before anything starts.

**Why it matters:** A run that stops to ask is a run that waits. Settled early, a question costs a minute. Met halfway, it holds up everything behind it.

**Typical use:**

- List every decision the run rests on. For each, give the facts, the real options with what each costs, the recommended one first, and why.
- For each part, write its question, its bar (guide [A2](trials.md#a2-two-bars-for-keeping-a-change)), its rough number of runs, what it waits for, and what it leaves behind.
- Settle the shared matters too: pace, models, what is read-only, and what happens to a result nobody expected.
- Say what the user will have to do during the run, and about when.

**Seen here:** the plan had eight decisions, reviewed twice by a fresh reviewer. The user ruled on all of them before the run opened ("Candidates all stand"), and the opening message pointed to that record. After that, one part needed the user's answers before it could begin, and a blind pick and some notes before it could finish. Nothing else held up a session.

**Costs:** an ordinary session to write and review the plan.

**Skip it when:** we wouldn't. It is what let the rest run without stopping.

**Adapt it:** take it whole. Template: the staging plan, in [the skill's templates](../plugin/skills/staged-run/templates.md).

## S2 Start every session in the first turn

**Covers:** opening the sub sessions.

**Why it matters:** The app may refuse to start a session from a turn the user didn't type ([What you need](#what-you-need)). A sub session that already exists can be messaged at any time.

**Typical use:**

- Start all of them in the first turn, before anything that runs in the background, even those that must wait.
- **Only the first part begins at once,** with any part that opens by asking the user something, which starts no subagents yet. The others wait, even those that depend on nothing, until the first part has reported what its first batch cost ([S5](#s5-pace)).
- A session that must wait makes its results file, commits it, replies "ready" and stops. A message wakes it later.
- Give the sessions plain names (`run-a`, `run-b`). Their subagents may see the words.
- **Read each one back:** model, effort, permission mode. One that isn't in the mode you expected will stop for approvals with nobody there.
- Write every session's id in the log at once. It is how you reach them after the conversation is summarized.

**Seen here:** seven sessions were started in one turn. The staging session itself had been opened at the wrong effort, and its brief told it to check that first and stop.

**Costs:** a few idle sessions.

**Skip it when:** the user will be there to type "go" for each one.

**Adapt it:** test the app's rules for yourself before a long run. They were checked in the Claude desktop app in December 2026 and may change.

## S3 One brief file

**Covers:** how a sub session learns its job.

**Typical use:** one file, `session-briefs.md`, with three kinds of section:

1. **Staging session:** what it does in its first turn, and on every wake after that.
2. **Every sub session:** the rules they share. Set-up, subagents, pace, commits, how to report.
3. **One section for each part:** only what is particular to it.

The message that starts a session is then short: which sections to read, and the version of the project to work from. **Put earlier results and settled matters in a file with a plain name,** and point to it, since a session's subagents may be shown the messages typed or sent to it ([S7](#s7-keep-the-test-clean)). Change a rule in the file that owns it, then tell the sessions already at work. Pace, models and limits are the plan's; how the sessions work together is this file's.

**Seen here:** the pace rule changed three times in one morning. Each change went into the plan and out to the working sessions in one message each. The first was not carried into the briefs, which still held the old figure until the next change.

**Costs:** the file has to stay right, because a session started late reads it as it stands then.

**Skip it when:** there are only two sub sessions. Put the brief in the message.

**Adapt it:** take the three kinds of section whole. Template: the session briefs, in [the skill's templates](../plugin/skills/staged-run/templates.md).

## S4 Who may write where

**Covers:** many sessions in one folder without collisions.

**Typical use:**

- Each sub session writes only its own subfolder. The staging session alone writes the plan, the log, the user's page (but for each part's own tab) and the project's handoff files.
- **The thing under test is read-only for the whole run.** A change worth making is written up as a draft and installed afterwards. Otherwise later parts test something different from earlier ones.
- Note one base version (a commit) at the start. Every test copy is built from it, in scratch space, outside the project.
- **Leave this run's own folder out of every test copy,** with any handoff, task or notes file that mentions it. They say what is being tested. Compare the copy with a fresh one after each batch.
- Commit by naming paths, never everything at once.
- Repeat these limits in every subagent's brief (guide [A10](trials.md#a10-limits-written-first)).

**Seen here:** eight sessions shared one checkout, over an evening and a morning, with no collision and no lost work. A hook that watches for uncommitted files named another session's several times. The rule "leave files that aren't yours" was enough. When several sessions commit at once, git may say that the index is locked: wait a few seconds and try again.

**Costs:** nothing is fixed while the run goes on, however small.

**Records go in the project, not in a temporary folder.** The tools project's shared record was in one, and was deleted with it the next morning. It was recovered from a transcript.

**Give every session its own scratch folder.** Two that share one can read each other's half-written files. The tools project set this in every command.

**For code that every part changes,** give each sub session its own worktree and branch, and let the staging session merge them. **Seen here (Tools):** four branches were merged many times in one night, with one clash. What kept them apart was that each file had one owner, and a session that needed another's file asked for the change in writing.

**Adapt it:** without git, give each session a dated folder, and copy the project once at the start.

---

# While it runs

## S5 Pace

**Covers:** using a shared usage limit without running into it.

**Typical use:**

- **Measure before you plan the rest.** Let the first part run its first batch alone, and read the usage bars before and after. Correct the plan's estimate from that.
- Set the lines with the user. Theirs, as settled on the second morning (**Ruled**):

| Five-hour bar | What the sessions do |
|---|---|
| Up to 60% | Full speed: two sub sessions at once, four subagents each |
| From 60% | Two subagents at a time in each |
| From 80% | Start nothing new, and let what is running finish. The aim is to end under 90% but close to it |
| Last 30 minutes of the window | None of these lines, and one extra session may start. Four subagents a session and the weekly limit still hold |

- Keep a separate limit for the week, and say which project gives way when two share the bar.
- Every session reads the bar for itself before each batch.
- **Heavy or timed jobs on the PC run one at a time across all the sessions** (guide [A14](trials.md#a14-subagents-as-testers)). Start each through a shared queue ([What you need](#what-you-need)). Eight subagents at once suits reading, not builds.
- To wait, a session sets a background timer and ends its turn. End the timer 30 minutes before the reset if the plan lifts its lines then, and just after the reset if it doesn't. **Measured:** a two-hour timer opened a new turn on time.
- **The staging session needs its own timer** whenever a part is due to start and the pace forbids it. Otherwise no session has a turn coming, and the run sits until the user types.
- A session cut off by the limit can't help itself. Tell the user beforehand: if the run goes quiet, type "continue" in the staging session. **For a night, a one-time scheduled task just after the reset is an option** (guide [A11](trials.md#a11-start-restart-and-stop)). It first reads a heartbeat file, and stops if the staging session is alive. It needs the user's yes. The tools project's fired, found a fresh heartbeat and stopped, as it should. The same user ruled scheduling off for the teaching project's first night, so ask.
- **Keep the PC awake.** A sleeping PC stops every session and timer. Check its power settings before a night.

**Seen here:** one review run cost at most 1.4 points of a five-hour window. The first lines were stricter (nothing new past 75%). The user loosened them after seeing 30% of a window about to go unused. Under the settled lines, the one session at work stopped by itself at 80% and set a timer.

**Costs:** four at once in two sessions took a window from 1% to 40% in 27 minutes (**Measured**).

**Skip it when:** the run is small, or nothing else needs the limit.

**Adapt it:** take the shape, set your own figures, and leave room for the user's own work in the same window.

## S6 Fewer wakes

**Covers:** the hidden cost of the staging session.

**Why it matters:** Each time a sub session ends a turn, the app tells the staging session, which opens a turn of its own and reads its whole window again. Most of those turns have nothing to decide.

**Measured,** by counting transcripts on the second morning: the app had opened 126 such turns. Session A, which started its 69 subagents itself, caused 60 of the notes. Session F ran 94 and caused 9, because it gave long lists of like runs to a subagent whose only job was to start them, three at a time.

**What it cost (Measured,** at published prices**):** those turns took 22% of the staging session's own usage. With the sub sessions' own empty or start-the-next-one turns, about 6% of the whole run. A wake is cheap at first and grows with the window. A runner started 36 runs for $0.39; a session that woke to start each run itself paid about 15 cents a wake.

**Typical use:**

- **For many like runs, use a runner:** one subagent with the list, the briefs and a limit on how many run at once. The runner counts too, so its limit is one less than the session's. The sub session wakes when the list is done. Test first that a subagent here can start others.
- **A runner doesn't watch the usage bar unless it is told to.** Give it only as many runs as fit under the next line, at the measured cost of a run. Then read the bar and hand over the next list. A runner with a shell can also run a usage script before each start, if you have one ([What you need](#what-you-need)). It is an estimate.
- **Or use a dynamic workflow in place of the runner.** Tried once, with four graders (2026-12-22): the script held the limit and woke the session once, not four times. It reports only at its end, so nothing can be committed or stopped between two of its runs, and its agents can't start subagents, so none can run a skill that needs one. For more than about six like runs with no judgment between them. The script sets four at a time, the model, the effort and the form of the answer. Size each list to fit under the next pace line. The user approves workflows, and the number of runs, in the plan and in the message they type. In that trial its agents saw the user's instruction files and the last five commit subjects, no message and no other agent's result: for a blind test, keep scores out of commit subjects while it runs.
- **Or have the sub sessions write to a board.** Each adds one line a finished step to a shared file: the time, the part, the commit, what it needs. The staging session reads it on its own timers. **Seen here (Tools):** no sub session woke the staging session all night. A file also keeps results out of messages that a test's subagents may see. The tools project's sub sessions were scheduled tasks, which send no notes; ones started with `wake_when_done` do.
- Otherwise start a whole batch together, and judge it together.
- **Send only what decides something (Ruled).** A sub session messages the staging session at a few moments only: that the user has answered, if it opened by asking; what its first batch cost; done; needs the user; stopped partway. Everything between goes in "Where it stands" in its results file, committed after each batch.
- **Read progress, don't receive it (Ruled).** The staging session sets one timer an hour while a part is at work. On it, or when the user asks how things stand, it reads the new commits and each working part's "Where it stands", and nothing else. The cost: news can be an hour old.
- **Detach the sub sessions,** with `detach_session`, once each has been read back. The app sends its notes whatever `wake_when_done` is set to, and a detach is what stops them. It can't be undone, and the session leaves its place under the staging session in the sidebar. **Measured, once (2026-12-22):** a detached session ended nine turns, none of them woke the staging session, and both its messages arrived.
- **A note is not an ending.** A sub session that waits for its subagents ends its turn while they work. Have it write a fixed closing line in its results or its message, and go by that. **Seen here (Teaching):** one job sent four notes before it was done.
- On a wake with nothing to do, the staging session answers in a line and opens no files.
- The app says that it may hold notes back after many in a row with nothing from the user. It didn't happen here. A background timer in the staging session is a safety net.
- Summarize the staging session's conversation at a pause, once everything it needs is in the log.

**Costs:** a runner reports late, so a fault in the first run of a list shows only at the end. Check one run before handing over the rest.

**Skip it when:** a part has no more than about six runs. Start those yourself, as many together as the limit of four allows, and on a wake with others still out, judge nothing and end the turn.

**Adapt it:** the runner rests on one session's use of it. Try it on a short list first.

## S7 Keep the test clean

**Covers:** stopping a tested subagent from learning what the test is, or finding the answer.

**Why it matters:** **Measured** on the owner's PC: a subagent is handed more than its brief. It gets messages typed to the session that started it, the project's `CLAUDE.md`, the list of memories, the git status and the last five commit subjects. A search with no folder named runs in the live project. A subagent profile set to leave out the project's instructions (`omitClaudeMd: true`) got neither `CLAUDE.md` nor the memory list, but still got the git status and the commit subjects **(Teaching,** four of four**)**.

**Typical use:**

- Say nothing about what a test looks for in an opening message, a session's name or a commit subject. "Session A, results" is enough.
- Give every subagent a list of what it may open, by full path, and order it to open and search nothing else.
- Afterwards, have a script read each transcript. Throw out and rerun any run that left its list or ran at the wrong model or effort.
- Keep answer keys outside the project until scoring is done.
- **Plant a fault in every check** (guide [A3](trials.md#a3-check-the-check)), including each checking subagent's own list.
- Whoever judges doesn't know which version it is judging. When two sessions' results will be compared, one judge grades both, shuffled together.
- For a matter of taste, the user picks blind: the same passage from each version, unlabelled, in shuffled order. Hold the result back until they have picked.

**Seen here:** of about 270 subagents, the scripts threw out one, which had searched more than it was allowed. One session had graded its own drafts, and the next one saw that the two counts couldn't be compared, so it had the fact findings on all twelve drafts pooled and regraded before scoring. In the teaching project, four readers saw a commit subject that said they were in a trial. In the tools project, the app's auto mode refused a fault planted in the checking script itself. Plant that kind with the user there.

**Costs:** a script to read transcripts, and some reruns.

**Skip it when:** you are producing something and not comparing.

**Adapt it:** take the list of what a subagent can see, and test it again now and then.

## S8 A report is not proof

**Covers:** what happens when a part says it is finished.

**Typical use:** before anything goes on the page the user reads, one fresh subagent, the checker, does the list below. It writes what it opened and found to a file and returns 15 lines at most. The staging session looks up the serious faults and one thing that passed (the user, 2026-12-23; reasons and figures: the review of the staging sessions, under Sources). **Not tried yet in this form:** until then the staging session did the list itself.

1. Read the results file whole, and what was committed.
2. **Count again from the raw records,** with a short script of your own.
3. Open at least three cases against the raw returns or the source. Choose some at random, and some that matter most.
4. For a tool or a check, try it yourself with faults of your own.
5. **Ask where the check gets its facts.** One that reads the same data as the thing it tests has the same faults. Take the facts from the source. The tools project reports that every check it had passed the same wrong results for that reason.
6. Look for clashes with what the user has already ruled. A sub session may not know of a ruling made an hour ago in another part.
7. In the log, say exactly what you opened, and no more.

**Seen here:** every count matched. The reading still found things the parts had not: a fix that contradicted a ruling from the night before, and four fixes that changed what looked like the user's own invention, found only by reading all 348.

**Costs:** done by the staging session, it was the largest part of its work: 29 to 43% of what filled it, in five runs (**Measured**).

**Skip it when:** we wouldn't. In four runs' logs it found 52 faults that the parts had missed.

**Adapt it:** take it whole.

## S9 Bringing rulings to the user

**Covers:** the user's side of the run.

**Typical use:**

- One page, the run board, always current: a private web page with a tab for each topic. The first tab, the Decision Board, opens with what waits on the user, and also says where the run stands and what was not checked; a ruling moves to Settled once it is made, and a corrected answer gets an entry in Changes. Each part writes its own tab as a text file, and a script joins them. A queue of small jobs needs two tabs, the Decision Board and Settled, with the results by job in the second.
- **Write a tab as a reference,** in sentences, with each subtopic whole in its own section and how sure it is. **Seen here, in one run (Tools, 2026-12-24):** the user turned down rows of short highlights. The board took over from the single page used before, `brief.md`, which went stale beside it.
- Each decision has the facts, the real options with what each costs, the recommended one first, and why.
- **Put first what holds up a session,** and say what can wait.
- **Answers, notes and rulings can be given in the staging session.** Record the user's words exactly, with your reading beside them, and send both to the session that needs them. If an answer could be read two ways, say which way you took it.
- **An approval that a sub session must have is given in that session.** Send the user its link. A session may rightly refuse a yes that another one passes on.
- **For a long list, bring a summary by kind,** with examples, how sure you are, and the few that need a look. Don't ask for one yes to hundreds of items nobody has described.
- Show the user what they are judging, in the chat.

**Seen here:** the user ruled mostly with a few words ("All three stand"), which worked because each candidate was already worded. Twice they had to ask for more: which session was waiting on them, and what the 348 fixes were.

**Costs:** rulings pile up toward the end, when several parts finish together.

**Skip it when:** we wouldn't.

**Adapt it:** take it whole, and use the user's own way of being asked, if the project records one.

---

# Getting more from it

## S10 Models and effort

**Covers:** which model does what.

**Typical use:** put a table in the plan, by kind of work. Give the model and effort on each call, and confirm both in the transcript afterwards. The part that tested high effort needed a session at high, and so did the staging session that started it. The others ran at medium. **Seen here:** a session at medium ran subagents at high, so the limit on starting sessions didn't apply to subagents. **Name the effort in the plan's table, or it won't be set.** A subagent runs at its caller's effort unless the call names another, and a session names one only on the user's word or an instruction's. **Measured (Tools):** all 19 of the staging session's subagents ran at extra high for that reason.

**Measured,** in one project, on one kind of text, December 2026:

| Work | What each reader did |
|---|---|
| Catching faults planted in documents (40) | Opus 5.6 at high, 36.3; Sonnet 5.6 at high, 35.3; Opus at medium, 34.0; Sonnet at medium, 28.3 |
| Finding real errors nobody planted | Sonnet at high, about 99 a pass; Opus at high, 53. The extra ones were smaller, and more of its findings had to be thrown out |
| Looking up facts in well-kept notes, with a skill for it | Opus and Sonnet at medium both had 96 of 96 |
| A second read by the same reader | Opus at medium: 2.3 more planted faults and 12 more real errors. Sonnet at high: 25 more real errors |

Low effort on Opus caught as many planted faults as medium, and cost 3% less. Two of these tests were too easy: forty planted faults could not separate the Opus settings, and the look-ups were at the ceiling.

**Costs:** comparing them properly took 60 runs.

**Skip it when:** the plan has only one kind of work.

**Adapt it:** don't take these figures as settled. Take the habit of testing the reader before a large read.

## S11 Let one part feed the next

**Covers:** ordering the parts so that early results improve later ones.

**Seen here:**

- The reviewer test ran first, to choose the reader for the full error read that came last. The rule set beforehand picked one reader. A second measure, which the rule didn't count, favoured another, and the user ruled for that one. **Bring the user the result the rule missed.**
- The errors found on the way in the first part became a list for the last part to confirm. It then skipped those files.
- One part's drafts were the other's comparison, so they were written once.
- The user remarked that one weak passage might show a fault in how such passages are written generally. That led to a draft rule, and the next piece of work was written by it, so the user could judge the rule by its result.

**Typical use:** in the plan's table, say what each part waits for. Put first the part that tests a tool the others will use. When a part starts, point it to a file that names the earlier results and lists what is already settled, so that nothing is found twice.

**Costs:** a part that waits can hold up its successors. Keep such chains short.

**Skip it when:** the parts have nothing to do with each other.

**Adapt it:** take the first two uses. They fit any large review.

## S12 Stopping, resuming and closing

**Covers:** the ends of the run.

**Typical use:**

- **Every sub session can stop at any batch.** Its results file has a short "Where it stands" section: what is done, what is left, the next step, and where its scratch files are.
- **A one-screen `state.md`, written over at each change,** holds the sessions, what runs, what waits and what comes next, so the staging session can carry on after its conversation is summarized. The log is history: searched, never read whole. **Not tried yet.**
- **Say what a fresh staging session does with an open run.** Its opening message is the same one, and without a line for this it would start every session again. The skill has it (`mode-stage.md`): start nothing, read `state.md`, send each unfinished session the new id. **Seen here:** takeovers in three runs; each cost about 160,000 tokens before any work, and some facts stood in no file.
- **Have the hourly look notice silence.** Once sessions are detached, a dead one sends nothing. One that hasn't changed between two looks, and names no wait, is asked; if it doesn't answer, the user is told. **Not tried yet.** Both gaps, and the row on a failed job, were found on 2026-12-22 by a fresh reader who walked a made-up run through the library project's copy of this method.
- **When the user says stop, tell every working or waiting session at once.** Each lets what is running finish, commits, and starts nothing on any later wake, a timer's included, until the user says so.
- **Give each sub session a size limit.** At it, the session saves its place, commits and ends, and a fresh one carries on. The teaching project's is 250,000 tokens (**Ruled** there). That is too tight for some work: the tools project's three sub sessions peaked at 555,000, 630,000 and 730,000 (**Measured**). The staging session has none (the user, 2026-12-23): it saves its state and lets the app compact it, since a takeover leaves no more room and needs the user there.
- **After a stop, clear what starts by itself:** list what is waiting in the shared queue for heavy jobs, and cancel this run's.
- **At the close:** list what was ruled and not yet installed, each as a line in the project's own task list. Install in an ordinary session, not in this one. A sub session is archived once nothing is left for it or from it (the skill, section 5); ask the user about the rest.

**Seen here:** the user paused the run at 75% of a window, with one part at 26 of 60 runs. It went on eight hours later from the same place, in one message.

**Costs:** scratch folders can be cleared by a restart of the PC. Say in the results file how to rebuild what is there.

**Adapt it:** take it whole.

---

# The record

## What the run gave

Seven sub sessions and one part run from the staging session, about 270 subagents, over roughly 45 minutes one evening and two and a half hours the next morning, with the last pieces still going. The weekly bar went from 28% to 38%, then from 43% to 61%, with a little other work in it.

| Part | Question | Result |
|---|---|---|
| A. Reviewer test | Which model finds the most errors? | Nothing beat the reviewer in use (Opus at medium) by enough. Sonnet at high was far better at finding real errors |
| B. Checker | Can the checking script catch what it missed? | A new version: 38 of 40 unseen faults caught, no false alarm, faster |
| C. Quiz | Can the right answer be found in the notes? | By a session, nearly always. From the short pages made for the user alone, two in three |
| D. Rehearsal | Can a fresh session produce the finished document? | Yes, three times. The user then said what it lacked |
| E. Instruction load | Which instruction files earn their place? | No cut passed the bar |
| F. Replay | Do the rules from past corrections work? | 38 of 40 with them, 14 of 40 without. One rule failed, and a new wording passed on the same case |
| G. Contradiction sweep | Do the instruction files disagree? | Eight real conflicts |
| H. Error read | What is wrong in the notes today? | 348 confirmed errors, with fixes |

## What went wrong

| What happened | What to do about it |
|---|---|
| The staging session opened at the wrong effort | Have it check itself first, as this one did |
| It passed on a sub session's early finding, which turned out to be false | Leave unfinished findings in the sub session, or say plainly that they are unchecked |
| It logged that four sets of answers had been opened when two had | Write the log line after the check, from what was opened |
| 126 wake turns, many of them with nothing to do | [S6](#s6-fewer-wakes) |
| The test's page was unreadable in the user's dark mode | Set both text and background colours in any page the user is sent, and offer the text in the chat |
| The user couldn't tell which session was waiting on them | Say it in each message: which session, which question, and that they can answer here |
| A list of 348 fixes was put up for one yes | Summarize by kind first, with a confidence |
| Two of the fixes would have cut an unsourced detail that turned out to stand in a history file or an approved example | Search both before cutting one |
| The first draft of this page left out the tools, and would have started every part at once. The second could have stalled at a pause, or ignored a stop | Have fresh readers try to follow a method, one after another, before trusting it |

## Still unproven

- **A second run of this kind.** Several questions at once has been done once, in one project. The queue has run twice, with two jobs and with seven, for the same user.
- **A longer queue than seven jobs,** or one with nobody there. Seven, some building on each other's files, have worked once (Library, 2026-12-22), with the user nearby.
- **A night with nobody there, for this kind of run.** The user was in and out all through ours. The tools project's code trials ran seven and a half hours alone, once.
- **A last half hour with no lines,** from start to finish, under the settled pace.
- **Waiting out a reset on a timer** has worked once (Tools): the staging session set one at 87% of a window, and it woke just after the reset.
- **Taking over from a dead session.** The scheduled restart has only ever found the first session alive.
- **Crossing the weekly limit,** or the staging session dying. The run's plan says what to do, and it hasn't been needed.
- **Sub sessions in the cloud.** Worktrees have worked once (Tools).
- **Whether fewer sessions would have done as well.** Nothing was run both ways.

If a project tries it, add what happened here.

## Sources

The records behind this page are private to the owner of this copy.

**The review of the staging sessions,** 2026-12-23: `staging-postmortem/findings.md`, beside `guides/` in the private copy.

**Checked on 2026-12-22,** against the transcripts, git and the shared board: the hours with nothing typed, the timer that woke after the reset, the start of the three sub sessions, the restart that stood down, how full each window got, the subagents' effort, the merges and the clash. The rest of what is marked (Tools) is as that project reported it.
