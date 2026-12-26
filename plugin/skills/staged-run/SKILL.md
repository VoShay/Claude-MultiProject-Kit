---
name: staged-run
description: "Plans, runs and closes a staged run: one staging session that starts, paces and checks several other sessions, each with subagents of its own. Use when the user asks for a staged run, or when a run's opening message names this skill. Three or more separate questions, a list of jobs already ruled on, or parts of one change that each fill a session. Not for one question or one item, however large: that is one session with subagents."
argument-hint: "plan <run> <what it is for> | stage <run> | close <run>"
---

# Staged run

If `.claude/skill-notes/staged-run.md` exists in this project, read it now. Where the two differ, it wins.

| Said | Do |
|---|---|
| `plan <run>` | Read `mode-plan.md`, in an ordinary session with the user |
| `stage <run>` | Read `mode-stage.md` |
| `close <run>`, or the user says in other words that the run is over | Read `mode-close.md` |
| You are a sub session | Leave this file. Read `sub-sessions.md` |

These pages stand beside this file. For `plan`, `stage` or `close`, read the page whole, now, before you act, and then the sections below: it rests on them. The project's notes win over the pages too.

The **staging session** paces, checks, and brings rulings to the user. Each **sub session** does one part and judges it. Their **subagents** read, draft and check.

**What always holds:**

- The user rules on the plan before anything starts, and on what comes out. Never pass on an approval they didn't give. One that a sub session must have is given in that session: send the user its link.
- Start sub sessions only in a turn the user typed. After a refusal, tell the user its words and try no other way round; try the same start again only in a turn where the user asks for it.
- **The staging session does no part's work.** What the user adds, to the run or beside it, gets a session of its own, started in that same turn: only a turn they typed can start one. Answer here what `state.md`, the board or one more file answers.
- When you start a timer, background command or subagent, write its id and purpose in `state.md` in the same turn.
- Over 200,000 tokens, before ending a turn to wait (for a timer, a run, a subagent or the user), bring `state.md` up to date and commit: the app may compact a session idle for about an hour.
- **After a compaction,** before anything else, read `state.md`, this skill, the `mode-` page `state.md` names, the project's notes for this skill, and the plan's rulings. Search `log.md`, never read it whole. The summary is a lead, not a source: a number, quote, verdict or approval counts only if a file holds it. A check cut in the middle starts again. Look up each id in `state.md` before you start one like it: the app's own list can come back empty.
- When the user says stop, nothing starts on any later wake, a timer's included, until they say so (section 7).
- A report is not proof: nothing goes on the user's page as checked before section 5 is done.
- In a question run, no commit subject, session name or message says what a test looks for or how one came out: the parts' subagents may be shown them.
- Merging, publishing and deleting need the user's own yes, unless the plan holds it. Ask before clearing the run's worktrees and scratch. Editing an instruction file, a hook or a setting needs their go-ahead in the session that edits, unless the plan names that edit and the user's ruling says the plan is enough.

**The run's folder** is `design/<run>/`, unless the notes or the plan name another. `templates.md`, beside this file, has the form of each file.

| File | Holds | Written by |
|---|---|---|
| `plan.md` | Decisions and rulings, parts, limits. For its run it wins over this skill, its pages and the notes | Planning session; from the start on, staging session |
| `session-briefs.md` | The opening message; a section or card for each part | Planning session |
| `state.md` | One screen, written over at each change: sessions, ids of what runs, what waits and for whom, what was promised, what comes next | Staging session |
| `log.md` | Usage, events, what was checked. Added to, a few lines an event | Staging session |
| `checks/<part>.md` | What the checker opened, counted and found | The checker (section 5) |
| `board/` | The page the user reads (section 6): a text file for each tab, `board.txt`, and `index.html` built from them | Staging session; a topic's tab, the part that works on it, if one does |
| `<part>/results.md` | One part's record, and "Where it stands" | That sub session |

## 1. Which kind of run

| | Question run | Queue run | Build run |
|---|---|---|---|
| For | Several separate questions: a test, an audit, an error read | Jobs the user has already ruled on | Changes to try, or parts of one change |
| Live files | Read-only. A fix is written up as a draft, and installed in an ordinary session or a queue run | Each job changes only the files its card names | Each part changes its own files, on its own branch, in its own worktree. No two parts own the same file |
| At work at once | Two | One, so that a fault is easy to trace | Two, or as many as the plan says |
| Comes together | On the board | Job by job | The staging session merges, on the user's yes |
| Needs a ruling | Goes on the Decision Board; the part may wait | Goes on the Decision Board and is left; the next job that doesn't rest on it starts | Goes on the Decision Board; the part takes its next trial |

A session costs tens of thousands of tokens before any work: put small jobs together. Split one that would pass the size limit.

In a run across several projects, each session follows the `CLAUDE.md` of the project it changes, and each repository gets its own branch, worktree and merge.

## 2. `plan <run>`

The steps are in `mode-plan.md`.

## 3. `stage <run>`: the first turn

The steps are in `mode-stage.md`. **On the turn that opens with `stage <run>`, if `log.md` says the run is open, this is a takeover:** start nothing, whatever the opening message says, and follow that page's part on it.

A session can't start one above its own effort, and in a mode that asks, a session stops with nobody there.

**A tool named here is missing?** Look for its replacement. No `start_session`: the user opens the sessions by hand from the same messages. No `get_usage`, or no reading from it: ask the user for the bars, never guess. The first turn's starts don't wait for the answer; the next go does.

## 4. Every later wake

- **Each wake reads this whole window again.** Nothing to decide: one line, no file opened.
- **One timer an hour** while a part is at work. On it, or when the user asks how it stands, read the new commits (`git log --all` when parts have branches) and each working part's "Where it stands", and nothing else.
- **A working part unchanged since the last look,** with no wait named that explains it: read it with `get_session` and message it. No answer by the next look: log it as stopped, message it to start nothing more, put it first on the Decision Board, and tell the user. In a queue run the next job that doesn't rest on it then starts; tell the user that it runs out of order.
- **A part is finished** when its results end with a committed line `Closed: <part>, done`. The app's note that it ended a turn isn't that: it may be waiting for subagents. Check it by section 5.
- **Send the next go** with `SendMessage` to the `local_` id, in the plan's order and pace.
  - A part that opened by asking the user something starts no subagent until told to begin: send its go once it says that the user has answered and the pace allows.
  - Question or build run: until the first part has said what its first batch cost, only that first part gets a go.
  - Queue run: the base commit is the one the last finished job left.
  - What the part needs from earlier ones goes in `inputs-<part>.md`, not in the message: its subagents may be shown that.
- **A go is due and the pace forbids it:** set a background timer for when the lines lift, log it, and send the go when it ends. No other session will wake this one.
- **A part needs a fresh session** (it stopped, died, or reached its size limit): ask the user for a word in this chat, and start it in that turn, with the replacement message in `templates.md`. In a queue run with another job at work, it waits for its go.
- **Any start on a later wake** (a replacement; a part or job the user adds; a refused start tried again; a part never started, once you have named it to the user and they ask for it): open `mode-stage.md` first, and do its steps 3 to 5 for that session alone: settings, read-back, log, detach. Its part on a takeover isn't meant. Until all three steps are done, `state.md` keeps the line "starting <part>: steps 3 to 5 of `mode-stage.md`".
- **A part needs a change in a file that another part owns** (a build run): have the owner make it, and tell the part that asked when it is committed.
- **A follow-up to a finished job** goes back to the session that did it: it knows its files.
- **The user answers here:** write their exact words and your reading of them in `log.md`, and send both to the session that needs them; in a question run, by its `inputs-<part>.md` and a message that only names that file. An answer that changes the plan (a limit, the pace, a part) goes into `plan.md` first, dated, beside the line it changes. A new part needs its question, its bar, its number of runs, what it waits for and what it leaves; a new job, a card. Before it is started, write its section or card in `session-briefs.md`, and commit.
- **The plan names a heartbeat file or a shared board:** write the time to the first on every wake; read the second on your own timers.
- Keep `state.md` and the board right, and add to `log.md`, at every wake that changes something. If a tab changed, put the board online (section 6). Then commit them.

## 5. Checking a finished part

**Every part:** the commit exists, it holds only that part's files, the results are closed. Question run: also, nothing the part read has changed since the base commit.

**Also, when the user will rule on it or a later part rests on it, a fresh checker checks it:** one subagent (Opus, high), started here on any wake. Its brief names the part's section or card, its commit, the plan with its rulings, the checks of the parts it rests on, and this list:

1. Read the results whole, and what the part made, not only its report.
2. Count again from the raw records, with a script of your own.
3. Open at least three cases against their source, some at random and some that matter most.
4. For a check or a tool, plant a fault of your own. Prove your own script the same way.
5. Ask where the part's check got its facts. One that reads the same data as the thing it tests has the same faults.
6. Look for clashes with what the user has already ruled, this run's rulings included.
7. In the project, write only `checks/<part>.md`; a planted fault goes in a copy in scratch. In that file: what was opened, after opening it, and each fault with its place. Return 15 lines at most: passes or fails, the faults, the clashes, what wasn't checked.

**Then, here:** look up in the source each fault that would stop the part, and one thing the checker passed. Compare its clashes with what the user said in this chat. Log the verdict in two lines. A later check of a mend goes to the same checker.

**A part that fails** is marked so in `state.md`. Don't repair it. Nothing that rests on it starts; the next one that doesn't does. A failed commit stays until the user says to undo it.

**Before a merge** (a build run): the main folder has no uncommitted change to the files concerned, and the main branch has been brought into the part's branch and checked there. Show the user a summary by kind, anything dropped or weakened in full, and the undo. After the merge, run the project's checks on the result: parts that pass alone can clash.

**Archive a sub session once nothing is left for it or from it:** its results are closed and checked; what the user had to rule on is ruled, and put in or merged; no later part needs it; no message to or from it is unanswered; nothing of its runs in the background; and what the user typed there is on file (`scripts/typed_messages.py`). Log the archiving in one line. If one of these is open, or you can't tell, leave the session open and log what it waits for. Only sessions this run started, never one the user opened. If a fault turns up later, reopen it.

## 6. What the user reads and rules

- **The board** is right at any moment. It is a private claude.ai page that only the user can open, with a tab for each topic; `templates.md` has the tabs and how they are written. A ruling moves to Settled, and a correction gets its entry in Changes, in the pass they come. If a ruling rested on what was corrected, say so there; where that could change the choice, ask again under a new number.
- **One writer a tab.** Send a part each ruling that its tab still shows as open, and each correction. Once the part is closed or has stopped, its tab is yours, and the copy in `board/` counts: correct it by the verdict of section 5, or say under "Currently working on" that the part stopped and what is missing. A second part on the same topic takes the tab over. In a build run, copy each working part's tab into `board/` from the last commit that holds it, and no longer once the tab is yours.
- **To put it online:** `python -X utf8 <skill>/scripts/build_board.py <run>/board`, then publish `index.html` from that folder to the run's page with the session's tool for claude.ai artifacts (`publish_files` or its like), with the live version from `state.md` as `base_version`; write the new version there. Only the staging session does this.
  - The script stops at a fault in a working part's tab: tell the part. The old page stays online until it is mended.
  - Refused because another version is live: read that version, take into the tabs what they lack, and publish again on it.
  - No such tool: the board stays on this PC. Tell the user where `index.html` is, since it opens from the disk in any browser, and say so in `state.md`. Build it again when a tab changes.
  - Blocked, or refused for another reason: send `index.html` in the chat and say so. Note in `state.md` that the page is behind, and try again when a tab next changes.
- **A message to the user stands alone,** without the board or the app's next-step box: they may see neither.
- Each decision has the facts, the real options with what each costs, the recommended one first, and why. Say which session is waiting, if one is, and that the answer can be given here.
- A long list comes as a summary by kind, with examples, how sure we are, and the few that need a look.
- In a matter of taste the user picks blind, and that part's result is held back until they have. Show them what they are judging, in the chat.

## 7. Pace, stopping, size

- **Pace** is the plan's, or else the user's shared rules'. With neither: full speed to 60% of the five-hour bar, two subagents at a time in each session from there, nothing new from 80%, then a background timer that ends just after the reset. Read the bars before each go.
- **The user says stop:** write it in `state.md` first, so that a later wake sees it. Then tell every working or waiting session at once, and cancel this run's waiting jobs in any shared queue. What is running finishes and is committed.
- **The run goes quiet:** a session cut off by the usage limit can't restart itself. The user types "continue" here; read `state.md` and ask each unfinished session where it stands. Tell them so before they leave.
- **Before a night,** ask the user to check that the PC won't sleep.
- **The staging session has no size limit.** Over 400,000 tokens (`get_usage`, `context`), save `state.md` after every step and go on: the app compacts it. Ask for no fresh session on that ground.
- **A fresh staging session** only when the user wants one, or the same correction was needed twice: cancel this session's timers, and give them the opening message again, with "staging session <n+1>" at its end, and the model, effort and permission mode to open it on. That one takes over, by `mode-stage.md`. From then on this session starts, sends and logs nothing for the run; it passes each part's message on to the new one, or to the user while the new one's id is unknown.

## 8. `close <run>`

The steps are in `mode-close.md`.
