---
name: ci
description: "Run a project's own tests, code checks and build, and report pass or fail. Use when the user sends CI or asks to test a project."
---
# CI: run the checks

Memory folder: `{{VAULT}}`

This runs the project's own code, so only use it on a project the user trusts. Do not change its code, install anything, publish or deploy.

1. Confirm which project folder to check if it is not clear.
2. Find how the project checks itself: its README, `package.json`, `pyproject.toml`, `composer.json`, `Makefile`, `.github/workflows` and test folders. Never open `.env`.
3. Read each command before you run it. If it could reach a live site, send messages or change a real database, ask first.
4. Run what exists, in this order: code checks, tests, build. Run the rest even if one fails.
5. If the project uses a tool that is missing here, mark that check Not run and give the command that would install it. If the project has no code check or build of its own, mark it Not set up. Do not bring in a tool it does not use.
6. Reply with a table: check, command, Pass, Fail, Not run or Not set up, and time taken. For each failure, give the file, the line and the likely cause in plain words.
7. Finish with Passed, Failed or Incomplete. It is Passed if there were tests and everything the project has set up ran and passed. Not set up does not count against it. If there are no tests, say so and suggest the first three to write.
8. Offer to fix failures, and wait for an OK. Never repeat a password, key or token from the output.
