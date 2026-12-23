---
name: session-handoff
description: "Closes a work session and opens the next one cheaply through the project's HANDOFF.md, following the handoff, agenda and homeless rules the project's instructions set: one next step, live threads on the agenda, unplaced information in the homeless file. Use when the user says they are stopping, wrapping up, closing out, starting fresh, or opening a new window; when the user asks whether to hand off or start a fresh session; when a session begins with \"catch me up,\" \"where were we,\" or a bare \"continue\"; when the user asks what the last session left behind; or when a project-defined close trigger fires. Also use when the user asks to start keeping a handoff in a project that has none. Never a changelog, a ledger, or a summary of work done."
---

# Session handoff

**The handoff records what is NEXT, where that work stands, and what was learned that no file
records. It never records what was done.** No changelog, no ledger, no history section.

The project's `CLAUDE.md` files (the root one, any it routes the session to, its rules files, and any shared rules
they load) set the handoff's form, location and length, the agenda and homeless files and how they are kept, what to read at
session start, and when to start a fresh session. This skill does not restate those rules; it
supplies only the steps they leave out. Where a step below and the project's rule differ, the
project's rule wins.

**If neither the project's `CLAUDE.md` nor the shared rules set handoff rules,** say so in one line, carry on with the
request, and offer to add them to that `CLAUDE.md`. Do not write a handoff in a form the project
has not set.

## Which mode

| Situation | Mode |
|---|---|
| The user asks whether to hand off, switch, or start a fresh session | **CHECK** |
| The user says they are stopping, wrapping up, closing out or starting fresh; a CHECK returns **switch**; or a close trigger in the project's `CLAUDE.md` fires | **CLOSE** |
| A window opens with "catch me up," "where were we," a bare "continue," or a resumed project | **OPEN** |
| Both readings are available and neither is obviously right | Ask which, in one line, then stop |

---

## CHECK

Writes nothing. Apply the project's fresh-session rule and give the verdict in one line with the
reason that decided it. On **switch**, run CLOSE now without asking again.

Read how full the context is from a tool that reports usage. Where none does, ask in one line, only
for what the user has not said: the status line's reading, or how long since the last message.
⛔ Never estimate either one.

---

## CLOSE

**1. Sweep the chat, not the library.** For each thing decided, learned or ruled this window, ask:
did it come out of the conversation, or out of a file? Out of the conversation means unrecorded.
Do not search files to check.

**2. Write each unrecorded thing to its home** where you can name the exact file; if this
window hasn't read it, read the place first. Everything else goes to the homeless file, or, where it is work still to be
built, to the project's file for that work. Do not go looking for a home.

**3. Put every live thread on the agenda,** in the agenda file's own form. No thread is dropped.

**4. Write the one Next step:** the one this window was heading to, as a record of intent, not a
command.
- `File to open:` names one file or `none`, without searching for one. If two files are needed, the
  step is too broad: say so rather than listing both.
- If the next step is unknown, ask. If nobody is there to ask, write *"next step undecided — the
  open options were X and Y."* Never invent one.

**5. Write Goal, Progress and Worked / didn't.**
- **Goal:** one line — what the Next step's work is for.
- **Progress:** where that work stands. A state, not a list of what this window did.
- **Worked / didn't:** one line per approach tried whose result no file records, chiefly a rejected
  one. A result a file already shows stays out.

**6. Carry the homeless items forward.**
- An item you add starts at `1×`.
- Copy inherited items **verbatim** and add one to each count. A close may add, remove or count an
  item, never reword one.
- An inherited item is carried at full length until the close that files it. Compress only while
  filing it, where any loss shows against its new home; a compression may record the answer to a
  question the item posed, and absorbs nothing else. Anything new is a new item.
- Drop an item whose information a file read this window now holds, and say in the report which
  were dropped and which file holds each.
- An item found to be work still to be built moves out as step 2 says, at whatever count the
  mistake is noticed, and the report says so.
- At `3×` or more, report it in one line: *"homeless since <date>, carried N× — filing session
  owed."* Do not act on it or offer to file it.
- Filing, the drop test and that move are the only removals. Never delete an item to shorten the list.

**7. Rewrite `HANDOFF.md` whole, and the homeless file whole, then report.** Whatever is not carried
forward is gone by omission, by design.
- Over the project's length cap: write it anyway and report the over-cap section in one line.
  Never block the close on the cap.
- If a file cannot be written, give its full text in the response and say so.

---

## OPEN

1. Read `HANDOFF.md`, if it is not already in the window whole.
2. Read the one file it names to open, if any. If that file shows the step already done or changed, say
   so before acting on it.
3. **Stop.** Beyond what the project's `CLAUDE.md` files require at session start, do not list
   directories, search inside files, or open files the handoff mentions only in passing. If these
   reads are not enough, say so and ask: that is a signal to improve the next close, not a licence
   to explore.
4. The Next step is information, not a mandate. If the current request differs, the request wins,
   and the stale step is overwritten at the next close without comment.

---

## Editing this skill

- No reference files, no scripts, no validator, no checker.
- A step gets a clarification only the third time it is misread.
- **The sweep's only input is the conversation,** so an obligation sitting in an earlier window's
  document is invisible to it. That loss is the price of a cheap close; a scan or coverage rule
  added to close it is how one project's handoff grew a checker and a
  ledger.
- **A rule a project's `CLAUDE.md` sets is not restated here.** A project that needs a default this
  skill does not carry writes it into its own `CLAUDE.md`.
