---
name: review-plan
description: "Reviews an item's scoping against the files it cites, changing nothing, and returns a findings block. Only when the user asks for this run, or as the subagent of /make-plan or /update-plan."
argument-hint: "<item>"
---

# /review-plan: check the scoping and return review notes

If `.claude/skill-notes/plan-skills.md` exists in this project, read it now, before anything else. It holds what this project adds to the six plan skills. Where the two differ, it wins.

## 1. Purpose

Review `<item>-scoping.md` as instructions for a session that never saw the interview. Return one block of findings for the session that applies it: `/make-plan` for the first round, `/update-plan` for a later one (§1 of `/make-plan`).

**Read-only.** Do not create, edit, move or delete any file, including `plan.md` and `<item>-decisions.md`. Do not strike or unstrike anything. Run it as a subagent from the session that applies its findings, or else in a fresh session. Either way it starts without the chat: the review judges what is written, and the chat that produced the plan is not evidence. Do not launch other reviewers or start further rounds.

## 2. Arguments and paths

Run from the project root: the folder Claude Code was opened at.

```
/review-plan backup-tools-comparison
```

- **Argument:** the item name. Its folder is `<in-flight place>/<item>/`: the place for work in flight that this project's notes or instruction files name, else `design/`. Its `plan.md` gives that path and the finished place on the `Item folder:` line, where it has one. Read the folder's `plan.md` and `<item>-scoping.md` in full, and `<item>-decisions.md` in full except its review rounds: of the `## Plan review round` and `## Execution review round` entries, read only the last of each in the file, finding them by a search for the log's `## ` headings. If the folder is missing, or the item is only in the finished place, stop and say so. If more than one active folder has that name, or the argument is ambiguous, list the active item folders and ask.

## 3. Context to read

Read in this session, and distinguish sources you inspected from sources you could not find. A rule claimed from a file not read this session is reported unverified.

- Every file in the scoping's Governing files table, at the sections it lists.
- Every source the scoping names, at the pages and sections it cites. A web source is read where this session has a web tool; where it has none, it goes under Sources not checked.
- The sweeper's list, when the launching session supplies one (§4).

If the scoping has no Governing files section, build the list as `/make-plan` §3 does and name it under Sources not checked.

## 4. What to assess, in order

Checks marked **[list]** are mechanical. A mark covers the one sentence after it; the rest of its check is yours. When the launching session supplies a `sweeper`'s results for them, report those results as given, marked `(sweep)`, and do not repeat the reading; what the sweep says it did not reach, and all of them where there was no sweep, run yourself.

1. **Fidelity to the request and to the user's rulings.** Does the Design deliver the Original request without dropping or weakening a requirement, and without a deliverable or part that no request, ruling, delegated pick or Governing file calls for, or a stage that serves no deliverable? Does every settled decision in the scoping match the ruling in `<item>-decisions.md`? A mismatch with a recorded ruling is blocking.
2. **Facts assumed.** **[list]** Check every row of Facts assumed against the file and section it cites. Then look for facts the scoping relies on that are not in that table: inside a Candidate, a stage, a design choice. Check in particular each fact a Governing file states (the setting, placement, categories, quoted wording) against that file, word for word where it is quoted. A wrong fact, or one not on record treated as fact, is blocking when a stage rests on it.
3. **Correctness and alignment.** Is each deliverable's purpose connected to the evidence that it is met, and that evidence to the steps or parts that produce it? Does the design meet every rule in the Governing files? Are factual claims supported?
4. **Completeness and feasibility.** Are the requested deliverables, the preparation they need, placement, and every support or version a Governing file requires covered? Are dependencies and absent sources disclosed with their effect?
5. **Executability.** **[list]** Does every stage name exact output paths in the item folder (`<item>-<piece>-draft.<ext>`), a format the Governing files allow, and any build route they tie to that format? **[list]** Does every stage that produces an answer key, worked solution or exemplar name the Answer check? **[list]** Does the Installation section name a destination, or mark it, and list its Closing steps? Are every stage's checks concrete enough to run?
6. **Seams.** Do the boundaries the Seams section names agree: deliverables with each other, keys with their source pages, steps with the source procedure, and work outside the item they depend on? Flag an omitted boundary only where two deliverables the item produces state the same task, answer, term or fact.
7. **Markers and timing.**
   - Every judgment call in the scoping is marked NEEDS USER DECISION with a candidate. A sentence arguing something "is not a decision", a fact labelled "unverified" without a marker, or a material not on the user's record without a marker is a finding.
   - **[list]** A struck marker in `plan.md` with no matching ruling in `<item>-decisions.md` is blocking.
   - List the stages that rest on an open marker. An open marker is not itself a defect, and only the user resolves it.

**Later review rounds.** When the brief carries a previous round's table and a diff of the item folder that holds that round's changes, the round is narrowed. Re-check each finding the table shows as rejected, and check each accepted finding against the diff; a finding the table shows opened as a marker is not re-checked, since it waits for the user's ruling. Mark each re-checked finding `resolved` or `still open: <reason>`, read and check only the lines the diff changed, every row of Facts assumed (the sweep's result where there is one), and the files that the diff and the re-checked findings touch, in place of §3's full reading, and number new findings on from the last round's: after a round whose last finding was 4, the first new one is 5. With no table, review in full.

Do not redesign the user's request, demand resources they do not need, or invent findings to fill a quota. Their acceptance criteria stay binding; general guidance does not authorize weakening them.

## 5. Output

One fenced block for the session that applies it. `blocking` is a defect that prevents faithful execution; `minor` improves without preventing it; `nit` is optional polish. Each finding has evidence (file and section, or page) and a concrete change. An empty finding list is valid.

```text
PLAN REVIEW: <item folder>/<item>-scoping.md, <YYYY-MM-DD>

1. [blocking] (<section>) <n> instance(s): <problem, with file and section or page as evidence>.
   Suggested change: <specific revision>.
2. [minor] (<section>) <n> instance(s): <problem>. Suggested change: <revision>.

Facts checked: <n> rows of Facts assumed; <n> further assumed facts found outside that table.
Narrowed: round <n>'s table and diff; <finding>: resolved, or still open: <reason>, for each re-checked finding (or Narrowed: no)
Stages resting on open markers: <stage and marker, or none>
Sources not checked: <sources and why, or none>
VERDICT: revise
```

`VERDICT: approve` when no blocking finding remains; otherwise `revise`. Missing evidence essential to judging a required criterion is blocking, not an assumed pass. Follow-up after use never blocks. An approve verdict rules nothing and strikes no marker.

## 6. What to tell the user at the end

Outside the block, at most two lines of orientation. When run in a fresh session, end with the next command: `/update-plan <item>` with this block. When run as a subagent, return the block, then one line `Skipped:` with what you skipped and why, or `none`, and nothing else. Do not apply the review yourself.
