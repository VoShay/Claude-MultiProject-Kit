# Skill format

Read when the target is a skill. Format and content are separate: a skill can pass one and fail the other. A fault here is a finding only if it stops the skill from loading, being chosen or being read.

- **`name`:** at most 64 characters, lowercase letters, numbers and single hyphens; the same as its folder; without "anthropic" or "claude".
- **`description`:** at most 1024 characters, no XML tags, third person. Says what it does **and** when to use it, in words a user would type, and what it is not for where a neighbour skill is close. Lay it beside the descriptions of the other skills that this agent sees: a request that two of them claim needs a word in one that sends it to the other. It is read to choose a skill, so urgent wording ("use whenever") is right here, and in the body isn't.
- **Other fields** (`allowed-tools`, `argument-hint`, `disable-model-invocation`, `metadata`): check them against the harness's own documentation. What that documentation doesn't settle goes in the sheet as a question. With `disable-model-invocation`, no other skill or agent can call it.
- **Body:** under 500 lines. After a compaction only about the first 5,000 tokens come back, so what must hold all through stands near the top.
- **Other files:** one step away from `SKILL.md`, not chained; each named there with when to read it; contents at the top of one over 100 lines. A script is named with its full command.
- **Package:** `SKILL.md` at the root of the skill's folder; a ZIP holds that folder and no extra level. A mirrored copy matches its source.
