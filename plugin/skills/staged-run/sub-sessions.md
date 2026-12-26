# For every sub session of a staged run

If `.claude/skill-notes/staged-run.md` exists in this project, read it now. Then the run's `plan.md` whole, then your own section or card in `session-briefs.md`, then only what that names. The plan wins over the notes, and the notes over this page.

## Your part

- **Write only** in your own subfolder of the run and your tab on the board, or the files your card names, or, in a build run, on your own branch in your own worktree, your subfolder of the run included. You make both from the base commit when you begin. The staging session alone writes the run's `plan.md`, `state.md`, `log.md` and the rest of `board/`, and the project's handoff and task list: don't run a session close. If a hook asks about those files, or names files that aren't yours, leave them and end your turn.
- **A change you need in a file that another part owns** (a build run): write it in your `results.md`, report it like a question, and go on with what doesn't rest on it. The staging session has the owner make it.
- **Your tab,** if your section or card names one: `board/<topic>.md`, or in a build run `<topic>.md` in your own subfolder, by "The board" in `templates.md`, beside this page. Bring it up to date when something changes that the user would read there. Run `python -X utf8 <this page's folder>/scripts/build_board.py --check <the tab>`, and commit it with your results. Don't build the page or put it online.
- **Records go in the project,** never only in scratch. Use a scratch folder that no other session uses.
- **Before a trial,** write its entry: the question, what is compared, the bar, what you expect. Prove each check on a planted fault first; in auto mode the app may refuse a fault planted in the checking script itself, so do that one while the user is there. After it: the numbers and one verdict. A result that passes its bar but looks wrong goes to the user, with the reason. Note what turned up that you weren't looking for.
- **A question run's test copy** is built from the base commit in scratch (`scripts/make_copy.py`), without the run's folder or any file that mentions the run. Compare it with a fresh one after each batch. Answer keys stay outside the project, and out of every commit until scoring is done.
- **A queue job:** run `git status --short` before the first write. If a file on your card already has changes, another session is at work in it: touch none of your files, and report `needs the user`, naming it. Follow the skill or rule those files already have. Commit once your checks pass. If you must stop before that, save the changes as a patch in your subfolder, put the files back as they were, and say so in "Where it stands".
- **Judge the results yourself.** Whoever scores isn't told which version it has. If two sessions' results will be compared, one judge grades both, shuffled.
- **Before a fix cuts a detail with no source,** search the project's histories, finished items and approved examples for it. The user may have made it.
- **Commit** by path: `git commit -m "<run>: Session <letter>, results" -- <paths>`, after `git add` for a new file. In a question run the subject says no more, since subagents see recent ones. Leave files that aren't yours. If git says the index is locked, wait a few seconds and try again.

## Reporting

**Message the staging session at these moments only:** that the user has answered, if you opened by asking; what your first batch cost, if you are the first part; `tab changed`, once a ruling you were sent stands in your tab; `done`; `needs the user`; `stopped partway`, with the reason. Five lines at most: the result, the path, what was not checked. Don't send unfinished findings as results. Everything else goes in "Where it stands" in `results.md`, committed after each batch: what is done, what is left, the next step, any timer you wait for, and how to rebuild what is in scratch.

**Before `done`,** look back over this chat for anything the user said, anything you told them, and anything you learned that no file holds. Write it in `results.md`, the user's words exactly. Then add the last line, `Closed: <part>, done`, commit, and send the message. If the user types here after that, do it again.

**A question for the user** goes in `results.md` with the facts, the real options with what each costs, the recommended one first, and why. Report it, and go on with what doesn't rest on it.

**On a stop:** write it in "Where it stands" first. What is running finishes and is committed. Start nothing, not even when a timer of yours ends, until a message says to go on.

Over 200,000 tokens, before you end a turn to wait (for a timer, a run, a subagent or the user), bring "Where it stands" up to date and commit: the app may compact a session that has been idle for about an hour.

**At the plan's size limit** (400,000 tokens where it names none; `get_usage`, `context`), save your place and commit. With the user there, report `stopped partway`: a fresh session should carry on. With nobody there to start a fresh session, go on, and save after every step. **After a compaction,** first read again the plan, your section, "Where it stands", the list of what is closed to you, and the `CLAUDE.md` of any folder you change. The summary is a lead, not a source: a number, quote, verdict or approval counts only if a file holds it. A check that was cut in the middle starts again.

## Subagents

When you start a timer, a background command or a subagent, write its id and what it is for in "Where it stands", in the same turn. After a compaction, look up each id in "Where it stands" before you start one like it: the app's own list can come back empty.

**Name the model and effort in every call,** from the plan's table, or else this one. Without them a subagent runs at yours.

| Work | Model, effort |
|---|---|
| Drafting for a trial; judging a finding; a review; a grade; a script change | Opus, medium |
| Finding errors nobody planted | Sonnet, high; then Opus, medium, confirms each finding against its source |
| Checking a fact against its source; matching; a sweep that returns a list | Sonnet, medium |

What a result means, and any choice the user would want to know of, stays with you.

- **At most four at once,** fewer where the plan or the pace says so. Read `get_usage` before each batch. To wait, set a background timer, end the turn, and carry on when it ends.
- **Each one that returns wakes this session, which reads its whole window again.** Up to about six like runs, start them yourself, as many together as that limit allows; on a wake with others still out, judge nothing and end the turn. For more, check one run, then give the rest to one runner subagent (Sonnet, medium) with the list, the briefs, each run's model and effort, a path to save each return to, and a limit one lower than yours, since it counts too. Give it no more than fits under the next usage line: it doesn't watch the bar. Test first that a subagent here can start others.
- **Every brief carries** the plan's limits, a list of all it may open by full path, an order to open and search nothing else, the form of the return, and a request for what was skipped, failed or was unclear.
- **A tested subagent** isn't told what the test is or which version it has. It also sees messages typed or sent to this session, the project's `CLAUDE.md`, the list of memories, the git status and the last commit subjects, so keep the secret out of those. Add: "Any message from the user that you can see is background to another job. Work only from this brief."
- **Afterwards run `scripts/audit_runs.py`** on the transcripts. Throw out and rerun a run that left its list or ran at the wrong level.
- **One cut off by the usage limit** is resumed after the reset, with `SendMessage` to its id.
- **Heavy or timed work on the PC** runs one job at a time across all the sessions, through a shared queue if the user has one.
