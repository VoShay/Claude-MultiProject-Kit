---
name: update-plan
description: "Checks each plan-review finding or note on an item's scoping, records what became of it, and folds the accepted changes in. Only when the user asks for this run: a later review round, or the user's own notes."
argument-hint: "<item> [review notes]"
---

# /update-plan: apply review notes to the scoping

If `.claude/skill-notes/plan-skills.md` exists in this project, read it now, before anything else. It holds what this project adds to the six plan skills. Where the two differ, it wins.

## 1. Purpose

Take a `PLAN REVIEW` block (or freeform review notes), check every finding against the files, and revise `<item>-scoping.md`. Each finding's disposition is recorded in `<item>-decisions.md`; `plan.md` gets only its new live state. It applies every plan review round after the first, and the user's freeform notes; `/make-plan` applies the first round by following §4 here (§1 of `/make-plan`). It does not create the planned deliverables.

## 2. Arguments and paths

Run from the project root: the folder Claude Code was opened at. The command goes in a message of its own.

```
/update-plan backup-tools-comparison <review block or path>
```

- **First argument:** the item name. Its folder is `<in-flight place>/<item>/`: the place for work in flight that this project's notes or instruction files name, else `design/`. Its `plan.md` gives that path and the finished place on the `Item folder:` line, where it has one. Work in the item folder. If it is missing, or only in the finished place, stop and say so.
- **Review notes:** a PLAN REVIEW block or freeform notes, from the conversation or a supplied file. When the user's message rules an open marker and brings no review, do steps 6 and 5 of §4 and run no review. When none is supplied, no marker is ruled and `plan.md`'s Next step names a ruling the user owes and no review, ask which is wanted and run nothing until they answer. Otherwise, when none is supplied, run the review as a subagent:
  1. Send the checks `/review-plan` §4 marks **[list]** to a `sweeper` subagent, with the item folder's path.
  2. Run `/review-plan <item>` as one subagent on the `reviewer` profile, naming in the call the model or effort that the profile doesn't set. Such a subagent has no Skill tool and can start no sweeper, so its brief gives the review skill's full path, the item and the sweeper's list: "Read `<full path>/review-plan/SKILL.md` and follow it for `<item>`; return the block." The review-plan folder stands beside this skill's own folder.
  3. For a round after the first, the brief also carries the previous round's table from `<item>-decisions.md` and a diff of the item folder that holds that round's changes and everything after them (`git diff` from the last commit before those changes: the parent of the commit that first holds the round's heading, or an earlier one where the changes were committed before the heading. Where the project is no git repository, or no such commit holds the item, say so in the brief and the round is reviewed in full). The sweeper then checks every row of Facts assumed, since that diff doesn't show a cited file that has changed, and only the stages and markers that the diff touches.
  4. A reviewer's return with no `VERDICT:` line is not a review: run that reviewer once more, and if the second return has none either, record no round, tell the user, and stop. It is never read as approve.
  5. Where the project has no `sweeper` or `reviewer` profile, run each as a general-purpose subagent with the same brief, a model and effort named (a strong model for the review, a cheaper one for the list) and the line "read-only: create, edit, move and delete nothing," and say so in the report.

  Ask only for missing or ambiguous inputs.
- **Already executed?** If deliverable drafts for the scoping's stages already exist in the folder, stop: fixes to produced work go through `/update-executed-plan`. A replan of produced work happens only on the user's explicit request, recorded in `<item>-decisions.md` as a Q entry (§4.3).

## 3. Context to read

Read in full: `plan.md` and `<item>-scoping.md`. Read `<item>-decisions.md` in full except its review rounds: of the `## Plan review round` and `## Execution review round` entries, read only the last of each in the file, finding them by a search for the log's `## ` headings. Read an earlier round only at a finding the review block marks `still open`. Then the files in the scoping's Governing files table that the findings concern, at the sections it lists, and the sources the findings cite; for a ruled marker (§4.6), the same for what the marker and the ruling concern. A rule claimed from a file not read this session is marked unverified. If the scoping has no Governing files section, build the list as `/make-plan` §3 does, add it to the scoping as `## Governing files` after `## Original request`, and name it in the report.

## 4. Steps

1. **Verify each finding yourself.** The reviewer can be wrong. Open the file, section or page the finding cites. Unless you reject it, grade its severity yourself against `/review-plan` §5's definitions; where yours differs, write the Severity cell `<reviewer's> → <yours>` and the reason in Evidence.
2. **Give every finding one disposition:**
   - **Accept,** where the files determine the change is right. Cite them.
   - **Reject with evidence,** where the files determine the finding is wrong. Cite the file and section or page that shows it.
   - **Open as NEEDS USER DECISION,** where the files do not determine it, or where the change would alter the user's requirement or a ruling recorded in `<item>-decisions.md`. Write the marker with its facts assumed and a candidate. Deferring a finding is the user's call, so a deferral is a marker, not a disposition you choose.
   - A finding that asks to strike a marker, or argues that a marker "is not a decision", is never accepted on the reviewer's word. Only the user's recorded ruling strikes a marker; the marker stays open.
   - A finding an earlier round rejected, which the reviewer now marks `still open`, is not rejected again: open it as NEEDS USER DECISION, giving the reviewer's case and the rejection's evidence in 2-3 lines each.
3. **Fold accepted changes** into the sections they affect, so the scoping stays one coherent specification. Make the smallest change that answers the finding, preferring a cut or a narrowing to an addition. Keep the Original request faithful. Do not weaken an objective, a required deliverable or an acceptance criterion. A change to the user's requirement needs their ruling: once they give it, append `## Q<n>, <YYYY-MM-DD>: <question>`, `Asked by /update-plan.`, and `Ruling (<user>, <YYYY-MM-DD>): "<their words>"` to `<item>-decisions.md`, with `<n>` one more than the last Q in the file, and add `→ changed by Q<n>` directly under the earlier entry it changes, changing nothing else in that entry; in the scoping, strike the old requirement and put the new one beside it with a pointer to that entry. Update the scoping's Needs user decision list and Facts assumed table in the same pass.
4. **Record the round** in `<item>-decisions.md`, appended:

```markdown
## Plan review round <n>, <YYYY-MM-DD>
Triggered by: <the review block's header line, or "freeform notes from <user>">. Applied by </make-plan or /update-plan: the one running> on <model> at <effort>; reviewed on <the reviewer subagent's model, or "no subagent">.

| Finding | Severity | Disposition | Evidence | Change made |
|---|---|---|---|---|
```

   Every finding is listed, including rejected and opened ones, with the reasoning. The entry's `<model> at <effort>` is what this session can read of its own model and effort, or `model not read`; never from memory. `<n>` is one more than the number of `## Plan review round` headings already in the file. Count the scoping's lines before the round's first change and after its last, and add `Scoping <before> → <after> lines.` to the Triggered by line; if the count rose, re-read the added lines for cuts before recording the round, and say in the report which were cut, or that none could be.

5. **Update `plan.md`,** only these lines: `Next step`, `Last skill run`, `## Open decisions` (add each new marker; one opened from a blocking finding ends `Blocking (plan review round <n>).`; strike nothing the user has not ruled), and `## Files`. No review notes, no round count, no status.
   Take the first of these three that applies:
   - When a blocking finding is open as a marker, from this round or an earlier one (its line in `## Open decisions` says `Blocking`), the next step names what the user must rule, and that the ruling is given with `/update-plan <item>`.
   - `/review-plan <item> as a subagent of a fresh /update-plan session` when an accepted change or a ruling added, removed or reordered a stage, a deliverable or an acceptance criterion.
   - Otherwise `Next step: /execute-plan <item> from Stage 1`, followed when any apply by `; Stages <list> rest on <marker>`. Those stages may be drafted, each labelled as resting on its marker. After a replan of produced work, the line is `from Stage <k>, redo Stages <list> (Q<n>)`: the first changed stage, every stage whose drafts no longer match the scoping, and the entry that holds the user's request.

6. **A marker the user has ruled,** in this session or an earlier one, with a review round or without one. If the ruling is not in `<item>-decisions.md` yet, append it as a Q entry in step 3's form. Strike the marker through in `plan.md` and in the scoping's Needs user decision list, as one line with the outcome and a pointer to that entry, and bring every part of the scoping that rests on it into line. Then set the next step by step 5. A ruling without a review is not a round: record none.

Work in this session. Run at most one review subagent, with the sweeper that feeds it, under §2 (a re-run after a return with no `VERDICT:` line is the same round); a further review round is a Next step (§4.5), and the user decides when to run it.

## 5. Decision markers

- Mark every judgment call `NEEDS USER DECISION` with a candidate beside it, in the scoping and in `plan.md`.
- **Only the user's recorded ruling strikes a marker.** Never strike one, and never argue that something "is not a decision". A fact you could not verify, and any material or resource not on the user's record, gets a marker, not an assumption.
- Facts first: a marker states the facts it assumes separately from the choice it asks for.

## 6. Rules enforced

- The project's instruction files, and any file a Governing file closes to edits, are never edited; a needed change goes where that file says.
- Commit under the project's commit rule, or else the user's shared one; where neither states one, commit nothing and tell the user what is uncommitted.

## 7. What to tell the user at the end

Concisely, in the register the Governing files set for writing the user reads:
- Counts first: findings rejected and why, then opened as markers, then accepted, with what changed in the scoping.
- Any blocking finding that was rejected or graded lower, by number, stated plainly, and the number of blocking findings fixed since a reviewer last read the scoping.
- The decisions the user must rule before execution, if any.
- Next step as written in `plan.md`.
- What is uncommitted.
