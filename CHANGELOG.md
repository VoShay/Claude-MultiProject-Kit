# What changed

The number is the `version` in `plugin/.claude-plugin/plugin.json`.

## 0.10.0

- **New: `/core:convert-to-rules`.** It turns a report, notes or a run of corrections into proposed rules. In its test it kept more of what a text says than a plain request did; agents that then worked by the rules did about equally well with both. Its text was mended after the test and not tested again.
- **`/core:audit-instructions`** can also draft a lighter version of a long skill or instruction file, and is made to drop no rule: compare the two before you use it. It lists path patterns in rules files that match nothing, and proposes to move history out of the rules.
- **`/core:make-plan` and `/core:staged-run`** open with what they must never do, and keep the rest on pages that are read when they are needed.
- **New page:** [the system on one page](guides/system-map.md).
- The rules template has a line on checking a new skill before it is installed. The one shell script keeps its line ends on Windows.

## 0.9.0

The first public version: eleven skills, three guides and the templates. Every skill was tried on test cases; only `audit-instructions` was compared at length with a plain request. Not tried yet: a Mac, Linux and the claude.ai chat.
