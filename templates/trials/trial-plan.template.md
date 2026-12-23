# Trial plan: <what is being improved>

<!--
Copy into the project's trial folder and fill every <placeholder>. Delete sections that don't apply.
A trial inside a normal session needs only "The reference" and "What kept means". Reasons: guides/trials.md, A1 to A14.
-->

Written <date> for <one session / a run with nobody there>. **Goal:** <one sentence>. **It doesn't have to finish:** <yes / no>.

## Where it works

- Folder: `<separate copy or worktree>`, branch `<name>`. Never edit, run in, or commit to `<the main folder>`.
- Data: `<its own copy, or a link that nothing here writes to>`.
- Installs go only in `<scratch environment>`.
- The user merges, or says to.

## Limits

- Read-only: <files, folders, accounts>
- Needs the user's word: <CLAUDE.md, skills, settings the user has ruled on>
- Never: <send, publish, delete, change system settings>
- Longest single run: <minutes>. Skip anything with no estimate that might pass it.
- One heavy job at a time.
- When an idea needs something on this list, write it up in the brief and move on.

## The reference

- What it is: <saved output of today's version>, made from <version> on <date>, kept in `<path>`. It is never rewritten during the run.
- Cases, and the real job each stands for:

| Case | Stands for |
|---|---|
| <case> | <job> |

- What these cases can't show: <what is left out>
- Fault planted to prove that the check works: <what was broken, and what the check said>

## What "kept" means

| Kind | Kept when |
|---|---|
| Same result, less cost | Identical to the reference, and at least <3>% better, and better in both of two back-to-back pairs |
| A trade | At most <N bad cases out of M>, where bad means <definition>, and at least <10>% saved. Limit set by the user on <date> |
| A fault fix | Everything that moved is explained, and the command that failed has been run again in full |

If a trial passes by the letter but looks wrong, don't keep it. Give it to the user.

## The cycle

1. Write the time to `<heartbeat file>`. Pick the next idea and write its entry in `results.md`.
2. Test: old version, new version, and the project's normal checks.
3. Read the raw output and the change itself before believing the report.
4. Record the numbers and the verdict: kept, rejected, or needs the user.
5. Kept: commit with the trial's number. Rejected: save a copy of the change, then undo it.
6. Bring `brief.md` up to date. Add any new ideas to `ideas.md`.

## Start and stop

- Starts: <now / when the machine has been quiet for N minutes>
- Stops: <no new cycle after HH:MM; one already begun may finish / when the user says stop>
- Restart if the session dies: <none / a scheduled task at HH:MM, from resume-task.template.md>
