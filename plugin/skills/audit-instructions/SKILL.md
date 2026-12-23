---
name: audit-instructions
description: "Checks whether an agent can follow a set of instructions. Audits a CLAUDE.md, AGENTS.md, SKILL.md, rules file, subagent profile, plan, process page or voice guide, whole or only its new lines: contradictions, dead pointers, rules that come too late, lost conditions and exceptions, steps that can't be done. Writes a review sheet, never installed instructions. Use when asked to audit, review, check, tighten or streamline agent instructions, a skill or a process; not for turning notes into rules, ordinary writing, code review, or a question about what a file says."
argument-hint: "<file or target>"
---

# Audit Instructions

An instruction is good when an agent that follows it does the right thing at the right moment. Reading it for sense doesn't show that: each line looks right alone. The faults that matter are in what a line needs, when it arrives, and what other files say.

| Asked for | Do |
|---|---|
| A review of instructions that exist, or of new lines before they are installed | "The checkup", below. For a voice, tone or style guide, read `references/voice.md` too |
| "It did X though the file says Y" | "When a rule was broken", below |

## Rules for every use

- **Never write into the live instructions, and never change a source document.** Give a sheet of findings; the owner approves rows; applying them is a separate step, asked for separately. *A clean finished block gets checked for whether it is true, not for whether it can be followed.*
- **The sheet goes** in the project's work-item folder: the one its `CLAUDE.md` names, else `design/<item>/`; if there is neither, ask. Name it `<item or source>-instructions-audit.md`. A project's own stricter rule wins.
- **The owner decides** every dropped or weakened rule, which side of a contradiction holds when nothing in the files settles it, and anything that depends on their setting. Give a candidate and the reason, marked **NEEDS USER DECISION**. Never settle one by guessing what they meant.
- **A finding quotes** the words at fault, exactly, with file and section, from a read in this session. What you didn't open is "not checked".

## The checkup

Find what would make an agent go wrong, small faults included. Not: make the file shorter, tidier or more uniform. Two readers work side by side, since each finds what the other doesn't: you walk the target as the agent; a subagent compares it with the other files. The sheet needs both.

**1. Who reads it, and when.** Read the target through once, only to answer this step; the search for faults starts at step 4. Settle from the files: which agent follows the target (a main session, a subagent and its `tools:` line), what makes it load, and what is loaded beside it at that moment. If the owner is here, ask what has gone wrong lately, and go on without waiting. List the files it works by: everything always loaded beside it (the root `CLAUDE.md`, files it imports, shared rules, rules files whose paths match), every file it sends the agent to, and neighbour skills that do a part of the same work.

**2. Start the comparing reader now, before you look for faults yourself.** One subagent (Opus at medium, or Sonnet at high effort), in the background if the tool lets you choose: "Read <this skill>/references/compare.md and follow it. Answer only: done, the path, the number of entries", with the target, who follows it and when, the project's root, your list of files, and a path to write to. Its findings stand in that file, so its answer gives none away, whether it comes early or holds you up until it is there. Reading the files yourself doesn't replace it: whoever starts from the target sees what is there, not what was lost. Only if the tool refuses to start one, do that page yourself, after your own findings are written down, and say so in the sheet.

**3. Run** `python -I -X utf8 scripts/inventory.py <target> --root <project root>` (the path is relative to this skill). It opens the target and the scripts that it names, but lists the names of all the project's files; where a folder is closed to you (student work, private records), or you have only a list of the files, give it `--tree <file>` instead, one path a line, such as the output of `git ls-files -- . ":(exclude)<closed folder>"`. It lists names and script options that lead nowhere, and lines with absolute words: places to look, not verdicts. Check by hand what it can't: that a section, a field or a tool named in the text exists where it is said to.

**4. Read the target line by line,** with the files it names open: at each line that sends the agent to a file, open it yourself, a long one at the section that the line needs, also when the comparing reader has it on its list. For each line: what output would break it, and is that what the owner wants every time? Is it loaded and read **before the act** it governs? Does anything else you have read say it differently? Note every fault as you meet it, small ones too. Look also for a safeguard or check that has never fired.

**5. Walk it** in three real cases: the ordinary one; one that starts in the middle (a second run, a stop, a return); one where something is missing or refused. At each step ask:
   - What does it use, and which earlier step or file made it? Is that name the same in both places?
   - Can this agent do it, with its tools, from what it can see? Can it know the fact that it is asked to state?
   - What ends it? For each "until" and "again": can the end always be reached, also when a check can't run or the owner says no?
   - What has already been done, written or sent when a later line says stop, ask, or first?

   **Write your own findings to a file before you open the comparing reader's answer,** also when it comes back early. Two readers who have seen each other's list are one reader; a short list of your own means that steps 4 and 5 aren't done. If its answer isn't there when your list is written, wait for it.

**6. Put the two lists together, then test each finding.** Go through the comparing reader's entries one by one, and open both places that each quotes. An entry often lists several cases or places under one limit: each of them goes into the finding and its change by name, or is withdrawn by name. A case dropped here is lost for good, since nobody else will see that list. A judgment call that it leaves open is an entry like the others. Its "Tested and dropped" list needs no answer from you: look through it only for a case that your own reading contradicts, and take that one in. Then ask of each finding, yours and its: *what has the agent read by the moment it acts, and would it still go wrong?* It has read the whole step or section, not one line; the files always loaded; and each file that it has been told to open by then. Withdraw a finding if
   - one of those places settles the point, and rightly: the next sentences, an exception beside the line, the file the line itself names, the shared rules on who wins;
   - a narrower file sets its own scope, or a line is the project's stated exception to the general rule;
   - it takes a reading that no careful agent would make, or nothing would change for anyone;
   - the claim is false.

   **A place settles the point** if the agent has read it by then and it answers this very case: it names the case, or it says which of the two lines wins. A place that only treats the same subject settles nothing, nor does one that the agent hasn't been told to open by then. **Two places that say opposite things don't settle each other** unless one of them sets its own scope, or one of them or the shared rules on who wins say which holds here: that the agent has read both isn't enough. A file sets its own scope only where it says so: it names its course or task, or the rule it departs from. One that merely differs doesn't, and the finding stays. If you have to guess which one it would follow, it isn't settled. Those findings stay. So does a small real fault, marked low. Two wrong acts are two findings, even on one line; the same wrong act in several places is one finding that names each place. A fault that this target's agent runs into is a finding here, also when the change belongs in another file: write it for that file. List what you withdrew in the sheet, one line each with the place that settles it.

**7. Write the sheet** (below), then run `python -I -X utf8 scripts/check_quotes.py <sheet> --root <project root> --also <each shared file or folder outside it>`. It opens every text file under the root, so name each folder that is closed to you: `--exclude <folder> ...`. It lists each quote that stands in no file, or in another file than the one named before it, and what it couldn't check: compare those by eye. Mend the quotes from the file. Last, read each proposed change once more against the lines around it: does it lose a condition, a stop or an exception?

For a **process** that runs through several files (a chain of skills, a run with its briefs), walk the whole chain in step 5 and look hardest at the handovers: what one part leaves, and what the next expects to find. For a **skill**, also check `references/skill-format.md`.

## The sheet

```markdown
# Audit: <target>
Follows it: <which agent> | Loads: <when> | Not opened: <files>

## Needs user decision (N)
Numbered: the question, the facts, the candidate in its exact words and why, and the finding it belongs to.

## Findings (N), worst first
### 1. [high|medium|low] <what goes wrong, in one line>
**Where:** <file, section>: "<exact words>" **Against:** <file, section>: "<exact words>"
**So:** in <case>, the agent would <wrong act>.
**Change:** "<the exact new words>", or what to move or cut, and where. <what it loses, or: loses nothing> While a decision is open: "none until decision N".

## Checked and sound
One line: what was walked and compared.

## Verification pass
Who compared the files, what that added, and that the quotes were checked.
Withdrawn: <finding, or case of one>: <the place that settles it>. One line each.
```

- **Worst first:** harm that is hard to notice or undo is high; a wrong result, medium; lost time or a doubt that the agent would probably settle rightly, low.
- **Every fix is the smallest one** that ends the fault, in the file's own style. It keeps each condition, stop and ask-first rule, or stands under "Needs user decision". Search for other copies of the words it changes, and list them in the same row.
- **A fault that needs a decision stands in both lists:** the fault under "Findings", the question and the candidate under "Needs user decision", each with the other's number. A question that is no fault stands under the decisions only.
- **Cut** a line only when it is dead, when another line covers it (quote that line), or when nobody can say what fails without it. The last kind is the owner's call. Before you call a rule dead, look up where it came from: `git blame -L <line>,<line> <file>`, then that commit's message; if nothing shows it, say so in the finding, and don't cut for that alone. A safeguard that has never fired has nothing to catch yet, or has lost what it guarded, or is preventing what it was made for: they look the same, and only its origin tells them apart.
- State the number of cases behind a claim. Whether a rule *is* ignored needs observed runs; a file shows only that it could be.

Tell the user what was found and what they must decide, the worst first. The sheet holds the rest.

## When a rule was broken

Don't add a line. Find the one that should have caught it, and report which is true:

1. **There is none.** Propose one.
2. **It can't be checked, or lacks its condition.** Propose the rewrite, in its place.
3. **It is sound and was ignored.** Look, in order, for: a rule that says otherwise; a place where it loads too late; another layer that decides this (the app's own instructions, a user-level skill, a coordinator's brief); a file so long that it is lost. If none fits, say that a check at the moment of the act may be needed, where the harm is hard to notice or undo.

## When approved rows are applied

After narrowing a rule, read the rules around it: they may have leaned on the wider one. Before replacing a section, read it again: it may have grown since. Then compare old and new by script, and account for every line that is gone.
