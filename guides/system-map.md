# The system on one page

What each part does, in a sentence. How to install it is in the [README](../README.md); how and why it works is in the guides named at the end.

**The idea:** the work lives in files, not in chats. Each session opens fresh, reads the few files it needs, and leaves behind what the next one needs. Claude drafts, checks and proposes; what is hard to undo waits for your yes.

## Rules and files

- **Shared rules:** one file that every session of every project loads: when to ask first, git, facts, decisions, usage limits ([template](../templates/project/shared-rules.template.md)).
- **`CLAUDE.md`:** each project's short file, which holds only what differs there, and wins ([template](../templates/project/CLAUDE.template.md)).
- **Skill notes:** `.claude/skill-notes/<skill>.md` changes how a shared skill works in one project, without a copy of the skill.
- **One home per fact:** whatever can change stands in one file, and the others point to it.
- **Decisions:** written down in the turn you make them, dated, in your words.

## Session process

- **`session-handoff`:** closing a session files whatever exists only in the chat and writes the one next step; opening the next one reads that page and the one file it names.
  - **`HANDOFF.md`:** what is next and where that work stands, never a log of what was done.
  - **`agenda.md`:** every open thread, one line each: what you can do or decide now, ranked by you, and what waits for a moment.
  - **`homeless.md`:** what was learned and has no file yet, with a count of how often it was carried over.
  - **Check mode:** says whether to carry on or start fresh, from a real reading of how full the session is.
- **`next-session-prompt`:** writes the message that opens the next session, from the handoff or from an agenda line that you want to start now.

## Planned work

One piece of work, usually in three sessions, so that no draft is reviewed by the chat that wrote it.

- **`make-plan`:** interviews you until the design is settled, writes the specification, and has a fresh reviewer test it.
  - **`design-interview`:** settles one open decision with many options, a question at a time, each chosen to rule out the most.
  - **`review-plan`, `update-plan`:** a further review round; each finding is checked against the files before it changes the plan.
- **`execute-plan`:** produces the work stage by stage as drafts, checks them, and can pick up where it was cut off.
- **`update-executed-plan`:** has a fresh reviewer (`review-executed-plan`) judge the drafts against the plan, mends them, and installs them when you say so.

## Staged runs

- **`staged-run`:** plans a job too big for one session with you, then leads several child sessions through it from one staging session.
  - **Three kinds:** a question run tests or researches and changes nothing live; a queue run works through jobs you have approved, one at a time; a build run makes changes on separate branches.
  - **Child sessions:** each gets only the brief for its own part, may use subagents, and leaves its results in a file.
  - **Checking:** a child's report isn't proof; the staging session checks it against the files before you see it as done.
  - **Your page:** the run board, a private web page with a tab for each topic; its first tab, the Decision Board, shows what waits on you.
  - **Limits:** it slows down at 60% of the five-hour limit, starts nothing new from 80%, and goes on after the reset; the plan can set other lines, and one for the week.
  - **Interruptions:** a log holds every session, timer and next step, so a stop, a full window or a new staging session loses nothing that was logged.
  - **Cleaning up:** a child session is archived once its work is checked and nothing waits on it.

## Keeping instructions good

- **`audit-instructions`:** reads a `CLAUDE.md`, a skill or a process as the agent that must follow it, and lists what would go wrong, with the smallest fix for each. It also drafts a lighter version of a long one, made to drop no rule.
- **`convert-to-rules`:** turns something written to inform (a report, notes, a run of corrections) into lines that an agent can follow, made to keep conditions, exceptions and doubts; you approve the lines.

## Trying changes

No skill, but a [guide](trials.md) and [templates](../templates/README.md).

- **Trials:** one idea at a time, on a separate copy, with the pass line written before the first run and one verdict on file.
- **Unattended nights:** limits, stops and restarts are written first, and a page for you is kept current.

## Read on

- [Setting up a project folder](project-setup.md): six steps; stop at the first that covers yours.
- [Running trials](trials.md): trying changes and keeping what works.
- [Staged runs](staged-runs.md): one session that leads several others.
