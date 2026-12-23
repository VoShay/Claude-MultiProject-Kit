---
name: make-plan
description: "Interviews the user until a planned item's design decisions are settled, writes the specification with a live-state plan.md and a decisions log, then runs the first plan review and applies it. Only when the user asks for this run; feeds /execute-plan."
argument-hint: "<item> <description of the work to plan>"
---

# /make-plan: interview until settled, write the scoping, apply the first review

If `.claude/skill-notes/plan-skills.md` exists in this project, read it now, before anything else. It holds what this project adds to the six plan skills. Where the two differ, it wins.

## 1. Purpose

Plan a piece of work, in any domain and any project, that has deliverables to specify, produce and check: a set of documents, a review of evidence, a research comparison, an instrument and its key, a revision of instruction files, a tool.

This skill settles the design decisions with the user and writes the specification. It does not produce the deliverables. It is the first of the plan workflow's three sessions: make the plan and apply its first review (this skill, with `/review-plan` as its subagent); execute it (`/execute-plan`); then review the drafts, fix them and, on the user's ruling, install and complete the item (`/update-executed-plan`, with `/review-executed-plan` as its subagent). `/update-plan` applies a later plan review round or the user's notes.

## 2. Arguments and paths

Run from the project root: the folder Claude Code was opened at. The command goes in a message of its own, since a slash command runs only at the start of a message.

```
/make-plan backup-tools-comparison "compare three backup tools with fresh research"
/make-plan onboarding-guide "a guide and a checklist for new volunteers"
```

- **First argument:** the item name. The folder carries the topic, so the name is a short kebab-case slug naming what the item produces (`backup-tools-comparison`, `onboarding-guide`). Every file inside is named `<item>-<stage>.md`, and `<item>-<piece>-draft.<ext>` for deliverable drafts. If a Governing file lists the item as waiting work, use that line's name. If no name is given, propose one and ask.
- **Remaining text:** the work to plan. If it is missing, ask for it.
- **Item folder.** Where the item lives is read from the project's notes for these skills and its instruction files (the root `CLAUDE.md` or `AGENTS.md`, and any they name), never assumed:
  - Where they name a place for work in flight and a place for finished work, the item folder is `<in-flight place>/<item>/` and completion moves it to `<finished place>/<item>/`.
  - Where the project has several hosts, each with its own instruction file and its own in-flight place (a course folder, a package, a sub-project), ask which host the item belongs to before creating anything. That host's instruction file is read whole and its in-flight place is used.
  - Where they name no such place, use `design/<item>/` and `design/complete/<item>/`, and say in the end report that this project had no stated place and these were used.
  - Write the two resolved paths on `plan.md`'s `Item folder:` line (§6), so every later skill reads them and resolves nothing again.
- **Creating the folder.** The item folder is flat, no subfolders. Create it when the interview starts, after the Governing files are read (§3), so every answer is written when it is given and nothing ruled lives only in the chat. Creating it makes the item active: in the same pass, make each write that the project's instructions or a Governing file requires when an item becomes active. If a folder of that name is already in the finished place, stop and ask. If an active folder of that name exists, read its `plan.md` first; continue it only if it is this same work, and never overwrite a file in it.
- **Nothing is written outside the item folder** except the writes that the Governing files or the project's instructions require. Installation is the user's ruling, at the end of the workflow.

## 3. Governing files and context to read

Read all of these in this session. A rule claimed from a file not read this session is marked unverified.

1. **The project's instructions.** The root instruction file, read whole; for a project with several hosts, also the item's host's instruction file, read whole. Where the project has none, say so, and ask the Governing files question (§4) open.
2. **The Governing files.** Every file the project's instructions name as governing the kind of work planned, and every file those name for it. Read each at the sections that apply. These are the item's Governing files: every rule the item follows comes from them, and the scoping records them (§5) so each later step reads the same list. Where two of them disagree, follow the precedence the project's instructions state; where they state none, it is NEEDS USER DECISION. A file the work needs that no instruction names is a marker, not a row.
3. **The sources the work uses.** Read them. PDFs with the Read tool by page range. A source on the web is read through the session's web tools and recorded with its URL and the date read.

**Absent sources.** A document a source names is not necessarily present. Locate it before relying on it. Anything absent is disclosed in the scoping with its effect; never invented, never summarized from memory.

## 4. Phase 1: interview

Map the work as a decision tree: each decision opens the questions that depend on it. The frontier is every unresolved decision whose prerequisites are settled. Ask the whole frontier in one numbered round, in prose, wait for the user's answers, recompute the frontier, and continue. A question that depends on an unanswered one waits for a later round.

Each question is written:

```
Q<n>. <question>
Facts assumed: <each fact the question rests on, with its file and section, or "not on record">
Options: <numbered, one per line, each with what it costs, the recommended one first; or "open" when the answer is not a choice among listed options>
Candidate: <the option's number, or the answer to an open question, and the reason for it>
```

- **The Governing files** are a question in the first round: the list from §3, with the sections that apply as its candidate.
- **Facts first.** Finding facts is your job: read the files before each round instead of asking the user to repeat them. A fact goes under Facts assumed with its file and section, never inside the Candidate, so a wrong fact can be caught before the user rules. A fact no file read this session states is "not on record" and is asked, not assumed. A source's assumption about the setting (devices, tools, people, place) is never the setting's own: check it against the Governing file that describes the setting, or ask.
- **What to cover,** wherever the request and files don't already settle it: the audience and users; the purpose; scope and what the item deliberately does not attempt; placement or timing, in the form the Governing files set; required outputs and their formats, and, where two or more outputs go to the same reader for the same work, how many there are and what each carries; fidelity to the sources; each Governing-file rule the design must meet, and each it leaves to the user; how each deliverable will be verified, including the Answer check for every key, worked solution or exemplar; whether the user wants a checkpoint between stages; where the finished work installs; and the closing steps the Governing files require when the item completes.
- **Many options: hand off.** When one question has three or more options that the files read this session do not narrow, and the constraints that would eliminate them are the user's rather than the files', do not put it in a batched round. Say so, and run the `design-interview` skill on that one question where the session has it; where it does not, ask that question alone, one narrowing question at a time, keeping a ruled-in and ruled-out tally. What the user ruled in it is the answer to that question and is recorded like any other. Where it leaves more than one option, or its last cut was an assumption of yours, put that to the user in the next round. Two options with one clearly better do not need the hand-off. Then resume the frontier.
- **An option that does less.** When a question rules how much a deliverable does for the person who will use it (a method given, a step worked, a hint, a tool that does a step), one option does less than the candidate, and says what that person then does unaided.
- **Delegation.** If the user says to pick or to assume, the question is settled: record their words, dated, and what was picked, as Claude's choice at the user's word, not as the user's ruling on the matter: `Ruling (<user>, <YYYY-MM-DD>): "<their words>" Picked by Claude: <what>`.
- **Project specifics are read, not assumed.** A structure the work needs that the Governing files leave open (a cycle, a schedule, a format) is NEEDS USER DECISION, and no other project's default is applied.
- **Done** when the frontier is empty. A question the user chooses to leave open stays open as a NEEDS USER DECISION marker. Restate the shared understanding and get the user's confirmation before writing the scoping, unless they already authorized writing on it. The restatement gives the stage count and says where the stages could be cut into two items, the first installable and complete before the second starts, or "no clean cut". Whether to cut is the user's ruling; a part they cut off is named in the scoping's Not attempted and in the end report.
- Work in this session. Batch independent questions, and launch no agent during the interview; the review subagents run after the scoping is written (§7).

Write each answered question to `<item>-decisions.md` as it is answered (§6).

## 5. Phase 2: write `<item>-scoping.md`

No front matter. Then these sections in order. Write "none" for a section that does not apply.

```markdown
# Scoping: <title> (<item>)
Prepared <YYYY-MM-DD> by /make-plan on <model> at <effort>. The specification. Live state is in plan.md; the record of the asking is in <item>-decisions.md.

## Needs user decision
## Original request
## Governing files
## Facts assumed
## Sources read and sources absent
## Design
## Seams
## Stages
## Acceptance criteria
## Follow-up after use
## Installation
## Not attempted
```

The header's `<model> at <effort>` is what this session can read of its own model and effort (a model check the project runs at session start, or the environment's model line), or `model not read`; never from memory.

What each section holds:

- **Needs user decision.** Every marker in the file, in one list at the top, each with its facts assumed, its candidate and the section it comes from.
- **Original request.** The user's request in their words, its constraints and examples. Then each decision as settled, one line each, with a pointer to its entry in `<item>-decisions.md` (`Q<n>`). The scoping states what was decided; the asking stays in the decisions file. Enough for a fresh session to execute without this chat.
- **Governing files.** Table `File | Sections | What it governs in this item`, from §3. Then `Writes outside the item folder:` each write a Governing file requires during the workflow (when the item becomes active, when a tracked procedure or resource is used, when a change to a file it closes to edits is needed), with its trigger and path, or "none". Every later step takes its rules from this section.
- **Facts assumed.** Table `Fact | File and section | Used by (section or stage)`. Every fact the design rests on, and only facts on record. A fact not on record is a marker, not a row.
- **Sources read and sources absent.** Table `Source | Path or URL | Sections or pages read`. Second table `Absent source | Named in | Effect`.
- **Design.** Approach, audience, deliverables and their formats, the Governing-file rules each must meet (with the voice or register each takes, where a Governing file sets one), and important tradeoffs. Connect each deliverable's purpose to the evidence that it is met, and that evidence to the steps or parts that produce it. Placement in the form the Governing files set. Name any reusable procedure from a Governing file that it uses.
- **Seams.** Where deliverables must agree: with each other (versions for different readers, an instrument and its key or criteria), with their sources (keys with their source pages, steps with the source procedure, a claim with the page it cites), and with work outside the item that they depend on or feed. For each boundary that applies, what must agree and how to check it.
- **Stages.** Numbered, each with exact output paths in the item folder (`<item>-<piece>-draft.<ext>`), any subagent the stage runs (by profile, or by model and effort), dependencies, required source inputs and their pages, scope, and checks. A deliverable whose format a Governing file ties to a build route names that route. Every stage that produces an answer key, worked solution or exemplar names the Answer check (§9). A checkpoint the user asked for is written as `Checkpoint <n>: after stage <k>, to decide: <each decision the user wants to make there, or none>`, and execution stops there until they return it.
- **Acceptance criteria.** Observable checks on the deliverables: accuracy, alignment, usability, completeness, format and source fidelity, with the evidence needed and who can supply it, plus each criterion a Governing file requires. No criterion that waits on use (teaching, running, playing, publishing), because an item is not held open pending a later observation; if the user wants one, it is NEEDS USER DECISION.
- **Follow-up after use.** Observations only use of the work can supply, and where the user would record them. Pending, never claimed, and never a reason to hold the item open.
- **Installation.** The destination the user named, and the installed file names, or NEEDS USER DECISION. A destination a Governing file closes to edits is installed only as the request that file requires. Then a Closing steps line: each step the Governing files require when an item completes, confirmed in the interview or left as a marker.
- **Not attempted.** What the item deliberately leaves out.

Do not invent facts, results, standards or requirements. Do not weaken the user's requirements to make the plan easier to complete.

## 6. `plan.md` and `<item>-decisions.md`

Create both when the folder is created, with every `<...>` in the template filled in. If `plan.md` exists, update only the lines named here.

```markdown
# <item>

Item folder: <in-flight path>/<item>/ — completes to <finished path>/<item>/
Next step: /make-plan <item>, interview in progress (round <n>)
Last skill run: /make-plan, <YYYY-MM-DD>

## Open decisions
- NEEDS USER DECISION (<file> §<section>): <question> Facts assumed: <facts>. Candidate: <answer>.

## Checkpoints
(The session writes "Checkpoint <n> returned by <user>, <YYYY-MM-DD>" here only after every decision the checkpoint asks for has the user's ruling on record and they have said in that session, in their own message, to go on. Nothing else is written in this section.)

## Files
- <item>-scoping.md: the specification
- <item>-decisions.md: the record of the asking, rulings and review dispositions
```

Update `<n>` at each round. Once the scoping is written, set the line to `Next step: /review-plan <item> as a subagent of a fresh /update-plan session`, so that a session cut off before the review is applied leaves the right step; §7 overwrites it when the first review is applied.

`plan.md` holds live state only: no status field, no review notes, no progress log, no completion record. It is the item's state file. Where the project keeps a handoff file (a `HANDOFF.md` owned by `session-handoff`), that file points a thread at this one, and this skill never writes it.

`<item>-decisions.md` is append-only:

```markdown
# <item>: decisions
Append-only. A Q entry: what was asked, the facts assumed, the options, and the user's ruling in their words with its date. A review round: one table, one row per finding.

## Q<n>, <YYYY-MM-DD>: <question>
Asked by /make-plan. Facts assumed: <facts>. Options: <options>. Candidate: <answer>.
Ruling (<user>, <YYYY-MM-DD>): "<their words>"
```

`<user>` is the user as the project's instructions name them, or `user` where they give no name. A question settled through `design-interview` records its tally's survivors and cuts with the ruling. When the user later rules an open marker, its entry goes here and the question stays in `plan.md` and in the scoping's list struck through, as one line with the outcome and a pointer. If the `Next step` waited for that ruling, set it again by `/update-plan` §4.5. Append-only means that nothing inside an entry changes, except a `→ changed by Q<n>` line added under it.

## 7. Run the first plan review

After the scoping, `plan.md` and `<item>-decisions.md` are written:

1. Send the checks `/review-plan` §4 marks **[list]** to a `sweeper` subagent, with the item folder's path.
2. Run `/review-plan <item>` as one subagent on the `reviewer` profile, naming in the call the model or effort that the profile doesn't set. Such a subagent has no Skill tool and can start no sweeper, so its brief gives the review skill's full path, the item and the sweeper's list: "Read `<full path>/review-plan/SKILL.md` and follow it for `<item>`; return the block." The review-plan folder stands beside this skill's own folder. It reads only what is written. A return with no `VERDICT:` line is handled as `update-plan` §2 says.
3. Apply its block by following §4, steps 1-5, of `update-plan/SKILL.md`, in the folder beside this skill's own, in this session.
4. **A finding the files don't support but the interview does:** accept it as a fix to the scoping: write the ruling into the scoping and, if it is not yet recorded, into `<item>-decisions.md` in the user's words. Never reject a finding on what was said in chat alone.

Where the project has no `sweeper` or `reviewer` profile, run each as a general-purpose subagent with the same brief, a model and effort named (a strong model for the review, a cheaper one for the list) and the line "read-only: create, edit, move and delete nothing," and say so in the end report.

Run no further round here; a further round is a Next step, and the user decides when to run it.

## 8. Decision markers

- Mark every judgment call `NEEDS USER DECISION` with a candidate beside it, where it arises, and list it in the scoping's Needs user decision section and in `plan.md`.
- **Only the user's recorded ruling strikes a marker.** Never strike one, and never argue that something "is not a decision". A fact you could not verify, and any material or resource not on the user's record, gets a marker, not an assumption.
- Facts first: a marker states the facts it assumes separately from the choice it asks for.

## 9. Rules enforced

- **Answer check**, for every answer key, worked solution or exemplar the item produces: re-derive each from its cited source, then one consistency pass per deliverable: its stated purpose against its contents; its criteria against its key; its steps against the source procedure; any claim it makes about itself against the content it describes. A key whose source is absent is a marker, never a pass. For a deliverable that states findings from sources (a comparison, an evidence review), each finding is a key: re-derive it from the page it cites.
- The project's instruction files, and any file a Governing file closes to edits, are never edited; a needed change goes where that file says.
- Commit under the project's commit rule, or else the user's shared one; where neither states one, commit nothing and tell the user what is uncommitted.

## 10. What to tell the user at the end

Concisely, in the register the Governing files set for writing the user reads:
- Files written, whether the item folder was created and where, and each write made outside it.
- The number of questions asked and ruled, any handed to `design-interview`, and the NEEDS USER DECISION count with the ones that block a stage.
- Absent sources and their effect.
- The first review: its findings by severity and by disposition, and any finding accepted on the interview's word.
- Next step as written in `plan.md`: `/execute-plan`, a further `/review-plan`, or what the user must rule. Stop here unless they already asked for the next steps.
- What is uncommitted. If the user is stopping and the project uses `session-handoff`, it closes the session.
