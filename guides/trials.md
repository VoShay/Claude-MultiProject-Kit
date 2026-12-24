# Running trials: overnight, in cycles, and on side branches

For a Claude session in any project that wants to try changes, keep the ones that work, and leave the user something they can rule on. It is drawn from one project, a set of analysis tools written in Python, mostly 2026-12-19 to 2026-12-21. It is called "the tools project" below. Its main program searches for the best configuration of each item on a long list and writes ten tables of results; a rebuild makes all ten.

**How to use it.** Read "Pick your pieces", then only the sections you need. Each section stands alone and ends with **Adapt it**: what to take whole, what to change, and what to leave.

**Running many trials at once?** [staged-runs.md](staged-runs.md) covers one session that starts, paces and checks several others. This guide covers the trials themselves.

**How it is ordered.** Part A is general and fits any project with something to compare. Part B is for code and timed runs. Part C is what that project's own record shows, and most of it won't carry over.

**What this guide is not.** It isn't a rule for any project. A project's own `CLAUDE.md` wins wherever the two differ.

Written 2026-12-21.

## Contents

- [Pick your pieces](#pick-your-pieces)
- [How the evidence is labelled](#how-the-evidence-is-labelled)
- **Part A. Any project**
  - Proving a change: [A1 A frozen reference](#a1-a-frozen-reference) · [A2 Two bars for keeping a change](#a2-two-bars-for-keeping-a-change) · [A3 Check the check](#a3-check-the-check)
  - The cycle: [A4 One idea, one entry, one verdict](#a4-one-idea-one-entry-one-verdict) · [A5 The cheapest test first](#a5-the-cheapest-test-first) · [A6 The idea ladder](#a6-the-idea-ladder)
  - Side branches: [A7 A separate copy](#a7-a-separate-copy) · [A8 Off by default](#a8-off-by-default) · [A9 Bringing it into main](#a9-bringing-it-into-main)
  - Unattended runs: [A10 Limits written first](#a10-limits-written-first) · [A11 Start, restart and stop](#a11-start-restart-and-stop) · [A12 A brief that is always current](#a12-a-brief-that-is-always-current)
  - People and agents: [A13 What the user rules on](#a13-what-the-user-rules-on) · [A14 Subagents as testers](#a14-subagents-as-testers)
- **Part B. Code and timed runs**
  - [B1 Fair timings](#b1-fair-timings) · [B2 A run log for estimates](#b2-a-run-log-for-estimates) · [B3 A fixed overnight batch](#b3-a-fixed-overnight-batch) · [B4 Fast for the bulk, full for the exceptions](#b4-fast-for-the-bulk-full-for-the-exceptions) · [B5 Identical results](#b5-identical-results) · [B6 A fast path beside the plain one](#b6-a-fast-path-beside-the-plain-one)
- **Part C. What one project's record shows**
  - [C2 What worked and what didn't on one search program](#c2-what-worked-and-what-didnt-on-one-search-program) · [C3 The user's rulings](#c3-the-users-rulings) · [C4 Files to borrow from](#c4-files-to-borrow-from) · [C5 What is still unproven](#c5-what-is-still-unproven)
- [Use it in a project](#use-it-in-a-project)
- [Sources](#sources)

## Pick your pieces

These kinds of work need different amounts of machinery.

| You want to | It is | Take |
|---|---|---|
| Choose between two or three ways to do one thing | A bite-size trial, inside a normal session | A1, A2, A5 |
| Work through many ideas, one after another | Cyclic work | The above, plus A4, A6, A12 |
| Try something too big or risky for the working copy | A side branch | A1, A7, A8, A9 |
| Let it run while nobody is watching | An open-ended night | Everything in Part A |
| Run a known list of long jobs in order | A fixed batch. No judgment is needed, so no cycle is either | B3, and A10's first two lines |
| Answer several separate questions, each big enough for a session of its own | A staged run | [staged-runs.md](staged-runs.md), with A2, A3, A10, A12 and A14 |
| Work through a list of jobs the user has already approved, each in its own session | A queue of ruled jobs | [staged-runs.md](staged-runs.md#a-queue-of-ruled-jobs) |

**Signs you went too far:** the set-up takes longer than the trials, nobody reads the brief, or trials go on after the results have stopped changing any decision.

**Signs you need more:** you can't say what a change was compared with, two trials ran on top of each other, or an idea is being tried a second time because nobody wrote down the first.

## How the evidence is labelled

- **Measured:** timed or counted on the PC where the work was done, with the figure in the source file.
- **Seen here:** it happened in the tools project. One case is an observation, not a pattern.
- **Ruled:** the user decided it. It shows a preference, not that it works better.
- **Judgment:** our reading. In this file, all advice about projects that aren't code is judgment, except where [C5](#c5-what-is-still-unproven) says that it has since been tried.

Codes such as [R T21] name the record behind a line: the file, then the heading or test number in it. See [Sources](#sources).

---

# Part A. Any project

## Proving a change

### A1 A frozen reference

**Covers:** the one set of results every trial is compared with.

**Why it matters:** If each trial is compared with the one before it, small losses add up and no single comparison shows them.

**Typical use:**

- Before the first trial, save the exact output of today's version on a fixed set of cases. Note the version it came from.
- Compare every trial with that, never with the previous trial.
- Don't rewrite it during the run. When the rules that produce the results change, retire it and make a new one with a new name.
- Choose cases that stand for each kind of real job, and write down which job each one stands for.

**Seen here:** when the scoring rules changed, the old reference was retired for judging results, and the next run's first cycle did nothing but build a new one. [R R1]

**Costs:** making it, and storing it. The full reference for ten tables took 21 minutes to build (**Measured**). [R R1]

**Skip it when:** you can see at a glance whether the result is right.

**Adapt it:** take the rule whole. What counts as a reference changes: for scripts it is saved output; for a prompt or a skill, a few inputs with outputs the user has already approved; for a document process, a finished example the user was happy with.

### A2 Two bars for keeping a change

**Covers:** deciding, before the trial, what "kept" means.

**Why it matters:** "Better" gets argued after the fact. A bar set first gives a yes or a no.

**Typical use:** sort each idea into one of two kinds before testing it.

| Kind | Passes when | The tools project's figures |
|---|---|---|
| **Same result, less cost** | Every result is identical to the reference, and the saving is bigger than the noise | At least 3% faster, and faster in both of two back-to-back pairs |
| **A trade:** some quality for a large saving | The loss stays under a limit the user set, and the saving is large enough to be worth having | At most 1% of the cases that matter noticeably worse, the top 10 stays within the top 15, and at least 10% is saved |

A fault fix is neither. It is meant to change results, so it is judged by explaining what moved.

- Set a floor on the saving as well as a ceiling on the loss. Without one, a run collects many small losses for nothing.
- Measure all the trade ideas alone first, then keep the best ones. Otherwise the first to arrive uses up the allowance. [P §3]

**Seen here:** the first night kept 14 speed changes, all with identical results, one fault fix, and none of the trades. The tables still took half the time. [B "Kept, in order"; R V2]

**Costs:** the user has to set the limit, and may have to set it again once real results show what the first wording allows ([C3](#c3-the-users-rulings)).

**Skip it when:** there is only one reasonable way to do the thing.

**Adapt it:** take the two kinds and the idea of a floor. Set your own figures. For writing or teaching material, "identical" might mean the same facts, rules and page count, and a trade might be "one page shorter, with no required item lost."

### A3 Check the check

**Covers:** making sure the comparison can see the failure you are worried about.

**Why it matters:** A blind check passes everything, and looks the same as good news.

**Seen here,** four different blind spots:

| The check | What it couldn't see |
|---|---|
| Average loss over the top 25 results | A trial passed with zero loss while ranks 26 to 60 lost 1.4% on average, and one lost 6.9%. [R T14] |
| Benchmark cases drawn from about half of the ten tables | A trial passed there, then lost up to 13% on tables the cases left out. [R T21] |
| A reference made with the same shortcut as the thing tested | Every top 100 was missing 9 to 32 entries, and so was the reference. It took a wider search to find out. [R T34] |
| Comparing only the final results | A fault planted on purpose changed 9,547 of 12,298 inner scores, and the final rows didn't move. [R N10] |

**Typical use:**

- **Plant a fault** and confirm that the check reports it. Do this once for each new check.
- Ask what the check leaves out: which cases, which ranks, which steps in between.
- **Follow the recovery steps yourself,** word for word, from the place where they'll be used. A report of a failure can be right and its instructions wrong. A reader of this kit stopped a run halfway after more than a thousand passing tests: the command in the report started a new run, because one value read differently in a terminal than in the background service that had made the report.
- Now and then, test the reference itself against something slower and more thorough.
- When a trial passes by the letter and you still doubt it, don't keep it. Give it to the user with the reason.

**Costs:** a few minutes to plant a fault. A more thorough reference can be the longest run of all.

**Skip it when:** never for a check that will decide things unattended.

**Adapt it:** take it whole. For a review checklist or a reviewing agent, planting a fault means handing it a draft with a known mistake and seeing whether it is caught.

## The cycle

### A4 One idea, one entry, one verdict

**Covers:** what gets written down for each trial.

**Why it matters:** The record is what lets a run stop anywhere, be picked up by another session, and not repeat itself.

**Typical use:** the cycle, in order:

1. **Plan.** Pick the next idea. Write its entry before testing: what changes, how it will be measured, which bar applies, and the gain you expect.
2. **Test.** Run the old version and the new one.
3. **Check** the report against the raw output and the actual change.
4. **Record** the numbers and one verdict: kept, rejected, or needs the user.
5. **Keep or undo.** A kept change gets its own commit with the trial's number in the message. A rejected one is undone, and a copy of the change is saved.
6. **Look something up** if the result asks a question the files can't answer.
7. **Go back to 1.** Add any new ideas the result suggested.

Rejected trials get a full entry with the reason. They are what stops the next session from trying the same thing.

**Seen here:** the entry for a small fault fix said plainly that the full command had not been run after the fix. The fix was kept anyway. The next morning the same command failed again, on a second fault behind the first. [R T03; N] **Run the command that failed, not only the line you fixed.**

**Costs:** a few minutes a trial. The results file grew to about 87 KB in three days, so the brief (A12) is what people read, and the results file is for looking things up.

**Skip it when:** there are only two or three variants. A few lines in the item's own notes will do.

**Adapt it:** take the order and the verdict words. One entry can cover a small group of related tweaks if each was also checked alone. Template: [results](../templates/trials/results.template.md).

### A5 The cheapest test first

**Covers:** finding out that an idea is bad before building it.

**Typical use,** cheapest first. Stop at the first level that settles the question:

1. **On paper,** from results already saved. **Seen here:** a rule suggested by a pattern in the data was tested on saved tables alone. It beat a simpler choice on only one table of ten, so it was never built. [R P1]
2. **The best case.** Ask what the idea would give if it worked perfectly. **Seen here:** one approach needed 95% of cases to match. With the suspected cause removed altogether, only 54% did, so tuning that cause could never have been enough. [G "Step 1"]
3. **With what already exists.** **Seen here:** a new middle step was imitated with existing switches first, and written only after that looked promising. [R T36, T37]
4. **On a small sample,** chosen to include awkward cases as well as typical ones.
5. **On everything.** Only this level can lead to "kept."

**Costs:** a small sample can mislead both ways. One trial saved 11% on the sample and 1.7% on the whole. [R T15, T30]

**Skip it when:** the full test takes less time than setting up a small one.

**Adapt it:** take it whole. Levels 1 and 2 work for any decision, not only for code.

### A6 The idea ladder

**Covers:** where ideas wait, and in what order they are tried.

**Typical use:** one file, ordered from small and safe to large and risky.

- **Rung 0 is measuring.** Find out where the time, or the trouble, is before changing anything.
- Mark each idea as same-result or trade (A2).
- Strike an idea when it is settled, with the trial's number.
- Keep a separate list of what was tried before and why it failed, and read it before each rung. For an idea that failed, say what would reopen it.

**Seen here:** measuring first showed that two small checking tools spent nearly half their time loading a spreadsheet package they didn't need. Putting that off made them about 30% faster. [R T01, T02] Read the code as well as the measurement: another idea was to add a fix the function already had. [R T04] Several ideas rejected under one rule were worth another look when the user changed the rule, and the saved results let them be scored again without a rerun. [B "Next experiment"]

**Costs:** little. Mostly the discipline to add ideas to the list and not chase them at once.

**Skip it when:** there are fewer than about five ideas.

**Adapt it:** take the ordering and rung 0. Template: [ideas](../templates/trials/ideas.template.md).

## Side branches

### A7 A separate copy

**Covers:** trying changes where they can't disturb the working version.

**Typical use:**

- Use a git worktree: a second folder on its own branch, so the main folder stays usable the whole time.
- Give it its own copy of any data the work writes to. A shared link is safe only for data that nothing there writes.
- State it as a rule: never edit, run in, or commit to the main folder from the trial.
- Install extra packages in a scratch environment, not in the one the real tools use.
- For a bigger gamble, branch again from the trial branch, so it can fail without taking the smaller wins with it.
- The user merges, or says to.

**Seen here:** the main folder stayed usable throughout, and other sessions committed there during and between the runs. The merges into main that followed all happened at the user's word. [R; git log]

**Costs:** disk space, and copies that go out of date. Refresh the data copy at the start of each run. A scratch folder can also be cleared, so anything worth keeping belongs in the repository.

**Skip it when:** the change is one file and easy to undo.

**Adapt it:** without git, copy the folder and date it. The part to keep is that the trial never writes to the original.

### A8 Off by default

**Covers:** building a change so that it does nothing until someone turns it on.

**Typical use:**

- Put the new behaviour behind a switch.
- Prove that with the switch off, the output is exactly what it was before.
- Commit it switched off. The user can rule on it later with the numbers in hand, and there is no rush to merge or throw it away.
- When the user says yes, the switch becomes a setting in the project's settings file, with the ruling and its date.

**Seen here:** a change that made results better but slower was built this way, measured on all ten tables, and left for the user. After a ruling that evening it became the default on the branch. The user confirmed the final settings the next morning, and only then was it merged. [R T37 to T41, S2; B "Ruled"]

**Costs:** each switch is another path to keep working. Remove those that lost.

**Skip it when:** results are identical and nothing needs deciding.

**Adapt it:** for a document or a skill, the same idea is a draft beside the live file with a note of what it would change. The live file isn't touched until the user says so.

### A9 Bringing it into main

**Covers:** the step from "passed on the branch" to "in use."

**Typical use:**

1. Confirm that the run has stopped and its folder is clean.
2. List what main has that the branch doesn't.
3. Sort what passed: same-result changes, trades the user approved, changes that need something installed, and changes still waiting on a ruling. The last two stay behind.
4. Merge, then run the project's normal checks on main. Passing on the branch doesn't cover the combination.
5. Rebuild whatever is made from the changed parts.
6. Bring the brief up to date with what is now on main.

**Test the group as well as the pieces.** Changes that pass alone can still clash. The second set of changes was run together on every table before it was called ready. [R T49] On the first night that run came before the last two changes, which were then checked on only some of the tables. [R V2, T25, V3]

**Seen here:** on the last day the compiled core (the inner loop as compiled code, [B6](#b6-a-fast-path-beside-the-plain-one)) reached main in four merges. The first three each followed a check of every row in all ten tables, the last one a check on samples plus the regular checks. [git log; R N4 to N13] Small merges like these are easier to check and to undo (**Judgment**).

**Costs:** a rebuild and a set of checks for each merge.

**Skip it when:** nothing passed. Record that and leave main alone.

**Adapt it:** the sorting in step 3 is the part to keep.

## Unattended runs

### A10 Limits written first

**Covers:** what the session may and may not do while nobody is there to ask.

**Typical use:** write these in the plan, and have the user read it before the run starts:

- the longest a single run may take, and what to do with one that has no estimate (skip it)
- what is read-only
- files that need the user's word, such as `CLAUDE.md`, skills, and settings the user has ruled on
- things never to do, such as sending, publishing, deleting, or changing system settings
- where installs may go
- what to do when an idea needs something forbidden: write it up for the user and move on

**Repeat the limits in every subagent's brief.** A subagent doesn't see the plan unless it is told to read it.

**Costs:** the first plan took at least 50 minutes, not counting its benchmark script (**Seen here**, commits from 22:08 to 22:57).

**Skip it when:** the user is present and answering.

**Adapt it:** write your own list. Template: [trial plan](../templates/trials/trial-plan.template.md).

### A11 Start, restart and stop

**Covers:** the three moments when nobody is there.

**Typical use:**

- **Start when it is quiet.** A small script waits until the PC has been idle for five minutes in a row, then exits. **Seen here:** armed at 12:47, it reset twice when other work ran and let the run begin at 13:22. [E `wait-quiet.ps1`]
- **Leave a heartbeat.** At the start of every cycle, write the time to a small file.
- **Schedule a restart** in case the session hits its usage limit. The restart first asks "is it still running?" A recent heartbeat or a live process means yes, and it stops at once. Otherwise it saves and undoes any half-finished change, records the trial as interrupted, and carries on. **Seen here:** the restart fired at 01:22, found a heartbeat 50 seconds old, and stopped, as it should. [E] A second one, on the night of 12-21, did the same.
- **Say when it ends.** Either a time ("no new cycle after 04:00; one already begun may finish") or "until I say stop." Both were set here. The user replaced the first with the second before it was reached.

**Costs:** three small pieces to set up. **The restart's second half has never been needed,** so taking over a half-finished trial is untested.

**Skip it when:** you will be there, or the run is under an hour.

**Adapt it:** heartbeat age must be longer than your longest step. Here the longest run allowed was 15 minutes and the limit was 45. Template: [resume task](../templates/trials/resume-task.template.md). It needs a scheduled task, which the user should approve, and which should be switched off afterwards.

### A12 A brief that is always current

**Covers:** the one page the user reads.

**Typical use:** bring it up to date at the end of every cycle, not at the end of the night. Then it is right whenever the run stops. In order:

1. The finding that matters most, in plain words.
2. What waits on the user, each with its cost and a recommendation.
3. What was kept, with the gain.
4. What was rejected, one line each, with the reason.
5. The best ideas not yet tried.

**Seen here:** the brief was first planned for 04:00. When the user dropped the stop time, it became a page kept current after each cycle. [P §6]

**Costs:** a few minutes a cycle. It grows, so rewrite it for each run. Ours didn't get rewritten, and it now holds three runs and the compiled core, newest first, with older sections that no longer apply. A new reader has to work out which parts are live.

**Skip it when:** the whole trial fits in a chat reply.

**Adapt it:** take the order whole. Template: [brief](../templates/trials/brief.template.md).

## People and agents

### A13 What the user rules on

**Covers:** which results the session may act on alone.

**Typical use:**

| The session decides | The user decides |
|---|---|
| Keeping a same-result change on the branch | Any limit on lost quality, and any change to it |
| Rejecting a trial that misses its bar | A trial that passes the letter of the rule but looks wrong |
| The order of the ideas | Turning a switch on for real, merging, installing |
| Which tests to run, inside the limits | What the results are *for*, when a trial raises that question |

- Bring each ruling with its numbers, the cost of each choice, and a recommendation.
- Record it in the user's words with the date, in the project's decisions log or in a record beside the file it governs (`<file>-history.md`). The file itself gets the rule and its reason.
- A departure from a ruling, even a sensible one, is listed for the user to confirm.

**Seen here:** a trial meant to fix an oversight put heavy, slow items at the top of a table meant for fast ones. It worked as written. Whether those items *belonged* there was a question about the purpose of the table, so it went to the user. [R T33]

**Costs:** the run may pass over its most interesting results until the user is back.

**Skip it when:** never for unattended work.

**Adapt it:** take the table whole and edit the rows.

### A14 Subagents as testers

**Covers:** having one agent plan and judge while another carries out the trial.

**Why it matters:** the main session's window stays small over a long night, and the one that checks isn't the one that made the change.

**Typical use:**

- One trial for each subagent, on a filled-in brief: the change, the exact commands, what not to touch, and the form of the report.
- Ask for anything that failed or was skipped, and why.
- The subagent doesn't commit. The main session reads the change and the raw output, then decides.
- One heavy job at a time, whoever runs it.
- **A blind test needs a clean start.** Run `claude -p --safe-mode --strict-mcp-config --setting-sources ""` in a folder of its own. It starts without `CLAUDE.md`, memory, skills, hooks or connectors, and its file tools can't leave that folder. It is still told the account's email address and the folder's name, so the name must not give the test away.
- **Give the full model name,** such as `claude-sonnet-5-6`. The short name can lead to different versions within one test.
- **Two equal versions rarely score the same.** Before you believe a small lead, run each version more than once and look at how far two runs of the same version differ.

**Seen here:** a report can overturn the plan. In one trial the idea's own premise turned out to be wrong. [R T04] When the user paused another part-way, the work was committed as unfinished and marked "not yet checked", and its changes were read before anything was built on them. [R S2]

Three cases from another project's trials, December 2026, with Claude Code 2.1.354. In the clean start one run tried an answer key, a rules file and a parent folder, and was refused three times. The short name `sonnet` gave two runs Sonnet 5.5 and two runs started 44 seconds later 5.6. Two conversions of one text by the same skill differed by up to 15 points of 100. By calculation, with one run a version on 12 files with four faults each, two equal versions differ by 10 points or more in about a quarter of cases.

**Costs:** each subagent starts from nothing and has to read the rules first. Five quick tweaks here were tested directly instead. [R T06 to T10]

**Skip it when:** the trial is a few steps.

**Adapt it:** see the guide to setting up a project, section 5.1 ([project-setup.md](project-setup.md#51-subagents)), for subagents in general. Template: [test brief](../templates/trials/test-brief.template.md).

---

# Part B. Code and timed runs

## B1 Fair timings

**Covers:** knowing that a time difference is real.

**Typical use:**

- Time the old version and the new one back to back, twice: old, new, old, new. Believe it only if the new one wins both times.
- Run one heavy job at a time, and check that the machine is quiet first. If the old version is more than 10% off its usual time, the machine isn't quiet.
- **Watch for caches.** A second run may read the first one's saved answer. **Seen here:** a 17-second result was the cache, not a gain. [R N12, N13]
- **Watch the display.** **Measured:** with the display probably off and nobody at the PC, Windows ran the same job at half speed: 103 and 108 seconds against 55. A process can opt itself out, with no Windows setting changed. [T "Item 15", 15e] It was the largest gain of that day's speed trials, and it matters most overnight.
- If several sessions share the PC, use a shared queue for heavy jobs. The one used here flags a timed test so that other sessions hold their heavy work, puts heavy jobs from every session in one line, and can wait for a quiet PC before a timed one. It isn't part of this guide: you need one of your own. [X]

**A side lane.** Small trials can be pinned to a few processor cores while other work goes on. It slowed the main lane by 8.5% (**Measured**), so timings that decide anything still ran alone. [R T05]

**Costs:** four runs where one would do.

**Skip it when:** the gain is so large that noise can't explain it.

**Adapt it:** take the old-new-old-new order whole. The Windows opt-out is a short function in the tools project's own benchmark script, which isn't included here.

## B2 A run log for estimates

**Covers:** saying how long something will take, from evidence.

**Typical use:** each long tool adds a line when it ends: what ran, how big it was, how long it took, the code version, and how busy the machine was. Estimates come from that log, with the range seen. With no evidence, say so.

**Seen here:** a rebuild step was estimated at 11 to 15 minutes from older runs and one small test, and took 32. The estimate had left out a whole phase of the work. A later step was estimated from a run on 30 items for one table, and the real job was larger in both ways. [T "Step 11's rebuild, run"] **Don't scale up from one small case.**

**Ruled:** known to take under a minute, run it. One to five minutes, say so and run it. Over five, or no evidence, ask first. Being off by about 25% either way is fine.

**Costs:** a small module in each tool, and a log to look after.

**Skip it when:** nothing runs over a minute.

**Adapt it:** the tools project's run log is a script close to general, but it names that project's tools and folders, so it isn't included here. [L]

## B3 A fixed overnight batch

**Covers:** a list of known long jobs, run in order by a script with no judgment involved.

**Typical use:**

- Give each step its own output file, and one shared log with one line a step: when, how long, and whether it failed.
- Refuse to start when the inputs are out of date.
- When a step fails, skip the steps that need it and run the rest.
- Let it be restarted from any step.
- Let it list its steps without running them, and make it reject options it doesn't know.

**Seen here:**

- A wrong "is everything ready?" check skipped four steps whose inputs were ready. Restarting from step 2 saved repeating the first 32 minutes. [N]
- The script had no help option, and an unknown option started the full run. It now has both a help option and a list of its steps. [N]
- A step that failed after 0 seconds sat in the log as `exit [1]`. The last step normally ends the same way, because it reports expected differences. **Give "failed" and "finished with something to read" different codes.** Since 2026-12-22 the tools project's script does: 0 clean, 10 something to read, anything else broken. [N]

**Costs:** one script. It goes stale when a step changes.

**Skip it when:** there are one or two jobs. Start them by hand.

**Adapt it:** the shape fits any batch. The list of steps, the list of what each step needs and the readiness check are your own.

## B4 Fast for the bulk, full for the exceptions

**Covers:** taking a shortcut on a big job without losing the cases it gets wrong.

**Typical use:**

1. Run the job both ways once, in full and with the shortcut.
2. List every case the shortcut gets noticeably wrong.
3. If the list is short enough, adopt the shortcut and save the list. From then on, listed cases always get the full treatment.
4. Rebuild the list when the data or the settings change.

**Seen here:** one item lost 12% under a shortcut that suited the rest. Listed, it got its full score back in ordinary runs, and the shortcut stayed on for everything else. [R T29]

**A related pattern:** a quick pass over everything, a middling pass over the likely ones, and a full pass over the best. The danger is the first cut. Here the quick pass was a poor guide to who belonged at the top, and the middling pass fixed most of that. [R T34 to T38]

**Costs:** one full run to make the list, and another whenever it goes out of date.

**Skip it when:** the full job is already quick.

**Adapt it:** it carries over to any bulk job with a cheap and a careful method, such as checking many documents (**Judgment**). In the tools project, a small script builds the list.

## B5 Identical results

**Covers:** what quietly breaks "the same answer" in Python.

- **Random draws.** If all parts of a search share one stream of random numbers, skipping any part changes everything after it. Give each part its own seed from the start if you may ever want to skip some. [K; T, 14a]
- **Adding decimals.** Python's `sum()` corrects for rounding since version 3.12, and a running total doesn't. Swapping one for the other changed the last digit in 47 rows. [R T25]
- **The Python version.** 3.15's `sum()` differs from 3.12's for some mixes of whole numbers and decimals. Note the version beside the reference. [R N1]
- **Sets.** Looping over a set can give a different order each run. Sort before printing. [R T29]

Decide early whether a different *route* to an equally good answer counts as a difference. **Ruled:** here it doesn't. Rows were sorted into same answer, tie, and really different, and only the last counted. [E `outcome.py`]

**Adapt it:** use this as a checklist when results move and nothing should have moved.

## B6 A fast path beside the plain one

**Covers:** replacing slow Python with compiled code safely.

**Typical use:**

- Keep the plain version working, and use the fast one only when its package is installed. One switch turns it off.
- Build it in stages with a stop point: "under 10% gained after stage one, stop."
- Add a **check mode** that works out every value both ways and counts the differences. Comparing final results isn't enough (A3).
- Put a small both-ways comparison in the regular checks, so the two can't drift apart later.
- Load the package only when it's needed. Loading it everywhere made the small tools 0.6 seconds slower. [R N5]

**Measured:** a rebuild of ten tables went from 25 min 32 s to 3 min 53 s with every row equal, and about 11 million inner scores checked both ways had no differences. [R N10, N11] It took eleven numbered steps over one day.

**Do this last.** Small code changes had already halved the time, and further ones had stopped helping. That is what justified the bigger step. [R T27]

**Costs:** two versions to maintain, and a package to install, which is the user's call.

**Adapt it:** pick a compiler that suits your machine. The tools project used numba, because its PC has no C compiler. [C]

---

# Part C. What one project's record shows

*From here on it is specific. Read it to see how the pieces fitted together, or if you are working on a search program of your own. The numbering starts at C2.*

## C2 What worked and what didn't on one search program

**Worked** (identical results unless noted):

| Idea | Gain | Source |
|---|---|---|
| Fix one slow database query | Start-up 29.5 s to 0.5 s | [O] |
| Do the cheapest rejection test first | 22% on one small sample; its follow-ups 28% and 40% on two cases | [R T10 to T13] |
| Remember repeated calculations, with small keys | 7 to 14% | [T item 6] |
| Longest jobs first, so no worker finishes late | 8% on runs with uneven jobs | [T 15a] |
| Opt out of Windows slowing background work | 2 times, with nobody at the PC | [T 15e] |
| Python 3.15 in place of 3.12 | 6 to 9% | [R T28] |
| Cutting parts of the search one table at a time, each checked on its whole table (*a trade; the user kept one table's cut that was over the limit, with its bad cases listed*) | 10 to 35%, by table and cut | [R R1, T21, T30, T41, T48] |
| Compile the inner loop with numba | About 6.5 times on a rebuild, in stages | [R N0 to N11] |
| A middle pass to choose who gets the full search (*better results, more time*) | All of the true top 50 on the three tables with the deepest reference; one other table had 47 of 50 against a shallower one | [R T36 to T40] |

**Didn't:**

| Idea | Why | Source |
|---|---|---|
| PyPy, a faster Python | Each worker has to warm up again: 46% slower on a whole table | [T 15g] |
| Python 3.14, and 3.15's own compiler switch | 6 to 8% slower, and about twice as slow | [R T28] |
| Cutting the search limits | Every cut that saved enough lost too much | [R T14, T31, T32] |
| Stopping early when tries agree | 11% on one case, 1.7% overall, and it lost a first place | [R T15, T30] |
| Proving that a branch can't win, then skipping it | A tight bound was wrong, and a safe one skipped nothing | [K] |
| Two passes: choose one kind of part first, then the rest | Far from the tolerance in every test | [G] |
| A rule from a pattern in the data | Better than simply taking more candidates on only one table of ten | [R P1] |
| More worker processes | 24 on 28 threads stayed best | [R T22] |
| Tidying already-tidy code | No gain, or slower | [R T17, T27] |

**The pattern:** saving wasted work paid off again and again. Cutting the search itself mostly failed, and the cuts that survived were set one table at a time.

## C3 The user's rulings

How the limit on lost quality changed as results came in. It is a fair picture of how a first limit gets refined.

| Date | The ruling | What prompted it |
|---|---|---|
| Before | A speed change must give identical results | |
| 12-19 | Up to 1% average loss in total against a frozen reference, each new change using at most half of what is left | Ideas kept failing the "identical" rule, and the user wanted large gains to be possible |
| 12-20 | **The 1% is a share of the items, not an average.** At most 1% may come out more than 2% worse, each one listed by name | The user corrected our first reading. Save time on the big runs, and be thorough on the few items that get used |
| 12-20, later | Only the top half of each table counts | No reason recorded |

Also ruled: a different route to an equal answer isn't a difference; a small loss is acceptable only for a large gain. [P §3, §6; T "What the user has settled"]

**For another project:** ask for the limit as a share of bad cases, each one named, and not as an average. That is where this one ended up.

## C4 Files to borrow from

| File | What it is | How much carries over |
|---|---|---|
| [examples/wait-quiet.ps1](examples/wait-quiet.ps1) | Waits for a quiet PC, then exits | Most: change the process names and the paths |
| [examples/confirm.sh](examples/confirm.sh) | Old, new, old, new, by stashing the change in git | The idea; it calls a benchmark script, and you need one of your own |
| [examples/outcome.py](examples/outcome.py) | Sorts differing rows into same, tie and different | The idea; put in the field names of your own results |

The three files are copies made on 2026-12-21. The project's own names and paths have been replaced by places to fill in, and they won't run elsewhere until those are filled. `confirm.sh` was mended on 2026-12-23, after a reader's report; the other two are kept as they ran.

## C5 What is still unproven

- **Teaching material.** The advice about it is reasoning, not experience.
- **Documents and prompts have had one run,** trials in a game-reference library on 2026-12-21 and 22 ([staged-runs.md](staged-runs.md) calls it the library project). What it showed about Part A:
  - **Carried over as written:** a frozen base version (A1), a bar set beforehand (A2), one entry a trial (A4), limits repeated in every brief (A10), and the planted fault (A3), which most of the checking subagents were given.
  - **"Identical to the reference" was no use.** Two good drafts of one thing never match. What worked in its place was a count of faults by a judge that didn't know which version it had, and a blind pick by the user.
  - **A test can be too easy.** Forty planted faults could not separate three settings of one model, since each caught 34 or more.
  - **With three drafts of each version,** only large differences show. The drafts of one version differed from each other as much as the versions did.
  - **The most useful results lay outside the bars.** The bars mostly said "change nothing". The gains were the real errors found on the way, and the user's remarks on seeing the samples. Leave room in the plan to record what a trial turns up that it wasn't looking for.
- **Picking up an interrupted trial.** The restart has only ever found the first session alive.
- **The cost in tokens.** Not recorded. Decide what a night is worth to you before starting one.
- **The benchmark script and the shared CPU flag.** The tools project's benchmark script waits for a quiet machine, but as of 2026-12-21 it doesn't itself set the flag that tells other sessions to hold their heavy work ([B1](#b1-fair-timings)).

---

# Use it in a project

To see whether any of it fits, the user can paste this in a session opened in the project's folder, with the path to this file filled in:

```
Read "Pick your pieces" in <path to guides/trials.md>. Tell me which pieces would help this project, which you would change and how, and which to leave out. Change nothing yet.
```

To set up a run:

1. Pick the kind of work in "Pick your pieces". Most trials need only two or three pieces.
2. Copy the templates you need from `../templates/trials/` into one folder in the project, and drop `.template` from the names.
3. Fill in the trial plan with the user. The limits and the bar for "kept" are theirs to set.
4. Make the reference before the first trial, and plant a fault to prove that the check works (A1 and A3).
5. For a run with nobody there, show the user the finished plan before it starts.

For several separate questions at once, follow "Set one up" in [staged-runs.md](staged-runs.md#set-one-up) instead.

**Smallest useful version:** a saved reference, a bar set beforehand, and one written line for each thing tried.

## How far to trust it

Almost all the evidence in this guide is from one code project over about three days. The staging page rests on four runs in December 2026: a full one on documents and skills, a queue of two jobs and one of seven, and a night of code trials. This guide labels what was measured, what was seen once, and what is only judgment. In the staging page, anything without a label is judgment. Nothing here has been tried on teaching material yet. If a project tries it, add what happened to [C5](#c5-what-is-still-unproven), or to "Still unproven" in the staging page.

## Keeping it current

The tools project's records are the home of their own facts, and this guide points to them by code. Trials there may continue, so what is said here, [C5](#c5-what-is-still-unproven) included, may not be the latest. The staging page rests on the library project's records in the same way. Written 2026-12-21; staging added 2026-12-22.

---

# Sources

Codes in brackets name the record behind a line. The list of records is private to the owner of this copy.
