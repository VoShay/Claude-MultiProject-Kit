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
5. **The board.** <Every tab: Decision Board, Settled, the topics by name, Changes / Decision Board and Settled.> It is put online as a private page, which only the user can open, and stays there after the close. The user's yes to this plan covers that page and its updates.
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
- Each session writes only its own subfolder and its tab on the board, besides that. The staging session alone writes `plan.md`, `state.md`, `log.md`, the rest of `board/`, <and the project's handoff files>.
- Test copies are built in scratch from the base commit.
- Never: <send or publish anything but the run's board, install, change a setting, edit an instruction file, write to memory, delete outside a session's own scratch>.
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
Tab on the board: <`<topic>.md`, or none>
<Only what is particular to this part: how to choose cases, what to watch for, what it leaves. The first part adds: run the first batch alone, and report the bars before and after it, and each run's tokens.>

## Job 1 (Session A): <the job in a few words>
Subfolder: `<a plain name>`, for its results
Tab on the board: <`<topic>.md`, or none>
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
**Board:** <its address, and the version that is live>
**Next:** <the next step, and what it waits for>
```

## The board

In the run's `board/`, a text file for each tab. For a queue of small jobs, two tabs, the Decision Board and Settled. The first has no `More:` lines and no Tab column. The second gets `## Results by job` at its end: one `###` a job, which ends with how sure it is and holds any correction. Whether a second reader has checked the results stands once, at the head of that section. A topic that the user adds gets a tab of its own beside them.

### How a tab is written

- **One writer a file,** named on its second line. Another session's tab is changed by asking its writer.
- **A tab says what is true now.** A correction replaces the old text and gets an entry in Changes.
- **Line 2 carries the time,** taken from the clock at every edit: `Updated 10:40 AM, December 24, 2026, by Session A`. `build_board.py` refuses a time that is ahead.
- **Sentences and short paragraphs,** with a table where there are numbers. Bullets only for true lists. A row of highlights is no explanation.
- **All key details of a subtopic stand in its own section,** so that it can be read alone, days later.
- **Plain words.** Explain a term of the run where a tab first uses it. No file names, but in Settled, in a decision about that file, and in one closing line that may say where the full working is.
- **How sure:** closes each subtopic: looked up, measured, calculated or estimated; and from how many cases. Whether a second reader has checked the results behind the tab stands once, under Purpose; until then it holds first answers, and a figure that the check left out says so where it stands.
- **A ruling moves in the pass it is given:** from the Decision Board to Settled, and the staging session tells the writer of every tab that still shows it as open. A ruling that the user corrects replaces its row, with the new time, and gets an entry in Changes.
- **Exact wording to be installed** goes in `log.md` or the part's results, not on the board; a line that needs the user's yes is quoted in the chat.
- **An empty section** says "Nothing."
- **In a matter of taste,** a result held back for a blind pick stays off every tab until the user has picked.

### board.txt

```
title: <the run's name in two to four words>
description: <two to four plain sentences on what the page is, for the user's search. No person's name>
tabs:
decision-board
settled
<topic>
changes
```

A file is named for its topic (`fonts.md`), never for a session or a number; in a question run, by a name that doesn't show what is tested. A second topic is a new file. The staging session adds a topic's line once its file exists; until then the script puts the tab last.

### decision-board.md

```
# Decision Board
Updated <time>, <month day, year>, by staging

## Open decisions

### 1. <The question, in full>

- **Evidence:** <the facts it rests on, in two or three sentences>
- **Our pick:** <one course, what it costs, and why; or "None: only you know this.">
- **Or:** <each other real course, and what it costs>
- **Holds up:** <the session that waits for this. Without one, no such line>
- **More:** [<tab>](#<tab's file name>), "<header>" <No such line while that tab doesn't exist>

## For you to do or look at

<What isn't a ruling: a program to close, a page to look at, a session to open. With the reason, and by when if there is a date.>

## Where the run stands

<A short paragraph: who works on what, what has changed in the live files, and the findings that matter most.>

## Approved, not yet done

| What you approved | Where it stands |
|---|---|

## Decisions that can wait

| Decision | Until when | What we know now | Tab |
|---|---|---|---|

## Topics to explore next

| Topic | What it would settle |
|---|---|

## Not checked

<What nobody has checked and could change a decision, by part.>
```

What holds up a session comes first. Small decisions of a kind share one number and a table, `| | The question | Our pick, and what it costs | Or |`, its rows lettered, so that the page can be read at one sitting. One with options stands under Open, even if it can wait. A decision keeps its number, and no number is used twice; the plan's own decisions, and a ruling that was never a question here, have none. "Approved" has a row for each piece of work, not for each ruling; a row leaves "Approved, not yet done" when it is done, and Settled gets the date.

### settled.md

```
# Settled
Updated <time>, <month day, year>, by staging

## Your rulings

| No. | When | What you ruled | Done |
|---|---|---|---|

## Our advice, not your ruling

<What we chose or suggest, and that you haven't ruled on it.>
```

### <topic>.md

```
# <Topic>
Updated <time>, <month day, year>, by Session <letter>

## Purpose

<Two or three sentences on what this topic is for. Then: "Checked by a second reader: " and "yes", "not yet" or "yes, but for" what.>

### How the goal changed

<A short paragraph, only if it did.>

## Currently working on

<A sentence or two.>

## Open questions and rulings

<What waits for the user: its number and a line; the question in full is on the Decision Board. Then what the user has ruled, with the time.>

## Contents

1. <Each header below, word for word, without a link>

## <Subtopic>

<What was pursued, and why. What was learned or changed; an answer that was overturned is named, with what replaced it.>

| <Where there are numbers> | |
|---|---|

**How sure:** <by the rule above>
```

### changes.md

```
# Changes
Updated <time>, <month day, year>, by staging

Newest first.

## <Month day, time>. <What changed, as a statement>

<Three to five sentences: what we told you before, what holds now, why it changed, and what it means for you.>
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
