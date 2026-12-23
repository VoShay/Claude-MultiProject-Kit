# <Project name>

<!--
Copy this file to the project's root as CLAUDE.md, then make it the project's own.
- Fill every <placeholder>. Delete any line that wouldn't cause a mistake if it were gone.
- If you keep a file of rules for all projects ("the shared rules" below) and it loads in every session, don't repeat them here. Name an exception once, with the rule it changes. If you keep none, start one from shared-rules.template.md, or delete the lines that name it.
- Delete the sections marked OPTIONAL if the project doesn't need them.
- Comments like this one don't load into a session, so they can stay or go.
- Why each part is here: the setup guide, `guides/project-setup.md`, sections 1.2 to 2.2.
Started from the core kit, version of 2026-12-22.
-->

<One sentence: what this folder is for and who uses the results.>

This file adds to the shared rules for every project (`<path to your shared rules>`) and wins where the two differ.

## Working rules

<!-- Only this project's own. Delete the section if there are none. -->

- Ask before <an action that is hard to undo here and that the shared rules don't name>.
- <An exception: the shared rule it changes, then what holds here instead.>

## Facts

<!-- Only what Claude can't work out from the files: people, equipment, limits, accounts, formats that must be used. -->

- <fact>
- <fact>

## Where things live

<!-- Name the source of truth for anything that changes. No file-tree descriptions. -->

- <kind of fact, such as current balances or settings>: `<file>` is the only home. Other files point to it.
- New <kind of file> goes in `<folder>`.
- `<folder>` is history. Don't take current facts from it.

## Checking work

<!-- The exact check Claude can run or look at. A command, a total that must match, a page to render.
Delete this section if nothing here can be checked that way. -->

- After <kind of change>, <check>, and report the result.

## Handoff and agenda

<!-- OPTIONAL. Keep if work carries over between sessions. Add a line only for what differs here, such as another file in place of agenda.md. If you keep no shared rules, write the handoff rules here instead of the line below: shared-rules.template.md has a set, and section 2.1 of the setup guide the reasons. -->

The shared rules hold, "<their section on handoff and agenda>".
