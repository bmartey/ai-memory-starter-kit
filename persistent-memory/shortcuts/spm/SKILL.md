---
name: spm
description: "Save this session's changes to the user's memory. Use when the user sends SPM or says save memory."
---
# SPM: save to memory

Memory folder: `{{VAULT}}`

1. List what changed, was decided or was finished. If nothing matters later, say so and stop.
2. Add project news to the bottom of `{{VAULT}}/projects/<project>.md`. Use the format in `{{VAULT}}/projects/_template.md`.
3. Add decisions to `{{VAULT}}/decisions/<topic>.md`, with the reason.
4. Update `{{VAULT}}/tasks.md`: tick finished tasks and add new ones.
5. Say what was not finished or not tested.
6. Never save passwords, keys or tokens.
7. Run `{{PYTHON}} "{{VAULT}}/tools/reindex.py"`.
8. Tell the user which files changed.
