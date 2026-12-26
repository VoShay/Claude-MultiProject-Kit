# `close <run>`

"Section" means a section of `SKILL.md`, beside this file.

1. Read what the user typed in each sub session (`scripts/typed_messages.py`), and check that each ruling is on file.
2. Give each ruling not yet installed a line on the project's task list. The run's own line goes when the folder is moved (step 6); until then it says what is still waited for. Installs from a question run are made in an ordinary session or a queue run.
3. `log.md`'s line becomes `**Run:** closed, <date>`. Bring the handoff up to date by the project's rules.
4. Switch off any scheduled task the run set up. Ask the user before clearing worktrees and scratch. Archive the sub sessions still open that meet section 5's rule, and ask about the rest.
5. Ask whether to record what the run taught, and where. Then bring the board up to date: what is approved and not done stays, with the place that lists it, and no tab says that work goes on. Add the line `closed: <month day, year>` above `tabs:` in `board.txt`, put it online a last time (section 6), and commit. The page stays; a ruling after that goes on it the same way.
6. When nothing in it waits to be installed or ruled, move the folder to where the project keeps finished work. Commit. Where the app has the tools for it, title this session "<run>: staging <n> (closed)" and unpin it.
