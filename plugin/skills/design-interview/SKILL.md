---
name: design-interview
description: "Narrows an open design decision by asking one question at a time, each chosen to eliminate options, with a running ruled-in / ruled-out tally. Use when a choice has many defensible options and the real constraints live in the user's head rather than in the files."
---

# Design interview

If `.claude/skill-notes/design-interview.md` exists in this project, read it now. Where the two differ, it wins.

A sequential narrowing method for choosing among many defensible options. Use it when the options are
enumerated but the constraints that eliminate them are not written down anywhere — they are in the
user's head, in the place where they work, in their week.

**Do not use it** when the files determine the answer (read them instead), when there are two options and
one is obviously better, or when the user is unattended and cannot answer. If the user asked for an
interview and the files decide it, give the answer and what decides it, and say what would reopen it.

**If the user hasn't asked for an interview,** and no skill that they started calls for one, offer it in one
line, with about how many questions it would take, and wait; without a yes, put the questions in one message.
Where a skill they started hands you a question, say so and begin.

---

## The shape

Open by saying how many questions you expect and that you will keep a running tally. Invite the user to
kill a bad question rather than spend a turn on it.

Then, per turn: **one question, with its stakes made explicit.** Never a widget, never a list of four
questions. One.

---

## Choosing the next question

Rank candidate questions by **how many options the answer eliminates**, not by what feels like the
natural next topic. Ask the highest-discrimination question first, even if it feels abrupt.

A good question has these properties:

- **Its answers point at different designs**, not different flavours of one design.
- **The user can actually answer it** from their own experience — about their work, their week, the
  people it is for — rather than from a field they are not expert in.
- **You cannot answer it yourself** from the files. If you can, do that instead and do not spend the turn.

Show the fork. State what each answer would commit them to and what it would cost, so the choice is
informed rather than a preference poll. Proposing a candidate answer alongside the question is fine;
choosing one silently is not.

---

## The tally

After each answer, before the next question, post a short running record:

- **Ruled in** — what survives, and as what role.
- **Ruled out** — what the answer eliminated, and why.
- **New requirement discovered** — constraints the answer created that nobody had named.
- **Still untouched** — what the interview has not reached yet.

The tally is not decoration. It is what lets the user see the reasoning accumulate and catch a wrong
elimination while it is still cheap to fix. It also stops you re-asking something already settled.

**Record a ruling when it is given.** Write the user's words and the date in the same turn, in the project's
record of decisions or, where it keeps none, in the file the ruling governs, so that a long interview loses
nothing.

**Reflect answers back before building on them.** When an answer reframes the problem, say the reframing
out loud and let the user correct it. Reframings are where the value is, and they are easy to get subtly
wrong.

---

## Watch for convergence

The best outcome is not that the user picks a branch you offered. It is that an answer **collapses a fork
you posed** — two requirements turn out to be one instrument, or a decision turns out to be a ranking
rather than a threshold. Say so explicitly when it happens, including that it beats the options you had
written. That is the interview earning its cost.

---

## The failure mode

**Loading the answer into the question.** If you write out the fork so completely that the user only has
to confirm it, you spent a turn to learn nothing. The symptom is an answer that
only agrees with you. A pick between real options is a ruling, however short, even a bare number.

When that happens, say so. Then fold that question into the write-up as a stated assumption to check,
rather than asking a second version of it. Such a yes isn't a ruling: rule nothing out on it, and write
it down as an assumption, never among the rulings: with the project's open decisions, where it keeps those,
else in the tally and the narrowed result.

---

## Stopping

Stop when the next question would refine rather than eliminate. Then produce the narrowed result, and in
it:

- **Report what was cut and why, with counts, before what survived.**
- Mark every remaining judgment call as an open decision rather than resolving it quietly. One that the project's
  own rules leave to you, decide and list.
- Say honestly which questions did real work and which did not.