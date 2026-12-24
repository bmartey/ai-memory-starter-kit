---
name: pc
description: "Look for private details in a folder before it is shared. Read-only. Use when the user sends PC or is about to publish a folder."
---
# PC: privacy check

Memory folder: `{{VAULT}}`

Change nothing. Never open `.env` or key files; it is enough to say they must not be shared.

1. Confirm which folder to check.
2. If `{{VAULT}}/private-words.txt` does not exist, tell the user that their own names will not be checked, and offer to make it from `private-words.example.txt`.
3. Run `{{PYTHON}} "{{VAULT}}/tools/privacy_check.py" "<folder>"`.
4. Sort the results into real problems and false alarms, with the file and line. Never repeat a password or key.
5. Read the main documents yourself for private details a scan cannot spot, such as a customer described without a name.
6. Remind the user that Git history was not checked and that pictures need a look by eye.

Finish with "Do not share yet" and what to fix, or "Nothing found", and never call it safe.
