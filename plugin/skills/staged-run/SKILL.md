---
name: staged-run
description: "Plans, runs and closes a staged run: one staging session that starts, paces and checks several other sessions, each with subagents of its own. Use when the user asks for a staged run, or when a run's opening message names this skill. Three or more separate questions, a list of jobs already ruled on, or parts of one change that each fill a session. Not for one question or one item, however large: that is one session with subagents."
argument-hint: "plan <run> <what it is for> | stage <run> | close <run>"
---

# Staged run

If `.claude/skill-notes/staged-run.md` exists in this project, read it now. Where the two differ, it wins.

Three layers. The **staging session** paces, checks, and brings rulings to the user. Each **sub session** does one part and judges it. Their **subagents** read, draft and check.

**What always holds:**

- The user rules on the plan before anything starts, and on what comes out. Never pass on an approval they didn't give. One that a sub session must have is given in that session: send the user its link.
- Sub sessions are started only in a turn the user typed. After a refusal, tell the user its words; don't try another way round. Try the same start again only in a turn where the user asks for it.
- When you start a timer, a background command or a subagent, write its id and what it is for in `log.md`, in the same turn. Over 200,000 tokens, before you end a turn to wait (for a timer, a run, a subagent or the user), bring `log.md` up to date and commit: the app may compact a session that has been idle for about an hour.
- **After a compaction,** first read again this skill, the project's notes for it, the plan's rulings, and in `log.md` the sessions and "What comes next". The summary is a lead, not a source: a number, quote, verdict or approval counts only if a file holds it. A check that was cut in the middle starts again. Look up each id in `log.md` before you start one like it: the app's own list can come back empty.
- When the user says stop, nothing starts on any later wake, a timer's included, until they say so (section 7).
- A report is not proof. Nothing goes on the user's page as checked before section 5 is done.
- In a question run, no commit subject, session name or message says what a test looks for or how one came out: the parts' subagents may be shown them.
- Merging, publishing and deleting need the user's own yes, unless the plan holds it. An edit to an instruction file, a hook or a setting needs their go-ahead in the session that makes it, unless the plan names that edit and the user's ruling says that the plan is enough.

| Said | Do |
|---|---|
| `plan <run>` | Section 2, in an ordinary session with the user |
| `stage <run>` | Section 3 |
| `close <run>` | Section 8 |
| You are a sub session | Leave this file. Read `sub-sessions.md` beside it |

**The run's folder** is `design/<run>/`, unless the notes or the plan name another. `templates.md`, beside this file, has the form of each file.

| File | Holds | Written by |
|---|---|---|
| `plan.md` | Decisions and rulings, the parts, the limits. It wins over this skill and the notes for its run | The planning session; from the start on, the staging session |
| `session-briefs.md` | The opening message; a section or card for each part | The planning session |
| `log.md` | Session ids, usage, events, what was checked, what comes next | The staging session |
| `brief.md` | The page the user reads | The staging session |
| `<part>/results.md` | One part's record, and "Where it stands" | That sub session |

## 1. Which kind of run

| | Question run | Queue run | Build run |
|---|---|---|---|
| For | Several separate questions: a test, an audit, an error read | Jobs the user has already ruled on | Changes to try, or parts of one change |
| The live files | Read-only. A fix is written up as a draft | Each job changes only the files its card names | Each part changes its own files on its own branch, in its own worktree. No two parts own the same file |
| At work at once | Two | One, so that a fault is easy to trace | Two, or as many as the plan says |
| Comes together | On `brief.md` | Job by job | The staging session merges, on the user's yes |
| Something needs a ruling | It goes on `brief.md`; the part may wait | It is logged and left; the next job that doesn't rest on it starts | It goes on `brief.md`; the part takes its next trial |

Starting a session costs tens of thousands of tokens before any work, so put small jobs together. Split one that would pass the size limit.

## 2. `plan <run>`

1. Fill in `plan.md` and `session-briefs.md` from `templates.md`.
2. Put every decision the run rests on to the user: the facts, the real options with what each costs, the recommended one first, and why. A part has its question, its bar, its number of runs, what it waits for and what it leaves. A job has a card. The first part of a question run is one that uses subagents, since its first batch prices the rest.
3. Have a fresh subagent (Opus, medium) try to follow the plan, the briefs and this skill, and say where it got stuck. Fix what holds.
4. Record the rulings in `plan.md`, in the user's words, dated. Add the run to the project's task list. Commit the folder and everything the run rests on.
5. Give the user the opening message, and the model, effort and permission mode to open the new session on. A session can't start one above its own effort, and in a mode that asks, a session stops with nobody there.

## 3. `stage <run>`: the first turn

**If `log.md` says the run is open, this is a takeover.** Do step 1 below. Start nothing, whatever the opening message says: the sessions that `log.md` lists exist, and you tell the user so. A part it lists no session for was never started: name it to the user, and start it only when they then ask. Where the app lets a session set titles, name this one "<run>: staging <n> (active)" and the last one "<run>: staging <n-1> (closed)". Write this session's number and id in `log.md`, send the id to every unfinished session, commit, and go to section 4. The takeover counts as an hourly look.

Otherwise, in this order. Nothing runs in the background before step 6.

1. Check with `get_session` ("self") that this session is on the model, effort and permission mode the plan names. If not, tell the user and stop.
2. Write in `log.md` the line `**Run:** open, <date>`, the base commit (HEAD before this commit), this session's number (1) and id, and the bars from `get_usage`. Where the app lets a session set titles, name this one "<run>: staging 1 (active)". Commit.
3. Start every sub session with `start_session`: `initiation` "user_asked", `context` "fresh", `wake_when_done` true, `use_worktree` false (a build run's parts make their own worktrees), a `background` that only names the run, its folder and its plan file (the tool refuses one under 80 characters), the plan's model, effort and permission mode where the tool takes them, and a plain name such as `<run>-a`. The messages are in `templates.md`. The first part begins now. So does one that opens by asking the user something, but it starts no subagent until told to begin. Every other one replies `ready` and stops.
4. Read each one back with `get_session`. Tell the user at once of one on the wrong model, effort or mode, and of any refused start. Log each name and `local_` id, and commit.
5. Then detach each one with `detach_session`, so that only its own messages wake this session. It can't be undone, so read it back first. If a detach is refused, or there is no such tool, log it and carry on: the app will then wake this session whenever a part ends a turn.
6. Write `brief.md` and commit it. Tell the user which session needs them first, with its link, or that none does. Set a one-minute background timer. On the turn it opens, set the first hourly timer and tell the user that they can leave.

**A tool named here is missing?** Look for its replacement. Without `start_session`, the user opens the sessions by hand from the same messages. Without `get_usage`, or when it gives no reading, ask the user for the bars; never guess them. The first turn's starts don't wait for the answer; the next go does.

## 4. Every later wake

- **Each wake reads this whole window again.** Nothing to decide: one line, no file opened. Take no other work while the run is open; offer a new request a session of its own.
- **One timer an hour** while a part is at work. On it, or when the user asks how it stands, read the new commits (`git log --all` when parts have branches) and each working part's "Where it stands", and nothing else.
- **A working part that hasn't changed since the last look,** and names no wait that explains it: read it with `get_session` and message it. No answer by the next look: log it as stopped, message it to start nothing more, put it first on `brief.md`, and tell the user. In a queue run the next job that doesn't rest on it then starts, and you tell the user that it runs out of order.
- **A part is finished** when its results end with a committed line `Closed: <part>, done`. The app's note that it ended a turn isn't that: it may be waiting for subagents. Check it by section 5.
- **Send the next go** with `SendMessage` to the `local_` id, in the plan's order and pace. In a question or build run, none goes out until the first part has said what its first batch cost. In a queue run the base commit is the one the last finished job left. What the part needs to know from earlier ones goes in `inputs-<part>.md`, not in the message: its subagents may be shown that.
- **A go is due and the pace forbids it:** set a background timer for when the lines lift, log it, and send the go when it ends. No other session will wake this one.
- **A part needs a fresh session** (it stopped, died, or reached its size limit): ask the user for a word in this chat, and start it in that turn, with the message for a replacement in `templates.md`; then read it back, log it and detach it as in section 3. In a queue run with another job at work, it waits for its go.
- **A part needs a change in a file that another part owns** (a build run): have the owner make it, and tell the part that asked when it is committed.
- **A follow-up to a finished job** goes back to the session that did it. It knows its files.
- **The user answers here:** write their exact words and your reading of them in `log.md`, and send both to the session that needs them; in a question run by its `inputs-<part>.md`, as above. An answer that changes the plan (a limit, the pace, a part) goes into `plan.md` first, dated, beside the line it changes.
- **If the plan names a heartbeat file or a shared board:** write the time to the first on every wake, and read the second on your own timers.
- Keep `log.md` and `brief.md` right at every wake that changes something, "What comes next" included. Commit both.

## 5. Checking a finished part

**Every part:** the commit exists, it holds only that part's files, the results are closed. In a question run, also that nothing the part read has changed since the base commit.

**Also, when the user will rule on it or a later part rests on it:**

1. Read the results whole.
2. Count again from the raw records, with a script of your own.
3. Open at least three cases against their source, some at random and some that matter most.
4. For a check or a tool, plant a fault of your own. Prove your own script the same way.
5. Ask where the part's check got its facts. One that reads the same data as the thing it tests has the same faults.
6. Look for clashes with what the user has already ruled, this run's rulings included.
7. In `log.md`, say exactly what was opened, after opening it.

**A part that fails** is marked so in `log.md`. Don't repair it. Nothing that rests on it starts; the next one that doesn't does. A failed commit stays until the user says to undo it.

**Before a merge** (a build run): the main folder has no uncommitted change to the files concerned, and the main branch has been brought into the part's branch and checked there. Show the user a summary by kind, anything dropped or weakened in full, and the undo. After the merge, run the project's checks on the result: parts that pass alone can clash.

**Archive a sub session once nothing is left for it or from it:** its results are closed and checked; what the user had to rule on is ruled, and put in or merged; no later part needs it; no message to or from it is unanswered; nothing of its runs in the background; and what the user typed there is on file (`scripts/typed_messages.py`). Then archive it, with one line in `log.md`. If one of these is open, or you can't tell, leave it open and write in `log.md` what it waits for. Only sessions this run started, never one the user opened. If a fault turns up later, reopen it.

## 6. What the user reads and rules

- `brief.md` is right at any moment. In order: what matters most; what waits on the user, with whatever holds up a session first; what is ruled; results by part; what was not checked.
- Each decision has the facts, the real options with what each costs, the recommended one first, and why. Say which session is waiting, and that the answer can be given here.
- A long list comes as a summary by kind, with examples, how sure we are, and the few that need a look.
- In a matter of taste the user picks blind, and that part's result is held back until they have. Show them what they are judging, in the chat.

## 7. Pace, stopping, size

- **Pace** is the plan's, or else the user's shared rules'. With neither: full speed to 60% of the five-hour bar, two subagents at a time in each session from there, nothing new from 80%, then a background timer that ends just after the reset. Read the bars before each go.
- **The user says stop:** write it in `log.md` first, under "What comes next", so that a later wake sees it. Then tell every working or waiting session at once, and cancel this run's waiting jobs in any shared queue. What is running finishes and is committed.
- **The run goes quiet:** a session cut off by the usage limit can't restart itself. The user types "continue" here; read `log.md` and ask each unfinished session where it stands. Tell them so before they leave.
- **Before a night,** ask the user to check that the PC won't sleep.
- **At the plan's size limit** (400,000 tokens where it names none; `get_usage`, `context`), bring `log.md` up to date and commit. With the user there, cancel this session's timers, and give them the opening message again for a fresh session, with "staging session <n+1>" at its end. Section 3 opens with what that one does. With nobody there to start it, keep the timers and go on, and save after every step. After a compaction: "What always holds", above.

## 8. `close <run>`

1. Read what the user typed in each sub session (`scripts/typed_messages.py`), and check that each ruling is on file.
2. Each ruling not yet installed gets a line on the project's task list. The run's own line goes when the folder is moved (step 6); until then it says what is still waited for. Installs from a question run are made in an ordinary session or a queue run.
3. `log.md`'s line becomes `**Run:** closed, <date>`. Bring the handoff up to date by the project's rules.
4. Switch off any scheduled task the run set up. Ask the user before clearing worktrees and scratch. Archive the sub sessions still open that meet section 5's rule, and ask about the rest.
5. Ask whether to record what the run taught, and where.
6. When nothing in it waits to be installed or ruled, move the folder to where the project keeps finished work. Commit.
