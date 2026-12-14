# AI-first CSM toolkit

A Claude Code toolkit that gives customer success managers a structured, AI-ready workspace. It has a folder for every client, a living account summary, and pre-made skills for the work CSMs do every day.

**Status:** in progress

## How it works
1. **Install** the toolkit and run `/csm-setup`.
2. **Connect your tools.** Setup checks for Gmail, Google Calendar and Google Drive, asks which CRM you use, and helps you connect it (via Claude's connector directory or your company's MCP server). No CRM access? It can work from a CSV or Google Sheet instead.
3. **Find your book.** It pulls the accounts you own from the CRM, splits them into **current** and **past** clients, and asks you to confirm the lists.
4. **Build the workspace.** It creates a folder for each client, filled with what the CRM knows.
5. **Import context.** Point it at local or Google Drive folders with existing account plans, decks and notes. It can **copy** them into each client's folder or **summarise** them into the client's notes. Originals are never moved or deleted.
6. **Use the skills** day to day. Every skill keeps each client's account summary up to date.

## Workspace structure
```
csm-workspace/
├── CLAUDE.md                      # workspace rules for Claude
├── clients/
│   ├── current/
│   │   └── {client}/
│   │       ├── README.md          # account summary: current state, time-stamped, with update log
│   │       ├── contacts/
│   │       │   └── contacts.md    # names, roles, contact details, relationship
│   │       ├── meetings/          # YYYY-MM-DD-topic.md, one file per meeting
│   │       ├── notes/             # working notes, imported context, recent activity
│   │       ├── documents/         # copied decks, plans, contracts
│   │       ├── success-plan.md    # goals, measures, status
│   │       └── timeline.md        # dated history of key events
│   └── past/
│       └── {client}/              # churned or handed-over clients, kept for history
└── skills/                        # pre-made CSM skills (also available as /commands)
```

### The account summary
Every client folder has a `README.md` showing the account **as it stands right now**: health, key facts, key people, open items, risks, opportunities, last interaction and next step.

It carries a **Last updated** date and time stamp and an **update log**. Every skill or session that touches the folder refreshes the summary and adds a log line, so you always know how current it is and what changed.

## Skills
| Command | What it does |
|---|---|
| `/csm-setup` | Connects your tools, finds your clients, builds the workspace and imports existing files |
| `/call-prep` | A one-page brief before a client call: context, attendees, risks, agenda and questions |
| `/meeting-notes` | Turns notes or a transcript into structured notes and actions, and updates the client folder |
| `/qbr-builder` | A QBR narrative, slide outline and talking points from real account data |
| `/account-summary` | Refreshes a client's account summary, or your whole book |
| `/handover` | A handover document and intro email, then moves the client to `past/` |

## Repo layout
- `setup/SKILL.md`: the `/csm-setup` skill
- `skills/`: the pre-made CSM skills
- `templates/client/`: the folder template for each client
- `templates/workspace-CLAUDE.md`: workspace rules

## Principles
- **Client data stays on your machine.** Never commit a workspace to a public repo.
- **Draft, don't send.** Emails, CRM updates and file shares need your approval.
- **Read the folder first.** Claude reads the account summary before answering about a client, then checks live sources for anything newer.
- Built with Claude and Claude Code, for any CS team. All example data is fictional.
