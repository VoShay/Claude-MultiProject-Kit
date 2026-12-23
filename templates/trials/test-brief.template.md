# Brief for a subagent carrying out one trial

<!-- Fill the brackets and send the block. Guide: A14. The subagent hasn't seen the plan or this chat. -->

```
You are testing one change in <folder, branch>. Never touch <the main folder>.
Read sections "Limits" and "What kept means" in <path to the trial plan> first. They bind you.
<Repeat here any rule that must not be missed.>

Trial <id>: <the change in a few sentences; the files; same result or trade>.

1. Old version: <exact command>
2. Make the change. <Notes: line endings, names, what must stay as it is.>
3. New version: <exact command>. Then run old and new once more each, in that order.
4. Normal checks: <exact command>
5. Don't commit. Save the change to <path>. Leave it in the working folder.

No run over <minutes>. Nothing else heavy running while you time.

Report:
- the change you made
- each run's numbers, and where the raw output is
- what the checks said
- anything that failed, was skipped or was unclear, and why
- whether you think it meets "What kept means", and what these tests couldn't show
```

**When it comes back:** open the raw output and read the change before recording a verdict.
