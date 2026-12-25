# AI Memory Starter Kit

[![Tests](https://github.com/bmartey/ai-memory-starter-kit/actions/workflows/tests.yml/badge.svg)](https://github.com/bmartey/ai-memory-starter-kit/actions/workflows/tests.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/bmartey/ai-memory-starter-kit/badge)](https://scorecard.dev/viewer/?uri=github.com/bmartey/ai-memory-starter-kit)

Give your AI coding assistant a memory that lasts between chats, and short codes for the jobs you repeat.

One command creates a folder called `persistent-memory` on your computer. Your assistant reads your notes from there and saves new ones there. It is all plain Markdown files and small Python scripts, with no service to sign up for and no package to install.

## The problem

Each new chat starts from nothing. You explain the project again, repeat your rules, and the assistant forgets what you decided last week. Pasting in one huge notes file wastes tokens and buries what matters.

## How it works

- **One folder.** All your notes live in `persistent-memory`. Every script and short code uses that folder, whichever project you are working in.
- **One rules card.** The assistant reads `START.md` in that folder first. It is short on purpose.
- **One file per project.** It opens only the project you are working on.
- **Short codes.** Type `WL` to hear where you left off, or `SPM` to save what changed.
- **You decide what is saved.** Nothing is written to memory until you ask, with a code such as `SPM`.

## What it looks like

You start a new chat and send a code. This is from a real test chat, shortened, using the made-up project in this kit:

> **You:** WL recipe-box
>
> **Assistant:** Recipe Box is in development.
>
> - **Last work:** photos added. Each recipe can have one photo, stored in a folder because the database grew too quickly.
> - **Open:** add a search box; test the backup on a second computer.
> - **Next step:** build the search box.

You do the work, then save it:

> **You:** We added the search box to Recipe Box today. I tested it with ten recipes and it works. We chose plain text search because the list is small. SPM
>
> **Assistant:** Saved. I added a "Search box added" entry, recorded why you chose plain text search, and ticked the task. Still open: test the backup on a second computer.

The next chat starts from there.

## Quick start

You need Python 3.10 or newer. If your computer does not know `python`, type `python3` instead.

You can do the steps yourself, or [let your AI assistant do them](#let-your-ai-assistant-set-it-up).

**1. Download the kit.** Choose **Code**, then **Download ZIP**, and unzip it. Do not fork it for your notes: a fork of a public repository is public too.

**2. Create your memory folder.** Open a terminal in the unzipped folder. Give the folder where you keep your work, for example `C:/work` or `~/work`:

```
python setup_memory.py C:/work
```

This makes `C:/work/persistent-memory` and installs the short codes so that they all use it. To see what would happen first, add `--dry-run`.

**3. Tell it about you.** Open `persistent-memory/START.md` and replace the text in [brackets].

**4. Load your memory.** Start a new chat with your assistant, in any folder, and send `PM`.

**5. Add your first project.** Send `NP` and the project's folder, such as `NP C:/work/my-app`. Check the card it writes and correct anything that is wrong.

**6. Save as you go.** Send `SPM` at the end of a working session. Next time, send `WL my-app`.

You can delete the downloaded kit afterwards. Your memory folder does not need it.

## Let your AI assistant set it up

This works with an assistant that can read files and run commands on your computer, such as Claude Code. Download and unzip the kit, start a chat in the unzipped folder, change the folder in the first line, and paste this:

```
Set up this memory kit for me. I keep my work in: C:/work

1. Read README.md and setup_memory.py, and tell me in two sentences what the setup will do.
2. Check that Python 3.10 or newer is installed. If it is not, stop and tell me how to get it.
3. Run setup_memory.py for my work folder with --dry-run and show me the result. Wait for my OK.
4. After my OK, run it again without --dry-run.
5. Ask me who I am, what I work on, my computer's operating system, and any rules I want you to follow. Put my answers in persistent-memory/START.md in place of the text in [brackets]. Do not make anything up.
6. Ask which project to add first, then follow persistent-memory/shortcuts/np/SKILL.md for it.
7. Tell me what you created, anything that was skipped, and that I should start a new chat and send PM.

Do not change my projects. Do not replace or delete files I already have. Do not open .env files or save passwords or keys.
```

**Already have notes somewhere?** After setup, start a new chat and paste this, with your own folder:

```
PM. Then read my old notes in: C:/work/old-notes

Suggest what to move into persistent-memory: one file per project, decisions with their reasons, and open tasks. Leave out passwords, keys, repeats and anything out of date. Show me the list first and wait for my OK. Do not change or delete the old notes.
```

Read what your assistant wants to run before you approve it.

## Your folder after setup

```
C:/work/
  persistent-memory/      your memory: keep this private
    START.md              who you are and your rules; read first
    projects.md           list of projects, made for you
    projects/             one file per project
    decisions.md          list of decision files, made for you
    decisions/            what you decided, and why
    tasks.md              open tasks
    preferences.md        longer preferences
    AGENTS.md             rules every AI tool follows (CLAUDE.md and GEMINI.md point to it)
    shortcuts/            one folder per short code
    templates/            app checklist and document templates; change them to suit you
    agents/               instructions for a read-only reviewer
    tools/                the scripts the codes use
  my-app/                 your projects stay where they are
  another-app/
```

**Three simple rules**

1. Keep the name `persistent-memory`, and keep only one. Do not make one inside each project.
2. Put your own rules in `START.md`, not in `AGENTS.md`, which an update replaces.
3. If you move the folder, run `python persistent-memory/tools/install.py` so the codes find it again.

The project "Recipe Box" is made up. Once you have seen the format, delete its files in `projects/` and `decisions/` and its lines in `tasks.md`, then run `python persistent-memory/tools/reindex.py`.

## The short codes

| Code | Name | What it does |
|---|---|---|
| **Memory** | | |
| `PM` | Load memory | Reads the rules card, then only what the task needs |
| `NP` | New project | Reads a project folder and writes its first note |
| `WL` | Where we left off | Short summary, open tasks and one next step |
| `SPM` | Save to memory | Records what changed, once, in the right file |
| `TM` | Tidy memory | Finds repeated or old notes and asks before changing them |
| **Projects** | | |
| `AT` | App template | Plans a new app, or checks one, against your own checklist |
| `BK` | Backup | Zips a project and keeps the newest three |
| `GD` | Generate documents | Writes a user manual, deployment guide and one-page summary from the code |
| `UD` | Update documents | Finds what is out of date in them and asks before changing it |
| `SR` | Status report | What is done, what is left and what is blocked |
| `DA` | Drift audit | Compares the notes with the real code |
| `CI` | Run the checks | Runs a project's own tests, code checks and build |
| `GL` | Go-live check | Checks a project before release |
| **Safety** | | |
| `SC` | Security check | Basic read-only review of a project you own |
| `ESC` | External security check | Checks a live site you own from outside: certificate, headers and email protection |
| `PC` | Privacy check | Looks for private details before you share a folder |
| **Codes** | | |
| `US` | Update shortcuts | Adds, changes or removes a code |
| `LA` | List codes | Shows every code |

You can send several at once, such as `BK, SPM`. To make your own, send `US` and say what it should do.

`GD` saves documents in the project's `docs` folder. It makes one for each file in `templates/documents/`, so you can change those templates or add your own, such as `training-guide.md`.

## Which AI tools it works with

| Tool | How it finds the kit | Tried? |
|---|---|---|
| Claude Code | The codes in `~/.claude/skills` | Yes, on Windows, December 2026 |
| Tools that read `~/.agents/skills`, `AGENTS.md` or `GEMINI.md` | Those files | Not yet |

The codes work in chats started in any folder. If your tool does not support them, start the chat inside `persistent-memory` and it can read the rules there. The installer never replaces a skill it did not create, so it skips a code if you already have a skill with that name.

## Keep your memory private

Your `persistent-memory` folder describes your work. Do not push it to a public repository, and never store passwords or keys in it.

Before you share any folder, copy `private-words.example.txt` to `private-words.txt` in your memory folder, list the names you must not reveal, and send `PC` with the folder. Or run the scan yourself:

```
python persistent-memory/tools/privacy_check.py path/to/folder
```

It looks for your words, email addresses, private network addresses and common key formats. It cannot catch everything, so read the files yourself too. It does not check Git history.

## What it does not do

- **It does not remember by itself.** If you do not send `SPM`, the session is not saved.
- **It does not guarantee the AI is right.** An assistant can miss a step or write a wrong note. Read what it saves.
- **It is not a security product.** `SC`, `ESC` and `PC` are quick checks, not a professional review. Only use `ESC` on a site you own or have permission to test.
- **It does not sync or back itself up.** Keep a copy of the folder somewhere safe.
- **Your AI tool still sees what it reads.** The notes stay on your computer, but the parts a chat opens are sent to that AI service.

## Update or remove it

- **Updating?** Download the new version and run the same `setup_memory.py` command again. Your notes, templates and own codes are left alone. If a kit file differs from yours, your version is saved in `persistent-memory/replaced` first.
- **Removing it?** Run `python persistent-memory/tools/install.py --remove`. It takes out only the codes this kit installed. Your notes stay until you delete the folder.

## Run the tests

In the downloaded kit:

```
python -m unittest discover tests
```

## Related tools

- **Use it with an AI agent:** [Agent Skills](https://github.com/bmartey/agent-skills) has a `memory-load` skill for this tool. In Claude Code: `/plugin marketplace add bmartey/agent-skills`, then `/plugin install agent-skills@agent-skills`.

More small open tools by the same author:

- [External Security Check](https://github.com/bmartey/external-security-check): a read-only outside check of a live website
- [Local Release Pipeline](https://github.com/bmartey/local-release-pipeline): CI, staging and release for small web apps, from your own computer
- [Clean GitHub Copy](https://github.com/bmartey/clean-github-copy): publish a clean, general copy of a private project
- [Secure App Starter](https://github.com/bmartey/secure-app-starter): security standards, an app checklist and passkey sign-in
- [Agent Skills](https://github.com/bmartey/agent-skills): skills that let an AI coding agent run these tools for you
- [SSL Converter](https://github.com/bmartey/ssl-converter): convert certificates and keys between formats
- [Domain Search](https://github.com/bmartey/domain-search): find your hostnames and watch their certificates and uptime

## Licence

MIT. You can use, change and share it. Keep the copyright notice.
