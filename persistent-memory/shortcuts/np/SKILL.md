---
name: np
description: "Add a project to the user's memory by reading its folder. Use when the user sends NP or asks to add a project to memory."
---
# NP: new project

Memory folder: `{{VAULT}}`

1. Ask for the project folder if the user did not give one.
2. If the project is already listed in `{{VAULT}}/projects.md`, say so and stop.
3. Read the project's README, dependency files and main files. Change nothing in the project. Never open `.env`; use `.env.example`. If you find a password, key or token, give only the file and line, never the value.
4. Copy `{{VAULT}}/projects/_template.md` to `{{VAULT}}/projects/<short-name>.md`. Fill in the title, status and card, using the project folder's full path.
5. Replace the template's example entry with one dated today that says what the project does now. Mark anything you guessed with "(not confirmed)".
6. Run `{{PYTHON}} "{{VAULT}}/tools/reindex.py"`.
7. Show the user the card and ask what is wrong or missing.
