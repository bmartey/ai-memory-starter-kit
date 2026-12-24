---
name: sc
description: "Basic security check of a project the user owns. Read-only. Use when the user sends SC."
---
# SC: security check

Memory folder: `{{VAULT}}`

Only check projects the user owns or may test. Read the code; do not attack a running site. Change nothing. Never open `.env`. If you find a password, key or token, give only the file and line. Never repeat the value.

Give each item Pass, Fail or Not checked, with the file and line:

- No passwords, keys or tokens in the code, and `.env` is left out of Git
- Passwords are stored with a password hash such as Argon2 or bcrypt
- Every private page and API address checks sign-in and permission on the server
- Database queries use parameters, not joined text
- Text from users is escaped before it is shown
- Uploads are limited by type and size and cannot run as code
- Sign-in attempts are limited
- Error pages do not show code or settings
- Dependencies have no known serious problems, if a tool to check them is installed

Finish with the three most important fixes. Say clearly that this is a basic review and does not replace a professional security test.
