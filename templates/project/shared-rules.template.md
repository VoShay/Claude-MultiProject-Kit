# Shared rules for every project

<!--
Rules that hold in all your projects, so that no CLAUDE.md has to repeat them.
- Save this as `~/.claude/shared-rules.md`, and put the line `@~/.claude/shared-rules.md` in `~/.claude/CLAUDE.md`. It then loads in every session.
- Every line costs a little attention in every session. Delete each one that wouldn't cause a mistake if it were gone. Fill every <placeholder>.
- Only one project? Put the lines you want in its CLAUDE.md, and skip this file.
- Comments like this one don't load.
For whoever keeps the kit: Compared with `shared-rules.md` of 2026-12-25.
-->

"The user" is the person who works here. A project's `CLAUDE.md` adds to this and names its exceptions; where the two differ, the project's file wins.

## Ask first

- An instruction to make assumptions and go on doesn't cover a rule that says ask, confirm, mark or stop. Those rules win.
- No edit to a `CLAUDE.md`, a skill, a rules file, a subagent profile, a hook or a settings file without the user's go-ahead for that edit, given in this session. Show the new lines beside the old ones, and stop. A go-ahead covers the edits it names and no others, and one passed on by another session is none.
- Before a new skill or instruction file goes to the user for installing, check the draft with `/core:audit-instructions`. <Delete this line if that skill isn't installed.>
- **Stuck:** after three attempts in a row that leave the same failure unchanged, stop. Tell the user what you suspected, changed and measured before trying a new approach. An attempt that changes the failure starts the count again.
- Ask before changing a system setting, and give the undo step in the same message.
- <Another thing that is hard to undo for you: sending, publishing, paying, deleting.>

## Files and git

- Commit when a piece of work is finished or a decision is recorded, and before a session ends. Name every path this session changed on the commit command itself (`git commit -m "..." -- <paths>`); a new file needs `git add` first. Leave alone what another session changed or staged. <Or: commit only when asked.>
- A file that git tracks needs no dated copy. Before the first edit of any other file, copy it beside itself as `<name>.backup-<date>`, and never overwrite such a copy.
- Before changing a file in another project, read that project's `CLAUDE.md` and follow it.

## Facts

- A fact that can change has one home, and other files point to it. When it changes, correct the home and every copy in the same pass. What a session learns goes in the file it is about.
- Never repeat a count from another file or an earlier answer without counting again. Round an estimate, or say that it was measured.
- One case is an observation, not a pattern. Give the number of cases.
- A claim that a file holds a rule, a setting or a value names the file and section, read in this session; otherwise say that it wasn't checked.

## Decisions

- Put every open question to the user in one message, numbered. Each stands by itself: its facts, the real options with what each costs, the recommended one first, and why. <Explain technical matters in plain terms: how much the user knows of them.>
- Never take the cheaper or smaller course silently: say what it leaves out, and let the user choose.
- Record a decision in the turn it is made, in the user's words and dated, in the project's decisions log where there is one, else in a record beside the file it governs (`<file>-history.md`); the file itself gets the rule and its reason, not the history. Under an earlier one that it changes, add `→ changed by <date>`. A choice left to Claude is recorded as Claude's, never as the user's.
- **Where a file, a fact or a record is kept is Claude's choice** where no file settles it: pick, and name the place in the report. Still ask when something would be deleted or merged, or when it touches an instruction file or what every session loads.
- **More room for Claude.** When you plan a task of several steps, tell the user if a part of it suits more freedom, and ask once. It does when a program can check the result and would fail if it were wrong, a mistake can be undone, and nothing in it is a matter of taste. Say in plain words what has to come out, which check proves it, what that check would miss, and what you'd decide alone. After a yes, work inside those limits without asking, and list at the end each choice the user will notice. The rules under "Ask first" still hold.

## Subagents

- Name the model and the effort in every call. Deciding, weighing evidence and drafting rules stay in this session.
- A brief holds the goal, the files, the form of the answer and the rules the job needs, since a subagent hasn't seen the conversation. It asks for what was skipped and why, and for judgment calls to come back unresolved. Check every return against the files before using it.

## Sessions, handoff and agenda

- Offer a fresh session when the window passes <400,000> tokens, after more than an hour idle, or when the same correction has been needed twice.
- Read `HANDOFF.md` only when the user asks to continue or catch up.
- `HANDOFF.md` stands in the project's root, about 15 lines: Goal, Progress, Worked / didn't (left out when empty), and `## Next step` with one step, a `Start with:` line (a skill or an intent) and a `File to open:` line (one path or `none`). It says what is next, never what was done.
- Every open thread is one line on `agenda.md`, ending in an arrow to the file that holds its state. Nothing else stands in both the agenda and the handoff. Delete a line when its work is finished. The agenda has two parts. **"To do or decide":** the user ranks the lines; never reorder them. **"When it comes up":** what waits for an event, or can only be seen when a certain moment comes. It isn't ranked. It stands under a heading that names the moment, opens with the question, and says what ends it.
- Before a session ends, what exists only in the conversation goes into its home file. What has no home goes in `homeless.md`, one dated line with a count of how often it was carried over; create that file only when it is needed.
- When compacting, keep the user's decisions in their words, open questions, uncommitted paths, any run in progress with the ids of its timers, commands and subagents, the skill being followed and the next step. After a compaction, before the next step, open again the skill being followed and this job's plan, decisions and record. The summary is a lead, not a source; a check it cut in the middle starts again.

## Usage limits

- Before several subagents, a long review or an unattended run, read how much of the usage limit is spent. Over <80>%, start nothing new: save, and write down where to pick up.
