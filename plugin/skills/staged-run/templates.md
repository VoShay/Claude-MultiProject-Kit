# Templates for a staged run

`plan <run>` fills these in, in the run's folder. Drop a part that doesn't apply. Once filled, a file belongs to its run. `<skill>` is the full path of this skill's folder.

## plan.md

```
# <run>

**Goal:** <what the user will have at the end>
**Kind:** question run / queue run / build run
**Next step:** <the user rules on the decisions / the run is open, and state.md holds where each session stands>

## Decisions

1. **<Decision>.** <The facts.> *Recommended:* <one course, and what it costs>. *Or:* <each other real course, and what it costs>. Why the first: <the reason>.
2. **Pace.** <The user's shared rules / other lines.> The week: <the limit, and what happens at it>. <Which project gives way, if another shares the bar.>
3. **If the staging session dies in the night.** *Recommended:* nothing automatic; the user types "continue". The cost: the run waits until then. *Or:* a one-time scheduled task just after the reset, which stops if a heartbeat file is recent. The cost: <what it costs here>. It needs the user's yes. Why the first: <the reason>.
4. **Size limit.** <400,000> tokens for a part. The staging session has none.
<Once ruled: the date and the user's words, with the facts it was ruled on kept.>

## The parts (a question or build run)

| | Part | Question or outcome | Runs, about | Waits for | Model, effort | Subfolder, or branch |
|---|---|---|---|---|---|---|
| A | <name> | <question> | <n> | nothing | <Opus, medium> | `<a plain name: subagents may see it>` |

**Order.** At most <two> at work at once. First <the part that tests a tool the others use>, then <...>.

**Part A.** Material: <what its subagents get, and what is left out>. Compared: <...>. Bar: <what passes, set now>. Proof that the check works: <the planted fault>. Leaves: <files, and who uses them>. <A build run: the files it owns.>

## The jobs (a queue run)

The cards are in `session-briefs.md`, in order. <Which job rests on which.>

## Sessions and models

The staging session: <model, effort, permission mode>, at least the highest effort of any part. <A table for subagents, if it differs from the skill's.>

## Usage

Room now: <bars, date, time>. A run costs: <not known until the first batch>. The whole plan: <estimate>. Left-over usage goes to: <in order, or nothing>.

## Limits

These bind every session and are repeated in every subagent's brief.

- <Question run:> Read-only: <paths>. <Queue run:> A job changes only the files its card names. <Build run:> A part changes only its own files, on its branch; nobody but the staging session touches the main branch.
- Each session writes only its own subfolder, besides that. The staging session alone writes `plan.md`, `state.md`, `log.md`, `brief.md`, <and the project's handoff files>.
- Test copies are built in scratch from the base commit.
- Never: <send or publish anything, install, change a setting, edit an instruction file, write to memory, delete outside a session's own scratch>.
- What the user hasn't decided is named and left open.
- A result that passes its bar but looks wrong goes to the user with the reason.

## What the user does

| When | What | About |
|---|---|---|
| To start | Opens a session on <model, effort, mode> and pastes the opening message | 5 minutes |
| <when> | <answers, a blind pick, a ruling, a merge> | |
| If the run goes quiet | Types "continue" in the staging session | 1 minute |
| Before a night | Checks that the PC won't sleep | 1 minute |

## Stop

<When every part has reported; at <n>% of the week; or when the user says so.>
```

## session-briefs.md

```
# Session briefs for <run>

## The opening message

/staged-run stage <run>

You are the staging session for <folder>. My rulings are in its plan.md, under "Decisions". In this turn, start all <N> sub sessions, before anything that runs in the background. I want them started now. I approve the subagent models and effort levels the skill and the plan name, the background timers, and each sub session using subagents for its work.
<Say nothing here about what a part tests: subagents may see it.>

## What each sub session is sent

First, or one that opens by asking the user: "You are Session <letter> of <folder>. Your staging session is <local_ id>. The base commit is <hash>. Read `<skill>/sub-sessions.md` whole and '<your heading>' in `<folder>/session-briefs.md`, and do what they say." For one that opens by asking, add: "Start no subagent until a message says Begin."

Every other: the first two sentences, then "Create `<folder>/<subfolder>/results.md` with one heading, 'Session <letter>'. Commit that path with the subject '<run>: Session <letter>, results'; if git says the index is locked, wait a few seconds and try again. Leave files that aren't yours. Reply `ready` and stop. A message will tell you when to begin." In a build run, in place of the order to create and commit that file: "Write nothing yet."

A replacement for a session that stopped: "You are Session <letter> of `<folder>`, in place of one that stopped. Your staging session is <local_ id>. The base commit is <hash>. Read `<skill>/sub-sessions.md` whole and '<your heading>' in `<folder>/session-briefs.md`, and carry on from 'Where it stands' in `<folder>/<subfolder>/results.md`." If it must wait, in place of the last two sentences: "Keep `<folder>/<subfolder>/results.md` as it is. Reply `ready` and stop. A message will tell you when to begin." Its go then ends with the same "carry on from".

The go, to each of those in its turn: "Begin. The base commit is <hash>. Read `<skill>/sub-sessions.md` whole and '<your heading>' in `<folder>/session-briefs.md`<, and `inputs-<part>.md` beside it>, and do what they say."

## Session A
<Only what is particular to this part: how to choose cases, what to watch for, what it leaves. The first part adds: run the first batch alone, and report the bars before and after it, and each run's tokens.>

## Job 1 (Session A): <the job in a few words>
Subfolder: `<a plain name>`, for its results
Outcome: <the one thing that exists at the end>
Rulings that bind it: <file and number of each>
Read, whole: <files and sections, and no others>
Change only: <files>
By: <the skill or rule that says how>
Checks: <what must be true, and how it is shown>
Rests on: <an earlier job, or nothing>
Checked in full, by a fresh checker: <yes, when the user will rule on it or a later job rests on it>
```

## log.md

```
# <run>: the staging session's log

**Run:** open, <date>
**Base commit:** `<hash>`. Times are <zone>.

## Usage
| When | Five-hour bar | Week | Note |
|---|---|---|---|

## Events
- <time>. <For a finished part: the commit, what was counted again, which cases were opened, what was not. For a ruling: the user's words exactly, then how they were read.>
```

## state.md

Written over, never added to; 60 lines at most. What is over goes to `log.md` in a line.

```
# <run>: where it stands, <time>

**Staging session:** <n>, `<local_ id>`. **Working by:** <the mode page and step, or section 4>. **Stopped by the user:** <no / since when>.

| Session | Name | Id | Model, effort and mode, read back | State |
|---|---|---|---|---|

**Running:** <each timer, command and subagent: id, what for, when it ends>
**Waits for the user:** <what, since when, which session it holds up>
**Promised or agreed in the chat:** <what no other file holds yet>
**Next:** <the next step, and what it waits for>
```

## brief.md

```
# <run>: the page to read

**Last updated:** <time>, after <event>. **Working now:** <sessions>. **Changed in the live files:** <nothing / which jobs>.

## What matters most

## Waiting on you
### 1. <The question>
<The facts. *Recommended:* one course, and what it costs. *Or:* each other real course, and what it costs. Why the first.>

## Ruled
<Date, the user's words, how they were read, installed or not.>

## Results by part

## Not checked
```

## results.md, one for each part

```
# Session <letter>

## Where it stands
<Done, left, the next step, any timer, and how to rebuild what is in scratch.>

## Trial <letter>1: <a few words>
**Question.** **Compared.** **Bar.** **Expected.** **Proof of the check.**
<After it:> **Result.** **Verdict.** **How far to trust it.** **Found on the way.** **Not checked.** **For the user.**

<A job has this in place of trials:>
## What was done
**Changed.** **Checks, and how each was shown.** **Left undone.** **For the user.**

Closed: <part>, done
```
