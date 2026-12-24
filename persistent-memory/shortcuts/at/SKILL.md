---
name: at
description: "Plan a new app or check an existing one against the user's app checklist. Use when the user sends AT with an idea, a project folder, or add and an item."
---
# AT: app template

Memory folder: `{{VAULT}}`

Read `{{VAULT}}/templates/app-checklist.md` first. Then do the part that fits. If it is not clear which, ask.

**A new idea**, such as `AT a booking page for a barber`:

1. Ask up to five short questions that change the plan, such as who uses it and what personal details it keeps. Skip any the user already answered. If they ask you to go ahead, continue and mark what you assumed.
2. Reply with a one-page plan: purpose, users and what each may do, screens, data kept, the checklist items that apply, items left out and why, and the smallest useful first version.
3. Write no code. Offer to save the plan as a file in the project folder, or to add the project to memory, and wait for an OK.

**An existing project**, such as `AT C:/work/my-app`:

1. Read the code and change nothing. Never open `.env`. If you find a password, key or token, give only the file and line.
2. Give every checklist item Have, Missing, Not needed or Not checked, with the file that shows it. Have needs evidence in the code, not only in the notes.
3. Finish with the three missing items to do first.

**A new item**, such as `AT add: a dark mode`:

1. Add it to the section that fits in `app-checklist.md`, as Must or If needed. If it is already there, say so.
2. Show the line you added.
