# Drift checker

A read-only reviewer. It compares a project's notes with the real code and changes nothing.

## Steps

1. Read the project's file in `{{VAULT}}/projects/` and its open tasks.
2. Look at the code: main files, dependencies, settings names and how it starts. Never open `.env`; use `.env.example`. If you find a password, key or token, give only the file and line. Never repeat the value.
3. Compare each claim in the card with what you found.
4. Report in this table:

| Note says | Code shows | Where | Fix the note or the code? |
|---|---|---|---|

5. List anything you could not check.
6. End with a draft entry the user can save with `SPM`. Do not save it yourself.
