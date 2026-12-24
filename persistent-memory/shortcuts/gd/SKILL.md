---
name: gd
description: "Write a project's documents from the user's templates and the real code. Use when the user sends GD or asks to create a user manual, deployment guide or summary."
---
# GD: generate documents

Memory folder: `{{VAULT}}`

1. Confirm the project folder if it is not clear. The templates are in `{{VAULT}}/templates/documents/`. Make the documents the user named, such as `GD user-manual`, or all of them if they named none.
2. If a document already exists in the project's `docs` folder, do not replace it. Say so and suggest `UD`.
3. Read the code, the README and the project's file in `{{VAULT}}/projects/`. Change no code. Never open `.env`; take setting names from `.env.example` or the code.
4. Follow the template's headings in order. Text in [brackets] tells you what to write; replace it and leave none behind. Leave out a section only where the template allows it.
5. Write only what the code or notes show. Where a fact is missing, write "To confirm:" and what is needed. Do not invent screens, contacts, dates or commands.
6. If you find a password, key or token, give only the file and line, in your reply as well as in the documents. Never repeat the value. Leave out private contact details. If the code has a problem the reader must know about, say it plainly.
7. Save each one as `<project>/docs/<template name>.md`, with `<!-- checked against the code: YYYY-MM-DD -->` as the last line.
8. Tell the user which files you made, and list every "To confirm" item.
