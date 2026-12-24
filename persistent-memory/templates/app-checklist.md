# App checklist

What most apps need. The `AT` code uses this page to plan a new app or check an existing one. It is yours to change: add your own items, and remove any you never use. Updates to the kit leave it alone.

**Must** items apply to every app they fit. **If needed** items depend on what the app does.

## Purpose

- Must: one sentence that says who it is for and what problem it solves
- Must: a short list of what the first version will not do

## People and access

- Must: a list of who uses it and what each type of user may see and do
- Must: permission is checked on the server for every private page and action
- If needed: sign-in, with passwords stored by a password hash and limited attempts
- If needed: two-step sign-in for administrators
- If needed: a way to reset a password and to remove a user

## Data and privacy

- Must: a list of the personal details it keeps, why, and for how long
- Must: input is checked on the server, and text is escaped before it is shown
- Must: database queries use parameters
- If needed: a way to export or delete one person's details
- If needed: uploads limited by type and size

## Using it

- Must: works on a phone and with a keyboard
- Must: clear messages when something goes wrong or a list is empty
- If needed: search, filters and pages for long lists
- If needed: email or other alerts, switched off while testing
- If needed: reports or a file download

## Running it

- Must: settings and secrets are kept outside the code, with a `.env.example` that has no real values
- Must: a README that says how to install, start and test it
- Must: tests for the main tasks and for what each type of user must not do
- Must: errors are logged without passwords or personal details
- Must: backups, and a restore that has been tried
- If needed: a page or command that shows the app is healthy
- If needed: a record of who changed what

## Going live

- Must: debug mode is off and the site uses HTTPS
- Must: a way to undo a release
- Must: someone is named to keep it updated

## My own items

