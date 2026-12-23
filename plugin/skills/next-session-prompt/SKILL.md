---
name: next-session-prompt
description: "Writes the opening message for the session that continues this work: from the handoff's next step, or from an agenda line the user is bumping up. Run only when the user invokes it by name, or at a close whose project rules call for it."
argument-hint: "[agenda line or item to bump; empty = continue from the handoff]"
---

# Next-session prompt

If `.claude/skill-notes/next-session-prompt.md` exists in this project, read it now. Where the two differ, it wins.

Write the message the user will paste to open the next session. The prompt **points at files; it never restates them.** A prompt that repeats the handoff or the agenda makes a second copy that starts going stale as soon as either file is edited.

The prompt itself is never saved to a file. The skill writes only what the prompt would otherwise have to carry (step 3). It doesn't run the close (handoff, agenda, commit). That work belongs to the project's own rules and to `session-handoff`, which records the next step as a record; this skill turns that record into an opening message.

## 1. Pick the mode

| Arguments | Mode | Source |
|---|---|---|
| None | **Continue** | The handoff's next step (`HANDOFF.md`, or the file the project's `CLAUDE.md` names) |
| An agenda line or item name | **Bump** | That line in the project's queued-work file, and the file its arrow or pointer names |

In Bump mode, change neither the agenda's ranking nor the handoff. Only the user ranks, and the handoff stays as the record of the main thread. If the line can't be found, or two lines match, quote what you found and ask which one. In Continue mode, if there is no next step or it reads as undecided, quote it and ask; don't choose.

## 2. Read the project's prompt sources

- **The project's session kit,** if one exists: a file its `CLAUDE.md` names for opening sessions, or a `session-kit.md` at the root or one folder down. Take from it what this skill doesn't hold: the session prefix, the template's field labels, which skill runs the work, that skill's stop point, the model and effort, and how its arguments are written. Where the kit and a skill's own `SKILL.md` disagree, the skill wins.
- **The skill the next session will run,** if any: its arguments, its stop point, and what it already reads, so the prompt doesn't name those files again.
- **The source line** (the Next step, or the bumped line) and the one file it names. Beyond these, read only the agenda lines next to the source line and the open decision markers in the item's own folder (its plan, scoping and decisions log). Read nothing else to fill the template.

If the project has no kit, fill the template from the sources in step 2 alone and omit any field you can't fill. Don't invent a prefix or a model.

## 3. File first, then prompt

Before writing, look for anything the next session needs that exists only in this conversation: a ruling, a rejected approach, a warning, a figure. File each one in its home file now, by the project's rules (one that has no home goes to the handoff or homeless file; in Bump mode never to the handoff), and say which; the prompt then names that file. Ask first only where those rules want a go-ahead (an instruction file), or where you can't tell the home: then list it with the file and the wording you propose, and stop. Show no prompt until the answer, and don't put it in the prompt instead. A fact that lives only in a prompt is lost the first time the prompt isn't used.

## 4. Fill the template

When the next step is to open a session whose message is already written in a file (a staged run's `session-briefs.md`, say), name the file and the heading and show that message; write none of your own.

```
<Prefix>: <the task in a few words>

Goal: <the one outcome, in one sentence>
Item: <project or area folder> · <item> (one item; one agenda line)
Files in scope: <read first, whole> / <the only files written>
Acceptance: <what must be true at the end: files, checks, counts>
Leave alone: <neighbouring work this session doesn't touch>
Mine to rule: <open decisions; without a skill that has its own rule for them, the session works around them>
Stop point: <where the session stops; then the project's close>. Stop earlier only for: <a checkpoint, or a ruling the first step can't start without>, or anything that can't go on without me
Model: <only when not the project's default: e.g. Opus, medium>
```

- **Prefix:** only when the project's `CLAUDE.md` or kit requires one (the name of an area, say). Otherwise drop it and start with the task.
- **Goal:** one outcome, from the source line. If the line holds two outcomes, the prompt is for the first one; name the second under Leave alone. An outcome is something the session produces or rules; a check the first outcome depends on is part of it, not a second outcome. One skill run with one stop point is one outcome. When the outcome is the user's ruling, the Goal starts "Propose" or "Recommend" and names what the user will rule. When the outcome is a file or a change, it starts with that output's verb (Draft, Build, Apply, Record).
- **Item:** the source's item. If the next session has no item it can write to, name a proposed item marked "new", and open the session on a skill that creates one.
- **Files in scope:** the source line's file. In Continue mode name the handoff with it, unless the project's session brief already shows it to the next session. When the source's `Start with:` names something to read first, it comes first here. When a skill runs, name only what the skill doesn't already read, and don't shut out a write the skill has to make. Check that every path you name exists.
- **Acceptance:** the skill's own report covers its checks, so add only what goes beyond them. With no skill, take it from the source file's own done-condition; if it has none, leave the line out.
- **Leave alone:** the work next to this one (adjacent agenda lines, the next stage). Leave the line out when there is none.
- **Mine to rule:** every open decision marker in the item's own folder, each named by its number and a label of a few words. The prompt never resolves a marker. End the line: "Carry on with the work that rests on none of them, and name the work that rests on one." With a skill that has its own rule for open markers, end the line at the list. Leave the line out when there is none.
- **Stop point:** the skill's stop point from the kit or its `SKILL.md`, or the end of the stage. When the source's `Start with:` names a skill or model for a later outcome, it goes after "Next" here, with its model; the prompt opens on the first outcome. Then "Stop earlier only for:" and the stops wanted before that point: the skill's own checkpoints, and any marker under Mine to rule that the first step can't start without (with a skill that has its own rule for open markers, leave these to it). End it "or anything that can't go on without me"; with no stop to name, the sentence is "Stop earlier only for anything that can't go on without me."
- **Model:** from the source line's model tag; with no tag, from the kit. Where they disagree, the tag wins. Leave the line out when the session opens on the project's default. Effort written in a prompt changes nothing; the user sets it in the app before the first message.

## 5. Check before showing

- Every line points at a file or states the scope; none restates the handoff's Progress. A file's content appears only as an identifying label of a few words (a marker's number and name, a line's title).
- One item, one stop point.
- The step is still open. If a file the source names shows it already done, quote both and ask; don't show the prompt.
- No ruling, figure or warning appears that isn't in a file (step 3).
- Every path named exists.

## 6. Output

In chat, in this order:

1. One line: the mode and the source (`Continue, from HANDOFF.md ## Next step` or `Bump, from agenda line "..."`). Under it, one line for each thing filed in step 3: what, and in which file.
2. The filled template, or the message that was already written, in a fenced block.
3. If a skill runs, its command in its own fenced block, labelled "then, as its own message." A slash command runs only at the start of a message, so it can't share one with the prefix.
4. If there's a `Model:` line: "Set <model> at <effort> in the app before sending the first message."

Nothing else: no summary of the work done, no alternatives.

## Example

Bump mode, in a project whose kit gives each area a prefix and runs `/execute-plan` on the default model (so there's no `Model:` line), from the agenda line "Volunteer handbook ... /execute-plan the first draft":

> Bump, from agenda line "Volunteer handbook".

```
Garden: volunteer handbook, produce the first draft.

Goal: Draft and check the volunteer handbook.
Item: Community Garden · volunteer-handbook
Files in scope: none beyond what the skill reads / the item folder, and what the scoping lists outside it
Acceptance: the /execute-plan report, and a draft for each chapter in the outline
Leave alone: the review (/update-executed-plan runs it next, in a fresh session).
Mine to rule: markers 15 (who holds the keys), 16 (the rain-day rule) and 17 (printing and binding).
Stop point: drafts written and checked; commit; next is /update-executed-plan in a fresh session. Stop earlier only for: a checkpoint the scoping names, or anything that can't go on without me
```

Then, as its own message:

```
/execute-plan volunteer-handbook
```
