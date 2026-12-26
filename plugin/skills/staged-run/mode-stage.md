# `stage <run>`: the first turn

"Section" means a section of `SKILL.md`, beside this file. If a tool named here is missing, see section 3.

Set the titles, pins and sections below only where the app has the tools for it.

**If `log.md` says the run is open, this is a takeover.** Do step 1 below. At a takeover, read the old staging session's last messages and ask it what it has in hand. Leave what it has begun to it until it answers. Start nothing, whatever the opening message says: the sessions in `state.md` exist, and you tell the user so. A part with no session there was never started: name it to the user, and start it only when they then ask. Title this session "STAGING <n>: <run>" and pin it (`set_pinned`). Title the last one "<run>: staging <n-1> (closed)", unpin it, and file it under "Run parts". Put this session's number and id in `state.md`, send the id to every unfinished session, set your own hourly timer, and one for each go that waits for the pace (the timers in it were the last session's and no longer run), commit, and go to section 4. The takeover counts as an hourly look.

Otherwise, in this order. Nothing runs in the background before step 6.

1. Check with `get_session` ("self") that this session is on the plan's model, effort and permission mode. If not, tell the user and stop.
2. Write in `log.md` the line `**Run:** open, <date>`, the base commit (HEAD before this commit), and the bars from `get_usage`. Make `state.md`, with this session's number (1) and id. Title this session "STAGING 1: <run>" and pin it (`set_pinned`). Commit.
3. Start every sub session with `start_session`, each with its message from `templates.md`:
   - `initiation` "user_asked", `context` "fresh", `wake_when_done` true, `use_worktree` false (a build run's parts make their own)
   - a `background` that only names the run, its folder and its plan file (under 80 characters is refused)
   - the plan's model, effort and permission mode, where the tool takes them
   - a plain name, such as `<run>-a`

   The first part begins now. So does one that opens by asking the user something, but it starts no subagent until told to begin. Every other one replies `ready` and stops. Start them one at a time, and put each name and `local_` id in `state.md` before the next start.
4. Read each one back with `get_session`. Tell the user at once of a wrong model, effort or mode, and of any refused start. Note in `state.md` what was read back, and commit.
5. Once read back, detach each one with `detach_session` (it can't be undone), so that only its own messages wake this session. Refused, or no such tool: log it and carry on; the app will then wake this session whenever a part ends a turn. Then file it in the sidebar section "Run parts": `create_section` returns the section if it exists, and `move_sessions` files the session there.
6. Write the board's first tabs from `templates.md` (Decision Board, Settled and Changes, or the first two for a queue of small jobs), and publish it as a new private page (section 6; the first time without a `base_version`). Put its address and version in `state.md`, and commit. With no tool to publish it, follow section 6: the file on this PC takes the place of the page. Give the user its link. Tell them which session needs them first, with its link, or that none does. Set a one-minute background timer. On the turn it opens, set the first hourly timer and tell the user that they can leave.
