# Prompt for a scheduled restart

<!-- For a one-time scheduled task, set a few hours into a run with nobody there. Ask the user before creating it, and
switch it off when the run ends. Make the heartbeat limit longer than the longest single run. Guide: A11.
Only step 1 has ever been used for real. Step 2 is untested. -->

```
You are the <time> restart of <run>, an unattended run the user set up on <date>. The first session may have
stopped at its usage limit. Resume it only if it is no longer running.

Step 1, the guard. Do this before reading anything else.
- Read <heartbeat file> and compare it with the time now. If it is under <45> minutes old, write "resume skipped:
  heartbeat <time> is recent" to <log file> and stop.
- Look for running processes: <names>. If there are any, log "resume skipped: <name> running" and stop.
- If it is past <end time, or delete this line>, log that and stop.

Step 2, resume.
- Work only in <folder, branch>. Never touch <the main folder>.
- Read <trial plan> whole and follow it. Then read ideas.md, results.md and brief.md beside it.
- If there are uncommitted changes and the last entry has no verdict, that trial was interrupted: save the change to
  <path>, undo it, and record the entry as "interrupted; undone".
- Write the heartbeat, log "resumed at <time>", and carry on with the plan's cycle.

Standing rules, also in the plan: <repeat the limits>
```
