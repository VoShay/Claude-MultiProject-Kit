# Security

Only the newest version is looked after.

**To report a weakness,** use **Report a vulnerability** under this repository's **Security** tab, which only the owner can read. Please don't open a public issue for it.

**What to look at first:** the plugin holds skill texts and a few Python scripts, in `plugin/skills/*/scripts/`. It has no hooks, no servers, no `bin` folder and no standing permission for any tool. Claude Code asks you before a script runs, unless your own settings allow it.
