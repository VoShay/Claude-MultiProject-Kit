# The form of `<item>-scoping.md`: §5 of `make-plan`

Read whole before the scoping is written, also when it was read earlier in the session. `§` with a number means a section of `SKILL.md`, beside this file.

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

`<model> at <effort>` is what this session can read of its own (the project's model check at session start, or the environment's model line), or `model not read`; never from memory.

What each section holds:

- **Needs user decision.** Every marker in the file, in one list at the top, each with its facts assumed, its candidate and the section it comes from.
- **Original request.** The user's request in their words, its constraints and examples. Then each decision as settled, one line each, with a pointer to its entry in `<item>-decisions.md` (`Q<n>`). Enough for a fresh session to execute without this chat; the asking stays in the decisions file.
- **Governing files.** Table `File | Sections | What it governs in this item`, from §3. Then `Writes outside the item folder:` each write a Governing file requires during the workflow (when the item becomes active, when a tracked procedure or resource is used, when a change to a file it closes to edits is needed), with its trigger and path, or "none". Every later step takes its rules from this section.
- **Facts assumed.** Table `Fact | File and section | Used by (section or stage)`. Every fact the design rests on, and only facts on record. A fact not on record is a marker, not a row.
- **Sources read and sources absent.** Table `Source | Path or URL | Sections or pages read`. Second table `Absent source | Named in | Effect`.
- **Design.** Approach, audience, deliverables and their formats, the Governing-file rules each must meet (with the voice or register each takes, where a Governing file sets one), and important tradeoffs. Connect each deliverable's purpose to the evidence that it is met, and that evidence to the steps or parts that produce it. Placement in the form the Governing files set. Name any reusable procedure from a Governing file that it uses.
- **Seams.** Where deliverables must agree: with each other (versions for different readers, an instrument and its key or criteria), with their sources (keys with their source pages, steps with the source procedure, a claim with the page it cites), and with work outside the item that they depend on or feed. For each boundary that applies, what must agree and how to check it.
- **Stages.** Numbered, each with exact output paths in the item folder (`<item>-<piece>-draft.<ext>`), any subagent the stage runs (by profile, or by model and effort), dependencies, required source inputs and their pages, scope, and checks. A deliverable whose format a Governing file ties to a build route names that route. Every stage that produces an answer key, worked solution or exemplar names the Answer check (§9). A checkpoint the user asked for is written as `Checkpoint <n>: after stage <k>, to decide: <each decision the user wants to make there, or none>`, and execution stops there until they return it.
- **Acceptance criteria.** Observable checks on the deliverables: accuracy, alignment, usability, completeness, format and source fidelity, with the evidence needed and who can supply it, plus each criterion a Governing file requires. No criterion that waits on use (teaching, running, playing, publishing), because an item is not held open pending a later observation; if the user wants one, it is NEEDS USER DECISION.
- **Follow-up after use.** Observations that only use can supply, and where the user would record them. Pending, never claimed, no reason to hold the item open.
- **Installation.** The destination the user named, and the installed file names, or NEEDS USER DECISION. A destination a Governing file closes to edits is installed only as the request that file requires. Then a Closing steps line: each step the Governing files require when an item completes, confirmed in the interview or left as a marker.
- **Not attempted.** What the item deliberately leaves out.
