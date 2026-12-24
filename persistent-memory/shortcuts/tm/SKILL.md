---
name: tm
description: "Tidy the user's memory: find repeated, old or conflicting notes, and fix them only after an OK. Use when the user sends TM."
---
# TM: tidy memory

Memory folder: `{{VAULT}}`

1. Read `{{VAULT}}/START.md`, `{{VAULT}}/tasks.md` and the project the user named. With no name, check every project card.
2. Look for:
   - the same fact in two places
   - facts that a newer entry has replaced
   - finished tasks and tasks with no project
   - project cards that no longer match their newest entry
   - anything that looks like a password, key or token
3. Show a numbered list: the file, the problem and your fix. Never repeat a password; say only where it is.
4. Wait. Change only the numbers the user agrees to.
5. Mark old facts with `~~strikethrough~~` and add today's date. Do not delete history unless the user asks.
6. Run `{{PYTHON}} "{{VAULT}}/tools/reindex.py"` and say which files changed.
