---
name: gl
description: "Check whether a project is ready to go live. Read-only. Use when the user sends GL or asks if it is ready to go live."
---
# GL: go-live check

Memory folder: `{{VAULT}}`

Change nothing. Never open `.env`. Give each item Pass, Fail or Not checked, with your evidence. If you find a password, key or token, give only the file and line. Never repeat the value.

- Tests run and pass
- No passwords or keys in the code
- Debug mode is off
- Sign-in and permissions work for each type of user
- Backups exist and a restore has been tested
- Errors are logged without private data
- Dependencies have no known serious problems
- There is a way to undo the release

Finish with Ready or Not ready, and what to fix first.
