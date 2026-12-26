# Claude MultiProject Kit

Skills, guides, and templates for running multiple projects out of one unified system. It is made for [Claude Code](https://code.claude.com/docs/en/overview): one set of rules and skills that all your projects share, what carries over from one session to the next, how a large piece of work is planned and reviewed, and how to check that Claude's instructions can be followed.

**Want the whole of it at a glance?** [The system on one page](guides/system-map.md) says in a sentence what each part does.

It is for people who keep coming back to the same folder, whether it holds code, a course, research or a set of documents. You don't have to be a programmer.

**An example.** Your `CLAUDE.md` has a few rules for handing over; [the rules template](templates/project/shared-rules.template.md) holds a set. You stop for the day and type `/core:session-handoff`. Claude writes one page that holds the next step and where that work stands, and puts every other open thread on a list. Tomorrow you open a new session, type "continue", and it reads that page and the one file it names.

## Install

You need [Claude Code](https://code.claude.com/docs/en/setup), in a terminal or in the Code tab of the desktop app, and [Git](https://git-scm.com) for the first way below and for `staged-run`. Two of the skills run small scripts, which need Python 3.9 or newer (tried on 3.12).

In a terminal, one line at a time. The desktop app has a terminal too: in the Code tab press `` Ctrl+` ``. If `claude` isn't found there, [install Claude Code](https://code.claude.com/docs/en/setup) first.

```
claude plugin marketplace add https://github.com/VoShay/Claude-MultiProject-Kit.git
claude plugin install core@multiproject-kit
```

`core` is the plugin, `multiproject-kit` the catalog it comes from. Start a new session and type `/core`. The skills should be in the list. `claude plugin list` should show `core@multiproject-kit` as enabled.

**Without Git:** download this page as a ZIP (**Code > Download ZIP**), unpack it to a folder that you will keep, and find the folder that holds `README.md`: unpacking often puts one folder inside another. Give that folder's full path, in quotes, in the first line in place of the address.

**Neither way updates by itself.** For the first, see "Update, switch off, remove". For the ZIP, download it again, replace what is in the folder, and start a new session.

## The first thing to try

Open a session in a folder that has a `CLAUDE.md`, and type:

```
/core:audit-instructions CLAUDE.md
```

Claude reads the file as the one who has to follow it, and has a second reader compare it with your other instruction files. You get a page of findings: what would go wrong, in which case, and the smallest change that ends it. It changes nothing in the file. It may first ask where to put the page. It uses a fair amount of your limit on a long file.

No `CLAUDE.md` yet? Start with [the setup guide](guides/project-setup.md), "Pick your step". It tells you what you can leave out.

**Several projects?** Put the rules they share in one file, which every session then loads: [the rules template](templates/project/shared-rules.template.md) says how. A project's own `CLAUDE.md` holds only what differs.

## What is in it

| Skill | Use it to |
|---|---|
| `/core:session-handoff` | Close a session and open the next one. It follows the handoff rules in your own instructions; [the rules template](templates/project/shared-rules.template.md) has a set |
| `/core:next-session-prompt` | Write the opening message for the next session |
| `/core:audit-instructions` | Check a `CLAUDE.md`, a skill or a process page for what an agent would get wrong, or draft a lighter version of a long one |
| `/core:convert-to-rules` | Turn a report, notes or a run of corrections into rules, without losing their conditions |
| `/core:design-interview` | Narrow one open decision, a question at a time |
| `/core:make-plan` | Plan a piece of work: an interview, then a specification and a first review |
| `/core:review-plan`, `/core:update-plan` | Review that specification again, and apply the findings |
| `/core:execute-plan` | Produce the planned work as drafts, stage by stage |
| `/core:review-executed-plan`, `/core:update-executed-plan` | Review the drafts against the plan, mend them, and install them when you say so |
| `/core:staged-run` | Have one session start, pace and check several others. For large jobs only |

The short names work too, such as `/make-plan`, unless your project has a skill of its own with that name: then that one runs.

| Guide | About |
|---|---|
| [Setting up a project folder](guides/project-setup.md) | Six steps, from any folder to a heavily automated one. Stop at the first that covers yours |
| [Running trials](guides/trials.md) | Trying changes and keeping what works |
| [Staged runs](guides/staged-runs.md) | One session that leads several others |

[Templates](templates/README.md) are what the guides tell you to copy. The guides and templates aren't part of the installed plugin: read them here, or in the folder you downloaded.

**Your own rules win.** To change how a skill works in one project, write a file `.claude/skill-notes/<skill>.md` there; the six planning skills share one, `plan-skills.md`. `session-handoff` follows the project's `CLAUDE.md` instead.

## What it touches

- **Nothing starts by itself.** There are no hooks, no servers and no background programs. Claude may choose a skill when your request fits it; you can also type its name.
- **The skills write files in your project:** handoffs, plans, drafts, review pages. The planning skills commit to git only where your own rules say so.
- **`staged-run` does more by itself.** It always commits: its own records as it goes, and in a run that changes files, each session's work. It starts other sessions once you have approved its plan, with the model and the permission mode that the plan names. Its page for you, the run board, goes online as a private claude.ai page that only you can open, or stays a file on your computer where Claude has no tool to publish it; your yes to the plan covers it. In the desktop app it also names, pins and files its sessions in the sidebar. Merging, publishing anything else and deleting wait for your yes, unless the plan you approved says otherwise. It archives a session that it started once nothing is left for it to do. It was used in the desktop app; where Claude has no tool to start sessions, you open them by hand.
- **The scripts** use Python's own library and don't go online. One writes a copy of a project to a folder you name. One joins the text files of a run board into a web page beside them. Two read the records that Claude Code keeps of your sessions on your computer, to check what a run did. The rest only read the project.
- **To look before you install,** download the ZIP and run `claude --plugin-dir "<the folder that holds README.md>/plugin" plugin details core`. It lists what is in the plugin and what it adds to each session, and installs nothing.

## What it doesn't do

- It doesn't make Claude right. The skills ask for sources and checks, and you still have to look.
- It doesn't replace your judgment: what the files don't settle comes back to you as a question. That is more questions than you may be used to.
- It isn't cheap. The skills' descriptions add roughly 1,100 to 1,500 tokens to every session (Claude Code's own estimates, December 2026). A plan with its reviews takes several sessions, and a staged run can use a large part of a week's limit. For one small task, just ask Claude.
- **It was made and used on one Windows PC,** with Claude Code 2.1.354 in December 2026. Nobody has tried it on a Mac or in the claude.ai chat. On Linux, one reader has run the scripts of 0.10.1; the skills haven't been tried there. The scripts are called with `python`. A Mac usually has only `python3`: tell Claude to use that. On Windows, try `py`.
- Much of the evidence in the guides is one person's, often a single case. Each line says which kind it is. Codes in brackets point to records that aren't published.

## Update, switch off, remove

```
claude plugin marketplace update multiproject-kit
claude plugin update core@multiproject-kit
```

```
claude plugin disable core@multiproject-kit
```

```
claude plugin uninstall core@multiproject-kit
claude plugin marketplace remove multiproject-kit
```

Start a new session after each. Your projects' own files stay as they are.

## If something fails

- **The skills aren't in the list:** start a new session. If they are still missing, `claude plugin list` shows whether `core` is installed and enabled.
- **`git` isn't found:** install it, open a new terminal and run the line again.
- **`session-handoff` says that no handoff rules are set:** it needs some. Copy those in [the rules template](templates/project/shared-rules.template.md), under "Sessions, handoff and agenda", into your `CLAUDE.md`.

Report a fault under **Issues**, with what `claude --version` shows, your system, the line you typed and the message. One person looks after this in spare time, so an answer can take a while. For a security problem, see [SECURITY.md](SECURITY.md).

This is a cleaned copy of a private original, made by a script, which is why its history is short. [What changed](CHANGELOG.md).

## License

[MIT](LICENSE)
