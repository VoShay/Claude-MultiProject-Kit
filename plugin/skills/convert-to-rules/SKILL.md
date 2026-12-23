---
name: convert-to-rules
description: "Turns something written to inform (a report, research, review findings, meeting notes, a run of corrections, a list of decisions) into rules, facts and procedures that an agent can follow, without losing their conditions, exceptions and doubts. Use when the user wants what a text says to change how Claude works from now on: 'turn this report into rules', 'what should we change because of this research', 'I keep correcting you on this, write it down properly', 'put these findings into CLAUDE.md or a skill'. Writes a sheet of proposed lines, never installed instructions. Not for checking instructions that exist (audit-instructions), laying out a new skill or folder with no source text, or a summary."
argument-hint: "<source file, or the corrections meant> [for <project or file>]"
---

# Convert to Rules

If `.claude/skill-notes/convert-to-rules.md` exists in this project, read it now. Where the two differ, it wins.

A report is written to be true; a rule is written to be followed at one moment by someone who hasn't read the report. What goes wrong between the two is seldom the main point. It is the condition in the side clause, the exception two pages on, the "about", the "in one case": they fall away, and a finding with limits becomes an order without any. The opposite fault is as common: a number, a step or a "never" that the source doesn't hold, put in because the line looked bare without it.

**Rules for every use**

- **Propose, never install.** Write a sheet; change no live instruction and no source. The owner approves lines; installing is a separate step. Asked for a block to paste, give the sheet first and make the block from the approved lines. A line whose question is still open isn't installed.
- **The sheet goes** in the project's work-item folder (the one its `CLAUDE.md` names, else `design/<item>/`; if there is neither, ask), named `<source>-convert.md`. A project's stricter rule wins.
- **The owner decides** what depends on their setting, taste or risk, what an existing rule loses, and which of two sources wins when neither says. Give the question, a candidate in its exact words, and why: **NEEDS USER DECISION**. What the source or the project's files settle isn't asked, nor is whether to take over a finding that you were asked to convert: the owner answers that by approving the line. What the source itself asks the owner stays a question: its candidate stands under the decisions, never among the proposed lines. Before you ask, try to strike the question; if only one answer agrees with both texts, write that one.

**Before you report,** read this again:
- [ ] source listed to its end, then gone through once more for the small words
- [ ] each number, step, "always" and exception stands in the source or the project's files, or is marked as yours
- [ ] the comparing reader had the list of what was left out; each of its entries opened in the source
- [ ] nothing live changed

## The steps

**1. Learn where the rules will live.** Before the source, read what the project says already on its subject, and settle: who will follow the lines (main session, subagent, a script's user), what is loaded when, and which file owns the subject. A point that the project holds already needs no line. A point that it holds differently is a change to that line, or a question. A question on the subject that already waits for the owner is named in the sheet, not asked twice.

**2. List what the source says, to its end, before writing any rule.** Work through it in order, footnotes, tables and "limits" sections included, and write a numbered list to a file beside the sheet: the exact words; who or what they cover; the condition, exception and number; and **how sure**: the owner's order, measured (how many cases), a maker's advice, one case, a guess. One point an entry: a sentence with two claims makes two. Then go through the source once more for the small words alone, *unless, except, only, if, until, about, up to, at least, may, not tested, so far*, and see that each one is in the list.

   **A source that isn't a file** (pasted, or said in the chat) is first written to one beside the sheet, word for word and in order. That file is the source from here on.

   *A run of corrections or rulings:* collect the earlier ones too, from this chat, the memory notes and the project's record of decisions; say in the sheet where you looked, and count only those you found. A later one changes an earlier one. For each, ask what **kind** of thing was wrong, not only which thing.

   **If the agent can open the source at the moment it acts,** because it is a file here and what it says stays true, one line may do: when to open it, and its path. Rules are then needed only for what must hold without opening it, where a breach does harm that nobody notices at once. Don't stop to ask: convert, and set that line first under "Needs user decision", with the proposed lines that it would replace.

**3. Decide what each entry becomes.** Most of a report becomes nothing. But a report often speaks of more than one moment of the same work: making the thing, checking it, reading its results, reporting them. A point about a moment that the request didn't name isn't left out for that; it gets its own home.

| It is | Test | Becomes |
|---|---|---|
| A rule | One sentence says what would break it, and breaking it would do harm here | A line in the file that is loaded when it applies |
| A check | A script or a setting can see the breach, and the breach does harm that is hard to notice or undo | A check, under "Needs user decision": what it looks at, what it lets through, what it does on a breach. The line stands until the check runs |
| A fact | Can't be broken; the agent needs it and couldn't guess it | A line in that file, with its date if it can change |
| A procedure | Several steps, needed sometimes | A skill or a page of its own, whole, one act a step, each check one that someone else could see pass or fail; the instruction file gets one line on when to open it |
| An aim | Nothing would break it: "clear", "engaging" | A property that can be seen in the output, as a candidate for the owner; if none suggests itself, "Left out", named as an aim |
| A reason | Says why | Half a sentence beside its rule, if it would stop someone undoing it |
| Nothing | A guess; a finding about people, tools or versions that aren't these; a task done once; what the project holds already (name the place); what the source itself drops or corrects; what an agent does unasked | "Left out", with the reason |

**4. Write each line afresh from the list, not from the source's sentences.**

- **When, then what, then the limit, in one line.** It will be read alone, by someone in the middle of a task: its condition, its exception and its number stand in the same line. No "this" that needs the line before.
- **About 35 words, and one act.** Count them. Over 45, take out, in this order: where the finding comes from, the second example, what the file or its heading says already, a reason that wouldn't stop anyone undoing the rule. Still over: two acts make two lines; one act stays one line, however long. The condition, the exception, the number and a reason that guards the rule are never what goes.
- **A condition that the agent can see** at the moment of the act: something in the file, in the request, in a tool's answer. If the source's own condition can't be seen or measured, use the sign that the source gives for it; if it gives none, keep the condition in a few plain words, say "estimate", and tell the owner in the sheet.
- **Keep the source's strength.** An order becomes "never" or "always". A finding becomes a default ("by default", "aim for", "unless" with what the source says overrides it). Who was studied, how many and when stands in the sheet, under "From"; it goes in the line only if the agent would act differently for knowing it. "May" doesn't become "does", nor "most" "all", nor "in the two files tested" "everywhere".
- **A hedge hides one of three things.** A condition: write it out. A doubt about the finding: keep it, as above. Politeness: drop it. Where the source says "where appropriate" and never says where, that is a question for the owner; don't make up the threshold.
- **Add nothing.** Each number, name, step and "always" stands in the source or the project's files. A gap that you fill yourself is marked as yours, under the decisions. **An exception that neither text makes is an addition too,** also when you write it because two of your own lines pull against each other: narrow one of them to what its source covers. If both cover the same case, ask the owner, with a candidate.
- **Don't repeat a rule that exists** inside a new line. The copy says it a little narrower or wider, and then there are two.
- **A correction becomes the rule for its kind,** named as a kind, with the corrected case as the example, and where it stops: "In student pages, no figure that isn't in the source (a made-up average score was the case); planning notes may estimate, marked so." How far the kind reaches is a guess from few cases: say how many there were, and ask if a wider or narrower reading would change what the agent does.
- **Few lines.** Two entries that call for the same act at the same moment make one line. But don't fold away a condition to get there: two lines are better than one that is wrong in a case.

**5. Give each line its home:** the file that is loaded *before* the act it governs, and that owns the subject. What loads when: `references/places.md`. Where a line there says part of it, propose the change to that line, old words and new, not a neighbour for it. The same when the source shows a case that a line there would catch and doesn't mean: that is a limit of the old line, not something to leave out.

**6. Try the lines.** For each rule think of three moments: one where it applies; one where its exception or limit decides; one that looks like it and isn't. With only the line in hand, would the agent do right in all three? Mend the line, not the example.

**7. Have it compared both ways.** One subagent that hasn't seen your reasoning (Opus at medium, or Sonnet at high effort) gets the source, the setting (what the project says already), the files whose lines change, your proposed lines, the procedures and the candidates for the owner, the list of what you left out and why (write it before this step), a path beside the sheet to write to, and `references/compare-source.md`. Open each point that it raises in the source yourself; take it in, or say in the sheet why not. If no subagent can be started, do that page yourself, last, from the source and not from your list.

**8. Write the sheet,** and tell the user what they must decide, what was left out that they might miss, and how many lines there are.

```markdown
# From <source> to rules: <project>
Followed by: <which agent> | Not opened: <files>

## Needs user decision (N)
Numbered: the question, the facts, the real options with what each costs, the candidate in its exact words and why, the line it belongs to.

## Proposed lines (N), first the one whose unnoticed breach does most harm, however seldom it applies
| # | The exact words | Home, and when it loads | From (exact words, section; how sure) | What breaks it |
Changes to existing lines show old and new.

## Procedures
Name, trigger, all steps in their exact words, and the line that sends an agent there.

## Left out
One line each: what, and why.

## Checked
Who compared it with the source and what that changed. Only where a fault in a line would be hard to notice or undo: two or three cases for a fresh session to try the lines on; a case doesn't name the rule that it tests.
```

## What comes next

- **Before anything is installed,** the skill `audit-instructions` looks at the approved lines beside the files they join. This skill has compared them with their source only.
- **Several skills, a new folder, or a choice about what loads when:** settle that layout first, with the sheet as its input: for a large one, offer the user a `core:make-plan` run, which starts only on their word; else a short plan that the owner rules on. One procedure for one skill is written here, whole, in the form that `audit-instructions` describes in `references/skill-format.md`.
- **A text about how to write** (voice, tone): a tone line can't be broken and may still be the content. Keep it if an example pair carries it, and let the owner choose the pair. It becomes a number only if the owner says that the number is what they mean. Banned words and formats are ordinary rules.
- **A correction that a line in a file already covers** is no conversion, alone or within a run: `audit-instructions`, "When a rule was broken". The rest of the run is converted here, and the sheet names which went where.
- **A report and the rules made from it:** `audit-instructions` checks the rules; the report shows what was meant.
