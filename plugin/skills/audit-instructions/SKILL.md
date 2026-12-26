---
name: audit-instructions
description: "Checks whether an agent can follow a set of instructions. Audits a CLAUDE.md, AGENTS.md, SKILL.md, rules file, subagent profile, plan, process page or voice guide, whole or only its new lines: contradictions, dead pointers, rules that come too late, lost conditions and exceptions, steps that can't be done. Finds why a written rule was ignored. Also drafts a lighter or split version of a long skill or instruction file, made to drop no rule. Writes a review sheet or a draft, never installed instructions. Use when asked to audit, review, check, shorten, tighten, split or streamline agent instructions, a skill or a process, and for 'the file says X and you did Y', 'do these rules clash', 'is this file still true', 'what can go'; not for turning notes into rules, ordinary writing, code review, or looking up one thing in a file."
argument-hint: "<file or target>"
---

# Audit Instructions

If `.claude/skill-notes/audit-instructions.md` exists in this project, read it now. Where the two differ, it wins.

Good instructions make an agent do the right thing at the right moment. Each line can look right alone: the faults are in what a line needs, when it arrives, and what other files say.

| Asked for | Do |
|---|---|
| Review of existing instructions, or of new lines before install | "The checkup". Voice, tone or style guide: also `references/voice.md` |
| Shorter, tighter, lighter, split | `references/condense.md`, whole, before anything else |
| "It did X though the file says Y" | "When a rule was broken" |

## Rules for every use

- **Never write into the live instructions or change a source document.** Give a sheet of findings, or a condensed draft. The owner approves; applying them is a separate step, asked for separately. (Why: shown a finished block, an owner checks whether it is true, not whether an agent can follow it.)
- **Sheet:** `<item or source>-instructions-audit.md` in the work-item folder that the project's `CLAUDE.md` names, else `design/<item>/`; neither there: ask. A project's own stricter rule wins.
- **The owner decides:** every dropped or weakened rule; which side of a contradiction holds when no file settles it; anything that depends on their setting. Give a candidate and the reason, marked **NEEDS USER DECISION**. Never guess what they meant.
- **Quote** the exact words at fault, with file and section, from a read in this session. Not opened = "not checked".

**Before you report a checkup,** read this again:
- [ ] own findings written before the comparing reader's were opened; each of its entries taken in or withdrawn by name
- [ ] quotes checked; each change read against the lines around it for a lost condition, stop or exception
- [ ] no closed folder opened or listed; nothing live changed

## The checkup

Find what would make an agent go wrong, small faults included. A checkup doesn't make the file shorter, tidier or more uniform; only history moves out though it breaks nothing ("The sheet"). Skill over 18,000 characters below its front matter, or without its stops and last check on top: say so at the end, and offer to condense it. Two readers, since each finds what the other doesn't: you walk the target as the agent; a subagent compares it with the other files. The sheet needs both.

**1. Who reads it, and when.** Read the target once, only for this step; look for faults from step 4 on. Owner here: ask what has gone wrong lately; go on without waiting. Settle from the files:
   - **Agent:** who follows it (main session, or subagent and its `tools:` line), what makes it load, what is loaded beside it then.
   - **List of files it works by:** everything always loaded beside it (root `CLAUDE.md`, its imports, shared rules, rules files whose paths match); every file it sends the agent to; neighbour skills that do part of the same work.
   - **Older version:** if `git log --oneline --stat --follow -- <target>` shows a shortening or rewrite, save the version before the last such commit (`git show <commit>~1:<its path then, from the repository's root>`), with that commit's message, to a working file. Add it to the list as "older version".

**2. Start the comparing reader now, before you look for faults.** One subagent (Opus at medium, or Sonnet at high effort), in the background if you can choose. Prompt: "Read <this skill>/references/compare.md and follow it. Answer only: done, the path, the number of entries", plus the target, who follows it and when, the project's root, your list of files, a path to write to. Don't replace it by reading the files yourself: starting from the target shows what is there, not what was lost. Only if the tool refuses to start one: do that page yourself after your own findings are written, and say so in the sheet.

**3. Run** `python -I -X utf8 scripts/inventory.py <target> --root <project root>` (path relative to this skill). It lists names and script options that lead nowhere, rules-file path patterns that match no file (such a rule never loads), and lines with absolute words: places to look, not verdicts.
   - It reads only the target and the scripts it names, but lists the names of all the project's files. Folder closed to you (student work, private records), or only a list of files at hand: give it `--tree <file>` instead, one path a line, such as the output of `git ls-files -- . ":(exclude)<closed folder>"`.
   - Check by hand that each section, field or tool named in the text exists where it is said to.

**4. Read the target line by line.** Open every file a line sends the agent to (in a long file, the section needed), even if the comparing reader has it. For each line ask:
   - What output would break it, and is that what the owner wants every time?
   - Read alone, does it say when it applies, and to whom or what? Look twice at "he", "it" or "this".
   - Is it loaded and read **before the act** it governs?
   - Does anything else you have read say it differently?

   Note every fault as you meet it, small ones too. Look also for safeguards or checks that have never fired, and for history among the rules. Where the target has been in use, open what a few of its runs since the rule was written have left (records, logs, commits): what a rule asks for and isn't there, and what the runs write that no rule asks for.

**5. Walk it** in three real cases: the ordinary one; one that starts in the middle (second run, stop, return); one with something missing or refused. At each step ask:
   - What does it use, and which earlier step or file made it? Same name in both places?
   - Can this agent do it, with its tools, from what it sees? Can it know the fact it must state?
   - What ends it? For each "until" and "again": can the end always be reached, even if a check can't run or the owner says no?
   - What is already done, written or sent when a later line says stop, ask, or first?

   **Write your own findings to a file before you open the comparing reader's answer,** even if it came early: two readers who saw each other's list are one reader. A short list means steps 4 and 5 aren't done. No answer yet: wait for it; it comes by itself, so no loop that looks for its file.

**6. Merge the lists, then test each finding.** The comparing reader's entries, one by one:
   - Open both places each quotes.
   - Several cases or places under one limit: take each into the finding and its change by name, or withdraw it by name. A case dropped here is lost for good.
   - A judgment call it leaves open is an entry too.
   - "Tested and dropped" needs no answer, but look through it: take in a case that your own reading contradicts.

   Of each finding, yours and its, ask: *what has the agent read by the moment it acts, and would it still go wrong?* It has read the whole step or section, the files always loaded, and each file it was told to open by then. Withdraw it if
   - one of those places settles the point, and rightly: the next sentences, an exception beside the line, the file the line names, the shared rules on who wins;
   - a narrower file sets its own scope (says so; merely differing isn't enough), or the line is the project's stated exception to the general rule;
   - no careful agent would read it that way, or nothing would change for anyone;
   - the claim is false.

   **A place settles the point** only if the agent has read it by then **and** it names this case or says which line wins.
   - Same subject only, or a file the agent wasn't told to open by then: not settled.
   - Two places that contradict: settled only if one states its own scope (names its course, its task, or the rule it departs from), or one of them or the shared rules on who wins say which holds here. Having read both isn't enough.
   - You would have to guess which one the agent follows: not settled; the finding stays.

   Small real fault: stays, marked low. Two wrong acts: two findings, even on one line. Same wrong act in several places: one finding that names each. Fault that this agent runs into, but the change belongs in another file: a finding here, written for that file. Withdrawn: one line each in the sheet, with the place that settles it.

**7. Write the sheet** (below), then run `python -I -X utf8 scripts/check_quotes.py <sheet> --root <project root> --also <each shared file or folder outside it>`. It opens every text file under the root: name each closed folder with `--exclude <folder> ...`. It lists quotes that stand in no file or in another than the one named before them (mend them from the file), and what it couldn't check (compare by eye). It reads **Where:**, **Against:** and findings on one line; compare the old words under "Change" and "History to move" yourself. `NOT CHECKED` is no pass. Last, read each proposed change against the lines around it: does it lose a condition, a stop or an exception?

**Process** through several files (a chain of skills, a run with its briefs): walk the whole chain in step 5; look hardest at the handovers, what one part leaves and the next expects. **Skill:** also check `references/skill-format.md`.

## The sheet

```markdown
# Audit: <target>
Follows it: <which agent> | Loads: <when> | Not opened: <files>

## Needs user decision (N)
Numbered: the question, the facts, the real options with what each costs, the candidate in its exact words and why, and the finding it belongs to.

## Findings (N), worst first
### 1. [high|medium|low] <what goes wrong, in one line>
**Where:** <file, section>: "<exact words>" **Against:** <file, section>: "<exact words>"
**So:** in <case>, the agent would <wrong act>.
**Change:** "<the exact new words>", or what to move or cut, and where. <what it loses, or: loses nothing> While a decision is open: "none until decision N".

## History to move (N)
| The words that go, exactly | What stays in their place | To which file |

## Checked and sound
One line: what was walked and compared.

## Verification pass
Who compared the files, what that added, and that the quotes were checked.
Withdrawn: <finding, or case of one>: <the place that settles it>. One line each.
```

- **Worst first.** High: harm that is hard to notice or undo. Medium: a wrong result. Low: lost time, or a doubt the agent would probably settle rightly.
- **Smallest fix** that ends the fault, in the file's own style. It keeps each condition, stop and ask-first rule, or stands under "Needs user decision". Search for other copies of the words it changes; list them in the same row.
- **A fault that needs a decision stands in both lists,** each with the other's number: the fault under "Findings", question and candidate under "Needs user decision". A question that is no fault: decisions only.
- **Cut** a line only when it is dead, when another line covers it (quote that line), or when nobody can say what fails without it (the owner's call).
  - Before you call a rule dead, find its origin: `git blame -L <line>,<line> <file>`, then that commit's message. Nothing shows it: say so in the finding, and don't cut for that alone.
  - A safeguard that never fired has nothing to catch yet, has lost what it guarded, or is preventing what it was made for. Only its origin tells which.
- **History moves out; the reason stays.** A rule keeps its why, in half a sentence. What stands behind it goes word for word to a record beside the file: when it was ruled, by whom, in which words; trials and their figures; what it replaced.
  - Record: the one the project uses, else `<file>-history.md`. The live file needs no line for each move.
  - Not history, even with a date or figure: a limit, a deadline, a rule that ends on a day, how sure a rule is, an example that shows how to follow it.
  - These rows are no findings. None for a file whose job is to be the record: a log, a list of decisions, a plan.
- State the number of cases behind a claim. Whether a rule *is* ignored needs observed runs; a file shows only that it could be.

Tell the user what was found and what they must decide, worst first; how many words the target has now and would have with every change; and which low findings aren't worth the words they add. The sheet holds the rest.

## When a rule was broken

Don't add a line. Find the one that should have caught it, and report which is true:

1. **There is none.** Propose one.
2. **It can't be checked, or lacks its condition.** Propose the rewrite, in its place.
3. **It is sound and was ignored.** Look, in order, for: a rule that says otherwise; a place where it loads too late; another layer that decides this (the app's own instructions, a user-level skill, a coordinator's brief); a file so long that it is lost. None fits: say that a check at the moment of the act may be needed, where the harm is hard to notice or undo.

## When approved rows are applied

- After narrowing a rule, read the rules around it: they may have leaned on the wider one.
- Before replacing a section, read it again: it may have grown.
- Then compare old and new by script, and account for every line that is gone.
