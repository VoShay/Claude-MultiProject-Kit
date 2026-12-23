# Where a thing goes, and when it is there

Behaviour of Claude Code as documented or seen in December 2026: check what a plan rests on.

| Place | There when | Right for | Wrong for |
|---|---|---|---|
| `CLAUDE.md` in the project root, or above it | From the start, whole; the root's own is back after a compaction (for one above it the documentation doesn't say) | What every session needs: facts nobody could infer, always and never, "before X, read Y" | Steps for one kind of task; what one folder needs |
| `CLAUDE.md` in a subfolder | Once a file there is read or edited with the file tools | What only that folder's work needs | A rule that must be known before the first write there; work done by a script |
| `.claude/rules/*.md` without `paths:` | From the start; back after a compaction | What every session needs, on one subject | Saving room: it saves none |
| `.claude/rules/*.md` with `paths:` | Once a matching file is read or edited; seen to arrive after a first write to an unread file, and never for a script | A limit tied to kinds of files spread over folders | The only copy of a rule that must always hold |
| A file imported with `@` | With the file that imports it | One text used by several projects | Saving room: it saves none |
| Skill: name and description | From the start, unless model use is switched off | The moment and the words that call for it | Steps: some agents follow the summary and don't open the skill |
| Skill: body | Once called; after a compaction only about the first 5,000 tokens | A procedure of several steps, needed sometimes | What must hold when the skill wasn't called |
| Skill: files beside it | When a step says to read them | Detail for one branch, tables, forms | What every run needs |
| `.claude/skill-notes/<skill>.md` | When that shared skill runs, if its page says to read it | What one project changes in a shared skill | What every project should get; a skill whose page doesn't read it |
| Reference file | When something sends the agent there | Facts to look up | Anything with no pointer at the moment of need |
| Subagent profile, or its brief | For that subagent only | One closed job | Assuming that it knows the project's rules: put them in the brief |
| Script | When run; only its output is read | What a program can do or decide: counts, form, links, copies | Judgment |
| Hook, permission rule | Every time, whatever the agent has read | Harm that is hard to notice or undo | Preferences |
| Memory | One line each at the start, the text when opened | How the user likes to work, learned in talk | Project facts; rules that must hold |
| Record of decisions | When opened | What was ruled, when and why | What holds now: that stands in the file it governs |

**An edit** to a `CLAUDE.md` reaches new sessions, and an open one after `/clear` or a compaction. An edit to a skill reaches an open session at the skill's next call.

**Folders:** split by who works there and what is loaded for it, not by kind of document. A folder that needs a sentence to explain what goes in it needs that sentence in the file that is read first. Moving files breaks pointers: search for each old path, in scripts and skills too. An empty folder made for later isn't made.
