# AI Memory Starter Kit

Give your AI coding assistant a memory that lasts between chats, and short codes for the jobs you repeat.

It is a folder of plain Markdown files plus four small Python scripts. There is no service to sign up for and no package to install.

## The problem

Each new chat starts from nothing. You explain the project again, repeat your rules, and the assistant forgets what you decided last week. Pasting in one huge notes file wastes tokens and buries what matters.

## How it works

- **One rules card.** The assistant reads `memory/START.md` first. It is short on purpose.
- **One file per project.** It opens only the project you are working on.
- **Short codes.** Type `WL` to hear where you left off, or `SPM` to save what changed.
- **You decide what is saved.** Nothing is written to memory until you send `SPM`.

## Quick start

You need Python 3.10 or newer.

1. Download this folder and put it where you keep your work.
2. Open `memory/START.md` and replace the text in [brackets].
3. Preview the short codes, then install them:

   ```
   python tools/install.py --dry-run
   python tools/install.py
   ```

4. Start a new chat in this folder and send `PM`.

Tools that read `AGENTS.md`, `CLAUDE.md` or `GEMINI.md` pick up the rules when you start them in this folder. The installer puts the short codes in `~/.claude/skills` and `~/.agents/skills`. It never replaces a skill it did not create.

## The short codes

| Code | Name | What it does |
|---|---|---|
| `PM` | Load memory | Reads the rules card, then only what the task needs |
| `SPM` | Save to memory | Records what changed, once, in the right file |
| `WL` | Where we left off | Short summary, open tasks and one next step |
| `BK` | Backup | Zips a project and keeps the newest three |
| `SR` | Status report | What is done, what is left and what is blocked |
| `GL` | Go-live check | Checks a project before release |
| `DA` | Drift audit | Compares the notes with the real code |
| `LA` | List codes | Shows every code |

To add your own, copy a folder in `shortcuts/`, edit its `SKILL.md`, and run the installer again.

## What is in the folder

```
AGENTS.md        rules every AI tool follows (CLAUDE.md and GEMINI.md point to it)
memory/          your notes: rules card, projects, decisions, tasks, preferences
shortcuts/       one folder per short code
agents/          instructions for a read-only reviewer
tools/           reindex, install, backup and privacy check
tests/           checks for the tools
```

The project "Recipe Box" is made up. Read it to see the format, then delete it.

## Keep your own copy private

Once you add real notes, this folder describes your work. Do not push it to a public repository.

Before sharing any version, copy `private-words.example.txt` to `private-words.txt`, list the names you must not reveal, and run:

```
python tools/privacy_check.py
```

It looks for your words, email addresses, private network addresses and common key formats. It cannot catch everything, so read the files yourself too. It does not check Git history.

Never store passwords or keys in these files.

## Run the tests

```
python -m unittest discover tests
```

## Licence

MIT. You can use, change and share it. Keep the copyright notice.
