# CSM workspace

Owner: {name}, {role}
CRM: {crm} · Connected: {connected_tools}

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
- Client data stays local. Never commit this workspace to a public repository.
