---
name: ud
description: "Update a project's existing documents to match its current code. Use when the user sends UD or asks to refresh documents."
---
# UD: update documents

Memory folder: `{{VAULT}}`

1. Confirm the project folder if it is not clear. Read the documents in its `docs` folder. If there are none, suggest `GD`.
2. Compare each document with the code, the README and the project's notes, section by section. Never open `.env`. Change no code. If you find a password, key or token, give only the file and line, in your reply as well as in the documents. Never repeat the value.
3. If `{{VAULT}}/templates/documents/` has a template with the same name, look for sections the document lacks.
4. Show a numbered list before changing anything: the document, what it says now, what the code shows, and the new text. If the difference could be a fault in the code, say so.
5. Wait for an OK, then change only the agreed items. Leave all other wording as it is, because the user may have written it.
6. Answer a "To confirm" item only if you found proof. Never add private contact details.
7. Set the last line of each document you checked to `<!-- checked against the code: YYYY-MM-DD -->`.
8. Tell the user what changed and what is still to confirm.
