---
name: review-executed-plan
description: "Reviews an item's drafts against its scoping, changing nothing, re-deriving every key from its source, and returns a findings block. Only when the user asks for this run, or as the subagent of /update-executed-plan."
argument-hint: "<item> [deliverable or cross]"
---

# /review-executed-plan: check the drafts against the scoping

If `.claude/skill-notes/plan-skills.md` exists in this project, read it now, before anything else. It holds what this project adds to the six plan skills. Where the two differ, it wins.

## 1. Purpose

Inspect the drafts `/execute-plan` produced and judge them against `<item>-scoping.md`, the user's rulings and the Governing files. Return one block of findings for `/update-executed-plan`. It is the review inside the plan workflow's last session (§1 of `/make-plan`).

**Read-only on the project.** Do not modify drafts, sources, `plan.md`, `<item>-decisions.md` or `<item>-audit.md`. Reading a rendered file and solving items yourself are allowed; create no file. Run it as a subagent from the session that applies its findings, or else in a fresh session, so the review judges the files and not the chat that produced them. Do not switch branches or launch other reviewers.

## 2. Arguments and paths

Run from the project root: the folder Claude Code was opened at.

```
/review-executed-plan backup-tools-comparison
/review-executed-plan backup-tools-comparison cross
```

- **First argument:** the item name. Its folder is `<in-flight place>/<item>/`: the place for work in flight that this project's notes or instruction files name, else `design/`. Its `plan.md` gives that path and the finished place on the `Item folder:` line, where it has one. Read the folder's `plan.md` and `<item>-scoping.md` in full, and `<item>-decisions.md` in full except its review rounds: of the `## Plan review round` and `## Execution review round` entries, read only the last of each in the file, finding them by a search for the log's `## ` headings. Read `<item>-audit.md` only at §4.2's last bullet, after every re-derivation is done. If the folder is missing, or only in the finished place, stop and say so.
- **Second argument (optional):** a deliverable's draft file name, to review that deliverable alone, or `cross`, to review only the Seams and the acceptance criteria across all drafts. With none, review everything.

## 3. Context to read

Read every file in the scoping's Governing files table, at the sections it lists, and every source the drafts depend on, at the pages they cite (PDFs with the Read tool by page range; a web source where this session has a web tool, and under Review limitations where it has none). If the scoping has no Governing files section, build the list as `/make-plan` §3 does and name it under Review limitations. Inspect the actual output files, every one; never review from `<item>-audit.md` alone. Git history may support a finding; do not claim a comparison you cannot establish.

## 4. What to assess, in order

Checks marked **[list]** are mechanical. A mark covers the one sentence after it; the rest of its check is yours. When the launching session supplies a `sweeper`'s results for them, report those results as given, marked `(sweep)`, and do not repeat the reading; what the sweep says it did not reach, and all of them where there was no sweep, run yourself.

1. **Scoping fidelity.** Walk every stage and every acceptance criterion. **[list]** Check that each output exists, in its required format, with the supporting files a Governing file requires beside it. Apply only amendments recorded as the user's rulings in `<item>-decisions.md`; a general preference or guidance cannot waive an unmet requirement.
2. **Answer check, done by you.**

   **Answer check**, for every answer key, worked solution or exemplar the item produces: re-derive each from its cited source, then one consistency pass per deliverable: its stated purpose against its contents; its criteria against its key; its steps against the source procedure; any claim it makes about itself against the content it describes. A key whose source is absent is a marker, never a pass. For a deliverable that states findings from sources (a comparison, an evidence review), each finding is a key: re-derive it from the page it cites.
   - In this review, a key whose source is absent or could not be read is reported unverified and blocking.
   - Do every re-derivation before reading `<item>-audit.md`. Then compare your results with what it reports; a recorded pass you could not reproduce is a finding.
3. **Accuracy and Governing-file rules.** Subject content; source claims, with quoted wording word for word; each purpose against its evidence; every rule in the Governing files that applies to the drafts, each checked against its file; a source's assumption about the setting checked against the Governing file that describes the setting, never taken as the setting's own.
4. **Verification and usability.** Directions a user can follow; totals and counts that add up; versions for different readers kept apart where the scoping or a Governing file requires; layout and format against the Governing files; the named voice or register held throughout.
5. **Markers and record accuracy.**
   - **[list]** Every struck NEEDS USER DECISION, in `plan.md` or any draft, has a matching ruling of the user's in `<item>-decisions.md`. One without is blocking.
   - No draft argues that something "is not a decision" or was "resolved at integration"; no material, object or resource off the user's record appears without a marker. Each is a finding.
   - **[list]** Every draft resting on an open marker carries its `Rests on unruled decision` line.
   - **[list]** Claimed outputs exist. Recorded checks are supported by the files. Do not infer success in use from a finished file.
6. **Seams.** The agreement the scoping's Seams section promised, boundary by boundary.

**Later review rounds.** When the brief carries a previous round's table and a diff of the item folder that holds that round's changes, the round is narrowed. Re-check each finding the table shows as rejected or out of scope, and check each accepted finding against the diff; a finding the table shows opened as a marker is not re-checked, since it waits for the user's ruling. Mark each re-checked finding `resolved` or `still open: <reason>`, read and check only the lines the diff changed and the files they and the re-checked findings touch, in place of §3's full reading, and number new findings on from the last round's: after a round whose last finding was 4, the first new one is 5. The re-derivations of §4.2 are not narrowed: derive every key, worked solution and exemplar that this run covers (§2, second argument) from its source again, since the diff doesn't show a source outside the item folder that has changed; the consistency pass is repeated only for a deliverable that the diff touches. An acceptance criterion that neither the diff nor a re-checked finding touches, and that doesn't rest on such a source, is given the last result recorded for it in `<item>-audit.md`, marked `(carried from <that entry's heading>)`; where the audit file holds none, check it yourself. With no table, review in full.

Missing deliverables and unmet or unverified acceptance criteria are blocking. Follow-up after use is pending, never blocking, and a required check is never turned into follow-up. Do not invent findings or widen the assignment.

## 5. Output

One fenced block for `/update-executed-plan`. `blocking` prevents acceptance; `minor` is worth fixing without preventing it; `nit` is optional polish. An empty finding list is valid.

```text
EXECUTION REVIEW: <item folder>/, <YYYY-MM-DD>, <all, a deliverable, or cross>

1. [blocking] <file, section or page> (Stage <n>) <n> instance(s): <problem and evidence>.
   Fix: <specific change>.
2. [minor] <location> <problem>. Fix: <change>.

Answer check: <n> of <n> keys, worked solutions and exemplars re-derived from source; <n> deliverables given the consistency pass; <n> unverifiable, with why.
Narrowed: round <n>'s table and diff; <finding>: resolved, or still open: <reason>, for each re-checked finding (or Narrowed: no)
Acceptance checks: <each criterion: pass / fail / not checked, with evidence>
Markers: <struck without a ruling, unmarked choices, unlabelled drafts, or none>
Review limitations: <sources, formats or checks not inspected, or none>
Follow-up after use pending: <items, or none>
VERDICT: revise
```

`VERDICT: approve` only when every required acceptance check is satisfied and no blocking finding remains; otherwise `revise`. Approve completes nothing, installs nothing and strikes no marker.

## 6. What to tell the user at the end

Outside the block, at most two lines of orientation. When run in a fresh session, end with the next command: `/update-executed-plan <item>` with this block. When run as a subagent, return the block, then one line `Skipped:` with what you skipped and why, or `none`, and nothing else. Do not apply fixes.
