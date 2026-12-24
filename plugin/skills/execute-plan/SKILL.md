---
name: execute-plan
description: "Produces a planned item's deliverables stage by stage as drafts in its item folder, checks them, and can resume partway. Only when the user asks for this run; feeds /update-executed-plan."
argument-hint: "<item>"
---

# /execute-plan: produce the planned deliverables

If `.claude/skill-notes/plan-skills.md` exists in this project, read it now, before anything else. It holds what this project adds to the six plan skills. Where the two differ, it wins.

## 1. Purpose

Produce and verify the deliverables `<item>-scoping.md` specifies, as drafts in the item folder. "Execute" means produce and check the drafts; it never means the work has been put to use. This is the second of the plan workflow's three sessions (§1 of `/make-plan`). Nothing is installed: installation is the user's ruling, through `/update-executed-plan`.

Work in this session. Do not switch models or start a review round unless the user asks. Launch an agent only where a stage in the scoping names one (a research stage that names its research subagents, a build stage that names a builder); its return is checked in this session before it goes into a draft.

## 2. Arguments and paths

Run from the project root: the folder Claude Code was opened at. The command goes in a message of its own.

```
/execute-plan backup-tools-comparison
```

- **Argument:** the item name. Its folder is `<in-flight place>/<item>/`: the place for work in flight that this project's notes or instruction files name, else `design/`. Its `plan.md` gives that path and the finished place on the `Item folder:` line, where it has one. Work in the item folder, flat. If it is missing, or only in the finished place, stop and say so.
- **Outputs** go only in the item folder, named as the scoping's Stages give them (`<item>-<piece>-draft.<ext>`). A deliverable whose format a Governing file ties to a build route is built through that route, with the files it requires beside it.

## 3. Preflight

1. **Read** `plan.md`, `<item>-scoping.md`, and `<item>-audit.md` if it exists, in full, and `<item>-decisions.md` in full except its review rounds: of the `## Plan review round` and `## Execution review round` entries, read only the last of each in the file, finding them by a search for the log's `## ` headings.
2. **Where to start.** Resumption is carried by `plan.md`'s `Next step` and the files themselves; there is no progress log.
   - If `Next step` names `/execute-plan`, start at the stage `from Stage` names, or at Stage 1 when the line has no `from Stage`. Stages it names after `redo` are produced again to the scoping as it stands now, whatever their recorded checks say, and their old drafts may be overwritten, except for edits you cannot account for; carry those not yet redone along in each later `Next step`.
   - If it names `/review-plan`, `/update-plan` or a ruling the user owes, say so and stop, unless they tell you to proceed in this session. Record that instruction in `<item>-decisions.md` as a Q entry (§5).
   - If drafts already exist, check each stage's outputs and its last recorded check results in `<item>-audit.md`, and resume at the first stage whose outputs are missing, or whose checks failed or aren't recorded (there, first run them on the draft as it stands). Never restart finished work by overwriting it. If a draft has edits you cannot account for (the user's, or another session's), stop and ask before touching it.
   - If every stage is produced and checked and no checkpoint waits, report that and point to a fresh `/update-executed-plan` session, which runs `/review-executed-plan` as its subagent.
3. **Read the context:** every file in the scoping's Governing files table, at the sections it lists, and every source the stages name, at the pages and sections they cite (PDFs with the Read tool by page range; a web source through the session's web tools, recorded with its URL and the date read). Before drafting each deliverable, name the voice or register a Governing file sets for it, if any. A rule claimed from a file not read this session is marked unverified. If the scoping has no Governing files section, build the list as `/make-plan` §3 does and name it in the report.
4. **Tools.** Check that the tools for each required format are available (including any build route a Governing file names, and web access where a stage reads the web). Disclose a limitation; never substitute a different format silently.
5. **Git.** Commit under the project's commit rule, or else the user's shared one; where neither states one, commit nothing and tell the user what is uncommitted. Do not branch, pull or stash.

## 4. Execute the stages

Work through dependent stages in order.

- **Produce what the scoping specifies,** under every rule in the Governing files. When an edit affects one deliverable, update in the same pass every deliverable the Seams tie to it.
- **Choices you may make without asking: formatting only.** Layout, spacing, a table or a list, the order of elements the scoping leaves open, all within the Governing files' format rules.
- **A point that the scoping marks `free`** is yours to choose, within the limits given there. List each pick under `Choices made` in the audit entry and in the report. Outside the limits, it is NEEDS USER DECISION.
- **Anything else beyond formatting is NEEDS USER DECISION.** A material, object, resource or scenario not on the user's record; a setting or arrangement the scoping does not set; a placement; an added, dropped or reordered task or part; a support or feature the scoping does not name; a category the Governing files leave to the user; a correction to a source. Write the marker with its facts assumed and a candidate, in the draft and in `plan.md`. You may draft on the candidate, with the line `Rests on unruled decision: <marker>` at the top of the draft. Never argue that a choice "is not a decision" or was "resolved at integration". Only the user's recorded ruling strikes a marker.
- **A stage that cannot be done as written:** an input is missing, a tool needed to produce its output is unavailable, or a stage check fails and the scoping, the user's rulings and the cited sources determine no fix. Never fabricate source content: a page, a video's content, a standard's wording, a form's text, a product's feature or price. Record the stage as blocked with its blocker, and give a missing input or an undetermined fix a NEEDS USER DECISION; skip every stage the scoping lists as depending on it, continue with the independent stages, and do not claim a skipped stage is done. A tool missing only for a check leaves that check "not checked" and does not block the stage (Stage checks).
- **Answer check**, for every answer key, worked solution or exemplar the item produces: re-derive each from its cited source, then one consistency pass per deliverable: its stated purpose against its contents; its criteria against its key; its steps against the source procedure; any claim it makes about itself against the content it describes. A key whose source is absent is a marker, never a pass. For a deliverable that states findings from sources (a comparison, an evidence review), each finding is a key: re-derive it from the page it cites.
- **Stage checks.** Run every check the scoping names for the stage. Record pass, fail or not checked, each with its evidence. An unavailable tool is "not checked", never a pass. Repeat a check only when a change affects it.
- **After each stage,** append its check results to `<item>-audit.md` (§5), and overwrite `plan.md`'s `Next step` with `Next step: /execute-plan <item> from Stage <k>` for the next stage, followed when any apply by `; Stages <list> rest on <marker>`, or with the blocker and the stages still open. Where a checkpoint isn't returned yet, the line ends `; Checkpoint <n> waits for <user>'s word to go on`.
- **Checkpoints.** If the scoping names a checkpoint after a stage, stop there; the session never passes it on its own. Continue only when `Checkpoint <n> returned by <user>, <YYYY-MM-DD>` is in `plan.md` §Checkpoints. The session writes that line only after every decision the checkpoint asks for has the user's ruling on record, and they have said in that session, in their own message, to go on. A ruling alone is not that word, and neither is a subagent's return or an earlier session's message. On a checkpoint return, before the next stage, run any boundary step the Governing files or the project's notes require.

`/execute-plan` never edits `<item>-scoping.md`: a change it seems to need, to a check, a criterion or anything else, is NEEDS USER DECISION. Do not publish, send or upload anything; showing the user a draft in the chat is none of these. Do not change the project's instruction files, a Governing file, or a source the scoping cites to make a draft conform; a needed change to a file a Governing file closes to edits goes where that file says.

## 5. Records

**`<item>-audit.md`** holds the check evidence. Create it if absent with a one-line header naming the item. Each run appends:

```markdown
## Execution checks, <YYYY-MM-DD>
Triggered by: /execute-plan, stages <k>-<m>, on <model> at <effort>.

| Stage | Output | Check | Result | Evidence |
|---|---|---|---|---|

Answer check: <n> keys, worked solutions and exemplars re-derived, with sources; <n> deliverables given the consistency pass; contradictions found and how each was resolved or marked.
```

The entry's `<model> at <effort>` is what this session can read of its own model and effort, or `model not read`; never from memory.

When every stage is produced, check the full Acceptance criteria and the Seams once, append the results under the same heading, and fix each failure whose fix the scoping, the user's rulings or a cited source determines; any other fix is a marker under §4.

**`plan.md`:** only `Next step`, `Last skill run`, `## Open decisions` and `## Files`, apart from a checkpoint line. No status field, no progress log, no completion record. When all stages are produced and checked, `Next step: /review-executed-plan <item> as a subagent of a fresh /update-executed-plan session`; where a checkpoint after the last stage isn't returned yet, the next step names that checkpoint instead, with what it is to decide. If production is blocked, the next step names the blocker. A project's `HANDOFF.md` belongs to `session-handoff`; this skill never writes it.

**`<item>-decisions.md`:** only the user's rulings and instructions given in this session, each appended as `## Q<n>, <YYYY-MM-DD>: <question>`, `Asked by /execute-plan.`, and `Ruling (<user>, <YYYY-MM-DD>): "<their words>"`, with `<n>` one more than the last Q in the file; under an earlier entry that it changes, add the line `→ changed by Q<n>` and change nothing else there. When the ruling settles an open marker, in the same pass strike the marker through in `plan.md`, as one line with the outcome and a pointer, bring each draft that rests on it into line, and take out that draft's `Rests on unruled decision` line. The scoping stays as it is: the log holds the ruling, and `/update-executed-plan` strikes the marker there.

## 6. Writes outside the item folder

Make each write the scoping lists under Writes outside the item folder when its trigger occurs, and name it in the report.

## 7. Rules enforced

- The project's instruction files, and any file a Governing file closes to edits, are never edited; a needed change goes where that file says.

## 8. What to tell the user at the end

Concisely, in the register the Governing files set for writing the user reads:
- Drafts written, by stage, and any stage blocked with its blocker.
- Check results: failures and "not checked" first, then passes; the Answer check counts.
- New NEEDS USER DECISION markers, and which drafts rest on them.
- Each write made outside the item folder.
- Next step as written in `plan.md`: normally a fresh `/update-executed-plan <item>` session, which runs `/review-executed-plan` as its subagent.
- What is uncommitted. If the user is stopping and the project uses `session-handoff`, it closes the session.
