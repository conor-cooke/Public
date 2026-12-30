# AI-first CSM toolkit

A Claude Code toolkit that gives customer success managers a structured, AI-ready workspace. It has a folder for every client, a living account summary, and pre-made skills for the work CSMs do every day.

**Status:** in progress

![AI-first CSM toolkit framework: connect your tools, build a workspace with your context and a folder per client, use six CSM skills](assets/framework.png)

## How it works
1. **Install** the toolkit and run `/csm-setup`.
2. **Connect your tools.** Setup checks for Gmail, Google Calendar, Google Drive and (optionally) Slack, asks which CRM you use, and helps you connect it (via Claude's connector directory or your company's MCP server). The [connector reference](setup/connectors.md) covers where to find each one, how to set it up and what it can do. No CRM access? It can work from a CSV or Google Sheet instead.
3. **Add your context.** Tell it your role, targets, line manager, peers, and how your department and company are structured, or share a job description or a screenshot of your org chart. It can also look at Slack profiles and channels to help map your team. You confirm everything before it's saved, and you can skip any of it.
4. **Find your book.** It pulls the accounts you own from the CRM, splits them into **current** and **past** clients, and asks you to confirm the lists.
5. **Build the workspace.** It creates a folder for each client, filled with what the CRM knows.
6. **Import client files.** Point it at local or Google Drive folders with existing account plans, decks and notes. It can **copy** them into each client's folder or **summarise** them into the client's notes. Originals are never moved or deleted.
7. **Use the skills** day to day. Every skill keeps each client's account summary up to date.

## Local or shared
The workspace is just folders and Markdown, so you can use it two ways:
- **Local:** keep it on your machine and open it as a project in Claude Code.
- **Team:** back it with a **private** company GitHub repo, so other CSMs, managers and new joiners can see every account's history, contacts and projects. Account knowledge then sits with the team, not one person's inbox. Handovers become a change of owner instead of a brain dump, and Claude pulls before reading and commits after every update.

## Workspace structure
```
csm-workspace/
├── CLAUDE.md                      # workspace rules for Claude
├── context/
│   ├── me/                        # your role, targets and call reviews: personal, never shared
│   ├── team.md                    # management line, peers, seniority, escalation routes
│   ├── company.md                 # products, leadership, who owns what
│   └── connectors.md              # what each connected tool can do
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

### Your context
The skills use `context/` to flag the accounts that matter most to your targets and the colleague to involve. In a team repo, `context/me/` is ignored by Git, so your targets and call reviews stay on your machine. Targets never go into QBRs, emails or anything else a client sees.

## Skills
| Command | What it does |
|---|---|
| `/csm-setup` | Connects your tools, learns your role and team, finds your clients, builds the workspace and imports existing files |
| `/call-prep` | A one-page brief before a client call: context, attendees, risks, agenda and questions |
| `/meeting-notes` | Turns notes or a transcript into structured notes and actions, and updates the client folder |
| `/call-follow-up` | Finds a call's Google Meet transcript, pairs it with the calendar event for the date, time and attendees, writes an executive summary and action points, then privately scores your call handling with pointers to improve |
| `/qbr-builder` | A QBR narrative, slide outline and talking points from real account data |
| `/account-summary` | Refreshes a client's account summary, or your whole book |
| `/handover` | A handover document and intro email, then moves the client to `past/` |

## Repo layout
- `setup/SKILL.md`: the `/csm-setup` skill
- `setup/connectors.md`: setup steps, actions and official docs for each connection
- `skills/`: the pre-made CSM skills
- `templates/client/`: the folder template for each client
- `templates/context/`: templates for your role, targets, team and company
- `templates/workspace-CLAUDE.md`: workspace rules

## Principles
- **Client data stays private:** on your machine, or in a private company repo. Never push a workspace to a public repo, and check your company's data policy before sharing contact details.
- **Draft, don't send.** Emails, CRM updates and file shares need your approval.
- **Read the folder first.** Claude reads the account summary before answering about a client, then checks live sources for anything newer.
- Built with Claude and Claude Code, for any CS team. All example data is fictional.
