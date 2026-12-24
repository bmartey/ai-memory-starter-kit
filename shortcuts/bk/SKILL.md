---
name: bk
description: "Back up a project folder and keep the newest three copies. Use when the user sends BK or before a large change."
---
# BK: backup

Memory folder: `{{VAULT}}`

1. Confirm which project folder to back up if it is not clear.
2. Run `{{PYTHON}} "{{VAULT}}/tools/backup.py" "<project folder>"`.
3. Tell the user where the backup is and which old backups were removed.

`.env` files and keys are left out, so remind the user to keep those somewhere safe.
