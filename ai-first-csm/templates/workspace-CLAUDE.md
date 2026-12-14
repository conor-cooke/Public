# CSM workspace

Owner: {name}, {role}
CRM: {crm} · Connected: {connected_tools}
Mode: {local | team}. Shared repo: {private repo URL or none}

## Layout
- `clients/current/{client}/`: active clients
- `clients/past/{client}/`: churned or handed-over clients (read for history; don't update unless asked)
- `skills/`: CSM skills, available as /commands

## Each client folder
- `README.md`: **account summary**. It holds the account's current state at a glance, with a **Last updated** date and time stamp and an update log
- `contacts/contacts.md`: people, roles and relationships
- `meetings/`: one file per meeting, `YYYY-MM-DD-topic.md`
- `notes/`: working notes, imported context, recent activity
- `documents/`: copied source files (decks, plans, contracts)
- `success-plan.md`: goals, milestones and status
- `timeline.md`: dated history of key events

## Rules
- **Every interaction with a client folder updates its `README.md`:** refresh the current state (health, open items, last interaction, next step), set **Last updated** to the current date and time with who or what made the change, and add a line to the top of the update log. Keep it to one screen, so it reads at a glance.
- Before answering about a client, read their `README.md` first, then check the CRM, Gmail and Calendar for anything newer.
- After every meeting, save notes in `meetings/` and update `timeline.md`, plus `contacts/contacts.md` if anything changed.
- Never send emails, change CRM records or share files without explicit approval. Draft them instead.
- Keep facts and opinions separate: label assumptions as assumptions.
- Client data stays local or in the private team repo. Never push it to a public repository.

## Team mode (shared private repo)
- `git pull` before reading or updating a client, so you have teammates' latest changes.
- After updating a client folder, commit with a clear message (e.g. `harbour-and-pine: meeting notes 2026-12-14`) and push once the CSM approves.
- Only edit clients you own (the `Owner` field in `README.md`) unless the CSM asks. Teammates' accounts are read-only by default.
- If a pull brings in a conflict on a `README.md`, keep both changes, merge the update logs by time, and tell the CSM.
