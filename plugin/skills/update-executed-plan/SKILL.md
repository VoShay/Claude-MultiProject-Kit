---
name: update-executed-plan
description: "Checks each review finding on an item's drafts, fixes them, and on the user's ruling installs the work and completes the item. Only when the user asks for this run."
argument-hint: "<item> [review notes]"
---

# /update-executed-plan: fix the drafts, then complete the item on the user's ruling

If `.claude/skill-notes/plan-skills.md` exists in this project, read it now, before anything else. It holds what this project adds to the six plan skills. Where the two differ, it wins.

## 1. Purpose

Take an `EXECUTION REVIEW` block (or freeform notes), verify every finding, fix the drafts, and keep the records accurate. When the work is finished and every open question is ruled or deferred by the user, install it where they rule and move the item folder to the finished place. This is the last of the plan workflow's three sessions (§1 of `/make-plan`).

Work in this session. Run at most one review round's subagents (its sweeper and its reviewer, or past the split threshold its per-deliverable and cross reviewers), under §2 (a re-run after a return with no `VERDICT:` line is the same round); a further review round is a Next step (§5), and the user decides when to run it.

## 2. Arguments and paths

Run from the project root: the folder Claude Code was opened at. The command goes in a message of its own.

```
/update-executed-plan backup-tools-comparison <review block or path>
```

- **First argument:** the item name. Its folder is `<in-flight place>/<item>/`: the place for work in flight that this project's notes or instruction files name, else `design/`. Its `plan.md` gives that path and the finished place on the `Item folder:` line, where it has one. Work in the item folder. If it is missing, or only in the finished place, stop and say so.
- **Review notes:** an EXECUTION REVIEW block or freeform notes, from the conversation or a supplied file. When none is supplied and `plan.md`'s Next step names a ruling the user owes and no review, ask which is wanted and run nothing until they answer. Otherwise, when none is supplied, run the review as a subagent:
  1. Send the checks `/review-executed-plan` §4 marks **[list]** to a `sweeper` subagent, with the item folder's path.
  2. Run `/review-executed-plan <item>` as one subagent on the `reviewer` profile, naming in the call the model or effort that the profile doesn't set. Such a subagent has no Skill tool and can start no sweeper, so its brief gives the review skill's full path, the item and the sweeper's list: "Read `<full path>/review-executed-plan/SKILL.md` and follow it for `<item>`; return the block." The review-executed-plan folder stands beside this skill's own folder.
  3. For a round after the first, the brief also carries the previous round's table from `<item>-decisions.md` and a diff of the item folder that holds that round's changes and everything after them (`git diff` from the last commit before those changes: the parent of the commit that first holds the round's heading, or an earlier one where the changes were committed before the heading. Where the project is no git repository, or no such commit holds the item, say so in the brief and the round is reviewed in full).
  4. When one reviewer's reading for the round (the drafts, their sources and the Governing files; in a round after the first, the table, the diff, what they touch, and every key with its source; bytes ÷ 4) would pass about 75-80k tokens, run one reviewer per deliverable (second argument: its draft file name) and one cross reviewer (second argument `cross`), and treat their blocks as one round, its findings numbered in one series. Once all have ended, count the blocks, one per deliverable and one cross: a missing one is a return with no `VERDICT:` line (item 5).
  5. A reviewer's return with no `VERDICT:` line is not a review: run that reviewer once more, and if the second return has none either, record no round, tell the user, and stop. It is never read as approve.
  6. Where the project has no `sweeper` or `reviewer` profile, run each as a general-purpose subagent with the same brief, a model and effort named (a strong model for the review, a cheaper one for the list) and the line "read-only: create, edit, move and delete nothing," and say so in the report. Where a draft's keys cite web sources, the reviewer needs a web tool to re-derive them: give the review to a subagent that has one, and say which.

  Ask for missing or ambiguous inputs.

## 3. Context to read

Read in full: `plan.md`, `<item>-scoping.md`, `<item>-audit.md`, and every draft a finding touches. Read `<item>-decisions.md` in full except its review rounds: of the `## Plan review round` and `## Execution review round` entries, read only the last of each in the file, finding them by a search for the log's `## ` headings. Read an earlier round only at a finding the review block marks `still open`. Then the files in the scoping's Governing files table that the findings concern, at the sections it lists, and the sources the findings cite, at the pages cited. If the scoping has no Governing files section, build the list as `/make-plan` §3 does, add it to the scoping as `## Governing files` after `## Original request`, and name it in the report.

Inspect current files before editing and preserve work you did not make; if a draft has edits you cannot account for, ask before changing it. Re-render a fixed deliverable through the build route a Governing file names. A rule claimed from a file not read this session is marked unverified.

## 4. Steps

1. **Verify each finding yourself.** The reviewer can be wrong. Unless you reject it, grade its severity yourself against `/review-executed-plan` §5's definitions; where yours differs, write the Severity cell `<reviewer's> → <yours>` and the reason in Evidence.
2. **Give every finding one disposition:**
   - **Accept and fix,** where the files determine the fix.
   - **Reject with evidence,** citing the file and section or page that shows the finding is wrong.
   - **Out of scope,** only where the scoping's Not attempted section or a ruling in `<item>-decisions.md` puts it there; cite which. Otherwise it is NEEDS USER DECISION with a candidate.
   - A missing deliverable or an unmet acceptance criterion is never out of scope, and never made so to close the item.
   - A finding that asks to strike a marker, or argues one "is not a decision", is never accepted on the reviewer's word. Only the user's recorded ruling strikes a marker.
   - A finding an earlier round rejected or put out of scope, which the reviewer now marks `still open`, is not rejected again: open it as NEEDS USER DECISION, giving the reviewer's case and the earlier disposition's evidence in 2-3 lines each.
3. **Apply accepted fixes** to the drafts and to every deliverable the Seams tie to them. Make the smallest fix that answers the finding, preferring a cut or a narrowing to an addition. Re-run the Answer check on each key, worked solution or exemplar a fix touched:

   **Answer check**, for every answer key, worked solution or exemplar the item produces: re-derive each from its cited source, then one consistency pass per deliverable: its stated purpose against its contents; its criteria against its key; its steps against the source procedure; any claim it makes about itself against the content it describes. A key whose source is absent is a marker, never a pass. For a deliverable that states findings from sources (a comparison, an evidence review), each finding is a key: re-derive it from the page it cites.

   Do not rewrite the request or the project's instruction files, a Governing file, or a source the scoping cites to justify a faulty draft.
4. **Unmet acceptance criteria** are satisfied, or amended by the user's ruling. Never decide an amendment on their behalf. Append their ruling to `<item>-decisions.md` as `## Q<n>, <YYYY-MM-DD>: <question>`, `Asked by /update-executed-plan.`, and `Ruling (<user>, <YYYY-MM-DD>): "<their words>"`, with `<n>` one more than the last Q in the file, and add `→ changed by Q<n>` directly under the earlier entry it changes, changing nothing else in that entry; in the scoping, strike the old criterion and put the new one beside it with a pointer. The original criterion and its failed or unverified result stay on record.
5. **Record the round.**
   - In `<item>-decisions.md`, append:

```markdown
## Execution review round <n>, <YYYY-MM-DD>
Triggered by: <the review block's header line, or "freeform notes from <user>">. Applied by /update-executed-plan on <model> at <effort>; reviewed on <the reviewer subagent's model, or "no subagent">.

| Finding | Severity | Disposition | Evidence | Files changed |
|---|---|---|---|---|
```

   `<n>` is one more than the number of `## Execution review round` headings already in the file; the audit heading uses the same `<n>`. The entry's `<model> at <effort>` is what this session can read of its own model and effort, or `model not read`; never from memory. Count the lines of each draft the round touched before its first fix and after its last (a built draft by its source file; one with no text source `not measured: <reason>`), and add them to the Triggered by line as `<file> <before> → <after> lines.`; if a count rose, re-read the added lines for cuts before recording the round, and say in the report which were cut, or that none could be.

   - In `<item>-audit.md`, append `## Execution checks, round <n>, <YYYY-MM-DD>` with the line `Triggered by: execution review round <n>`, the re-run checks and their evidence, and a line confirming that every other required check still has valid evidence. Not checked is never recorded as passed. Do not repeat unaffected checks without a reason.
   - In `plan.md`, only `Next step`, `Last skill run`, `## Open decisions` (a marker opened from a blocking finding ends `Blocking (execution review round <n>).`) and `## Files`, apart from a checkpoint line, written only as its `## Checkpoints` section allows.
   - A marker the user has ruled, in this session or an earlier one: strike it through in `plan.md` and in the scoping's Needs user decision list, as one line with the outcome and a pointer to its Q entry, bring each draft that rests on it into line, and take out that draft's `Rests on unruled decision` line.

## 5. Finish or hold

**Ready to complete** only when all of these hold, each with evidence:
- every stage's output exists in its required format;
- every acceptance criterion is satisfied under the scoping as amended by the user's rulings;
- every checkpoint the scoping names is returned, by its line in `plan.md`;
- every blocking finding is resolved, those of earlier rounds that stand in `## Open decisions` as `Blocking` included; any minor or nit finding left has a recorded disposition;
- every NEEDS USER DECISION in `plan.md` and in the drafts is ruled or explicitly deferred by the user, with the entry in `<item>-decisions.md`;
- no fix this round meets the re-review trigger under If not ready.

An approving review alone does not meet these. Pending follow-up after use does not hold the item open: for each item in the scoping's Follow-up after use, ask the user whether it becomes a tracked line where the Governing files keep waiting work; otherwise it stays in the scoping and moves with the folder.

**If not ready,** hold. Set `Next step` to what is still needed: the stage to finish, written `/execute-plan <item> from Stage <k>`; the ruling or the checkpoint return the user owes; or `/review-executed-plan <item> as a subagent of a fresh /update-executed-plan session` when a fix changed a key, added content beyond the finding's Fix line, or touched a draft no finding named. Do not launch it.

**Installation and completion, only on the user's ruling.** When every Ready condition above holds, read `install-and-complete.md` in this skill's folder before asking the user to rule installation or acting on a ruling already given, and follow it.

## 6. Rules enforced

- A finished material is installed only once its placement is ruled; decision points never sit in an installed file: stated here in §5 and in `install-and-complete.md`.
- Completion moves the item folder to the finished place once the product exists and every open question is resolved or explicitly deferred; no status field; not held open for a later observation: stated here in §5 and in `install-and-complete.md`.
- The project's instruction files, and any file a Governing file closes to edits, are never edited, apart from an installation destination the user ruled (§5); any other needed change goes where that file says.
- Commit under the project's commit rule, or else the user's shared one; where neither states one, commit nothing and tell the user what is uncommitted.

## 7. What to tell the user at the end

Concisely, in the register the Governing files set for writing the user reads:
- Counts first: findings rejected and why, then marked out of scope or opened as markers, then fixed, with the files changed.
- Any blocking finding that was rejected or graded lower, stated plainly, and the number of blocking findings fixed since a reviewer last read the drafts.
- Check results from the re-run, failures and "not checked" first.
- Where the item stands: held (and what is needed), or installed and moved to the finished place (with the installed paths).
- Rulings the user still owes, the follow-up after use they chose to track, and each closing step run.
- Any handoff-file line that now points at a moved item.
- What is uncommitted. If the user is stopping and the project uses `session-handoff`, it closes the session.
