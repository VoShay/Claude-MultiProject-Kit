# What changed

The number is the `version` in `plugin/.claude-plugin/plugin.json`.

## 0.11.0

- **`/core:staged-run` has a run board.** A private claude.ai page with a tab for each topic takes the place of the single page `brief.md`. The first tab, the Decision Board, opens with what waits for you; what you have ruled moves to the tab Settled. Each session writes its own tab as a text file. A script joins the tabs, and stops at a fault with the file and the line. A queue of small jobs needs two tabs. Where Claude has no tool to publish a page, it stays a file on your computer. Boards were built from three finished runs. Since then two runs, both in one project of ours, have gone from start to close with their boards online. Close a run that is still open before you update: the new pages look for a board that it doesn't have.
- **In the desktop app's sidebar** the staging session is titled "STAGING", with its number and the run's name, and pinned. The sessions it starts are filed under "Run parts".
- **`/core:make-plan` asks less.** The files that govern the work are a list for you to correct, no question. How the work is checked, cut into stages and recorded is Claude's pick, shown before the plan is written; order, trials and who does what come as one list to correct. Neither has been tested, and the second is on trial here until January 31, 2027.
- **`/core:audit-instructions`** now says rightly what its quote checker reads. The checker changed in 0.10.2, which this list didn't fully say: it also reads findings written on one line, takes new wording out of the count, and prints `NOT CHECKED` when it could read no quote.
- **The templates** have two new rules and a new form for the agenda. Where files are kept is Claude's choice when no file settles it. Claude tells you when a part of a task suits more freedom, because a program can check the result, and asks once. The agenda has two parts: what you can do or decide now, which you rank, and what waits for a moment. None of the three has been tested.

## 0.10.3

- **`/core:execute-plan`:** while a checkpoint is open, the `Next step` line says that it waits for your word to go on. In a small trial (one invented item, one run) the next session waited rightly, but only because the session before it had added such words by itself. The new wording hasn't been run.
- **The rules template** has a rule for getting stuck: after three attempts that leave the same failure unchanged, Claude stops and tells you what it tried.
- **The trials guide** has a lesson on recovery steps: follow them yourself, word for word, from the place where they'll be used.

Both the rule and the lesson come from a reader of the kit.

## 0.10.2

- **A later review round works out every answer key again,** and checks every fact that a plan assumes. Until now it looked only at what had changed in the item's own folder, so a key could pass although its worksheet had changed. A reader of the kit found this. In a small trial (one invented item, three runs for each text) the old text caught the wrong key once, the new one all three times.
- **Before anything is installed,** the keys are worked out once more and each draft is compared with the file it would replace. Not tested in this form.
- **A plan can leave a point to Claude,** within limits you set. Every such choice is listed in the report.
- **Smaller things in the planning skills:** the end report names a serious finding that was graded lower and says how many serious fixes no reviewer has read. The summary of the interview lists what was assumed. The plan's reviewer also looks for parts nobody asked for.
- **`/core:audit-instructions`** also looks at what past runs of a skill have left behind.
- **`/core:staged-run`:** a fresh helper checks each finished part. Where the run stands is kept on one screen, which the staging session reads again after its conversation has been summarized; it has no size limit any more. Not yet tried in a whole run.
- **Scripts,** four of the faults reported by the same reader, who ran them on Linux: `typed_messages.py` stopped at a damaged line and now names it; `audit_runs.py` didn't know Linux paths; `check_quotes.py` ended with 0 though a quote was missing; the example `confirm.sh` went on after a failed benchmark. The mended versions have been run on Windows only.

## 0.10.1

- **`/core:staged-run`:** a staging session that takes over first asks the old one what it has in hand. In a run across several projects, each session follows the `CLAUDE.md` of the project it changes.
- **The trials guide** has three lessons on testing with agents: a clean start for a blind test, the full model name, and how far two equal versions can differ.
- `/core:convert-to-rules` is unchanged. Its text, mended after its first test, was tested again on four texts and kept about as much as before (72% of the points against 73%).

## 0.10.0

- **New: `/core:convert-to-rules`.** It turns a report, notes or a run of corrections into proposed rules. In its test it kept more of what a text says than a plain request did; agents that then worked by the rules did about equally well with both. Its text was mended after the test and not tested again.
- **`/core:audit-instructions`** can also draft a lighter version of a long skill or instruction file, and is made to drop no rule: compare the two before you use it. It lists path patterns in rules files that match nothing, and proposes to move history out of the rules.
- **`/core:make-plan` and `/core:staged-run`** open with what they must never do, and keep the rest on pages that are read when they are needed.
- **New page:** [the system on one page](guides/system-map.md).
- The rules template has a line on checking a new skill before it is installed. The one shell script keeps its line ends on Windows.

## 0.9.0

The first public version: eleven skills, three guides and the templates. Every skill was tried on test cases; only `audit-instructions` was compared at length with a plain request. Not tried yet: a Mac, Linux and the claude.ai chat.
