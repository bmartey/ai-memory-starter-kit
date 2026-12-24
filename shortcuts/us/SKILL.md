---
name: us
description: "Add, change or remove one of the user's short codes. Use when the user sends US or asks to change their short codes."
---
# US: update shortcuts

Memory folder: `{{VAULT}}`

1. Agree on the code, its name and what it should do. Codes use two to four letters.
2. Check `{{VAULT}}/shortcuts/`. If the code is taken, ask whether to change it or pick another.
3. Show the user the new or changed text and wait for their OK.
4. Write it to `{{VAULT}}/shortcuts/<code>/SKILL.md`. Copy the layout of an existing code: `name` in small letters, a `description` that says when to use it, then short steps. To remove a code, delete its folder.
5. Update the table in `{{VAULT}}/README.md`.
6. Run `{{PYTHON}} "{{VAULT}}/tools/install.py"`. If a code was removed, run it with `--remove` first.
7. Tell the user what changed. A new code may only appear in a new chat.

Copy the memory folder line and any commands from a file in `shortcuts/`, not from an installed copy. The installer fills in the folder and the Python command.
