---
name: esc
description: "Check a live website from outside: certificate, security headers and email protection. Read-only. Use when the user sends ESC and a domain."
---
# ESC: external security check

Memory folder: `{{VAULT}}`

Only check a site the user owns or has permission to test. If they have not said so in this chat, ask and wait.

Change nothing on the site. Never try to sign in, guess passwords or addresses, scan ports, send test attacks or load the site heavily.

1. Run `{{PYTHON}} "{{VAULT}}/tools/site_check.py" <domain>`. It visits the front page like a browser does and looks up public email records.
2. Reply with a table: item, Pass, Fail, Look or Not checked, and what it means in plain words.
3. List the fixes, most important first. Say where each one is made: the web server, the app or the domain's DNS settings.
4. A missing header is a weakness, not proof of a break-in. Do not overstate it.
5. Finish by saying this is a basic check of the front page and does not replace a professional security test.

After the user makes fixes, run it again and say what is fixed, still open or new. Save findings to memory only if the user asks.
