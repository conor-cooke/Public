# Connector reference

Where to find each connection, how to set it up, and what Claude can do with it.

**Last checked:** 2026-12-30, against the official documentation linked below.

## How to use this file
- **Tools change often.** Before promising an action, check which tools are available in the current session. They depend on the user's plan, permissions and admin settings. If this file disagrees with the session or the official docs, trust those.
- **If the last check was over three months ago,** open the official link before giving setup steps.
- **"Can write" doesn't mean "should write".** The toolkit's rule still applies: draft, don't send, and never change a record without the CSM's approval.
- **Use official connections first.** Third-party servers can see client data, so check them with IT before connecting one.

## At a glance

| Tool | Where to connect it | Read | Write | Likely to need an admin |
|---|---|---|---|---|
| Gmail | Claude's connector directory | Yes | Yes | On Team and Enterprise plans |
| Google Calendar | Claude's connector directory | Yes | Yes | On Team and Enterprise plans |
| Google Drive | Claude's connector directory | Yes | Yes | On Team and Enterprise plans |
| Slack | Claude's connector directory | Yes | Yes | If the workspace approves apps |
| HubSpot | Claude's connector directory | Yes | Yes, no deletes | Yes, unless they can install apps |
| Salesforce | Custom connector to Salesforce's hosted servers | Yes | Depends on the server | Yes |
| Gainsight CS | Claude's connector directory or a custom connector | Yes | Yes, no deletes | Yes |
| Pipedrive | Claude's connector directory | Yes | Yes, no deletes | Not stated in the docs |
| Zendesk (Support) | Zendesk Bridge, early access | Yes | Yes, limited | Yes |
| Zendesk Sell | No official connection found | - | - | Use a CSV export |

## Connecting in Claude Code
1. Open [claude.ai/customize/connectors](https://claude.ai/customize/connectors), add the connector and sign in.
2. In Claude Code, run `/mcp`. Connectors added on claude.ai appear there automatically.
3. **Not showing?** Run `/status`. Connectors only load when Claude Code is signed in with a claude.ai subscription, not an API key. Run `/login` to switch.

If the company has its own MCP server, get the URL from IT, then run this in a terminal and sign in from `/mcp`:

```bash
claude mcp add --transport http <name> <url>
```

Gmail and Google Calendar must be connected on claude.ai. Adding their hosted servers with `claude mcp add` won't let the user sign in.

On Team and Enterprise plans, an Owner may need to add or enable a connector first.

Official docs: [Claude Code and MCP](https://code.claude.com/docs/en/mcp) · [Claude connectors](https://claude.com/docs/connectors)

## Google Workspace

| | Can read | Can write |
|---|---|---|
| **Gmail** | Search and read emails, threads, labels and drafts | Create drafts, send, reply, forward, manage labels |
| **Google Calendar** | Events, shared calendars, availability | Create, update and delete events, respond to invitations |
| **Google Drive** | Search and read Docs, Sheets, Slides, PDFs and Office files | Upload files, create folders. Share, move and trash files that Claude created |

- **Used by:** `/call-prep` (meeting and email threads), `/call-follow-up` (Google Meet transcripts from Drive, date, time and attendees from Calendar), `/account-summary` (anything newer), `/meeting-notes` and `/handover` (Gmail drafts), `/csm-setup` (importing files from Drive).
- **Limits:** images inside Drive documents aren't read. Large email attachments may not open.
- **Google Meet transcripts:** saved in the meeting organiser's Drive, in the **Google Meet** folder, with a sub-folder for each meeting. Older files are in **Legacy Meet Recordings** inside it. Transcripts need an eligible Google Workspace plan, such as Business Standard or above, and only cover speech, not chat.
- **If sign-in fails:** a Google Workspace admin may need to mark Claude as a trusted app.

Official docs: [Use Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) · [Google Meet transcripts](https://support.google.com/meet/answer/12849897)

## Slack
- **Can read:** messages, files, channels, threads, canvases, user profiles and channel member lists.
- **Can write:** send, schedule and draft messages, create canvases and channels, upload files.
- **Can't do:** the docs list no tool for reading user groups. Use profile titles and channel members instead.
- **Used by:** `/csm-setup`, to help map the team. This toolkit only needs profiles, channel names and member lists, so don't read messages.
- **Setup:** a workspace admin may need to approve the app.

Official docs: [Slack MCP server](https://docs.slack.dev/ai/slack-mcp-server/)

## HubSpot
- **Can read:** contacts, companies, deals, tickets, custom objects, emails, calls, meetings, notes, tasks, call transcripts, subscriptions, invoices, users and teams.
- **Can create and update:** contacts, companies, deals, tickets, custom objects, notes, tasks, calls, meetings and emails, up to 10 records at a time.
- **Can't do:** delete records.
- **Setup:** needs a paid Claude plan. Works on every HubSpot plan. A Super Admin, or someone with App Marketplace Access, has to connect it first or approve it.
- **Tip:** set write tools to "Needs approval" in the connector's settings.

Official docs: [Set up and use the HubSpot connector for Claude](https://knowledge.hubspot.com/integrations/set-up-and-use-the-hubspot-connector-for-claude)

## Salesforce
- **Can read and write:** depends on which server the admin turns on. `sobject-reads` only reads records, so start there. `sobject-all` covers record changes too, including deletes, so only use it if the CSM needs Claude to update Salesforce.
- **Permissions:** Claude can only see and do what the user can in Salesforce.
- **Setup, for a Salesforce admin:**
  1. Turn on the server in Setup, under API Catalog, then MCP Servers.
  2. Create an External Client App, with `https://claude.ai/api/mcp/auth_callback` as the callback URL.
  3. Give the CSM the server URL and the consumer key.
- **Setup, for the CSM:** add a custom connector on claude.ai with that URL, choose to use their own OAuth client, and paste in the consumer key.
- **Before starting:** hosted servers need Enterprise Edition or above, and production use may be billed. Check with the Salesforce admin.
- Claude's directory also lists a Salesforce connector. Ask the admin which route the company supports.

Official docs: [Configure Claude](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide/claude) · [Hosted MCP servers overview](https://developer.salesforce.com/docs/platform/hosted-mcp-servers/guide)

## Gainsight CS
- **Can read:** companies, relationships, CTAs, success plans, scorecards, customer goals, timeline entries and email logs.
- **Can write:** create and update timeline entries and customer goals. Create CTAs and success plans.
- **Can't do:** delete anything, make bulk changes, or change health score settings, rules or C360 layouts.
- **Setup:** a Gainsight admin creates an OAuth app and shares the client ID and secret with whoever manages Claude. Changes can take up to an hour to apply.
- **Before starting:** the CSM needs a Gainsight licence that can log in. Gainsight says custom connectors need a Claude Team or Enterprise account. Goal tools are off by default.

Official docs: [Gainsight CS MCP FAQ](https://support.gainsight.com/gainsight_nxt/AI_Assistants/MCP_Integration/FAQ/Gainsight_CS_MCP_FAQ) · [Admin setup](https://support.gainsight.com/gainsight_nxt/AI_Assistants/MCP_Integration/Admin_Guide/Gainsight_CS_MCP_Server_Integration)

## Pipedrive
- **Can read:** deals, people, organisations, leads, activities, notes, products, pipeline stages, emails and projects.
- **Can create and update:** deals, people, organisations, leads, activities, notes, products and projects.
- **Can't do:** delete records or change pipeline stages.
- **Setup:** find Pipedrive in the directory, connect, sign in and allow access. Email tools need email sync turned on, and project tools need the Projects add-on.

Official docs: [Pipedrive MCP for Claude](https://support.pipedrive.com/en/article/mcp-claude) · [Pipedrive MCP tools](https://support.pipedrive.com/en/article/mcp-tools)

## Zendesk
- **Zendesk Support:** the official route is Zendesk Bridge, in early access since November 2026. Claude can create and update tickets, look up users and organisations, and search the help centre, using only the tools the admin allows. Destructive actions and bulk exports are off during early access.
- **Setup:** a Zendesk admin joins the early access programme, sets up the connection and shares the server URL and client ID.
- **Zendesk Sell:** no official connection found. Use a CSV export instead.

Official docs: [Understanding Zendesk Bridge](https://support.zendesk.com/hc/en-us/articles/11398710406554-Understanding-Zendesk-Bridge-and-allowing-external-AI-agents-to-perform-actions-in-Zendesk-EAP) · [Connecting external AI agents](https://support.zendesk.com/hc/en-us/articles/11400026079130-Connecting-external-AI-agents-to-the-Zendesk-MCP-server-or-Zendesk-AI-agents-EAP)

## Any other CRM
1. Search Claude's [connector directory](https://claude.ai/directory).
2. Look for an MCP page on the vendor's own help site. Avoid community copies with similar names.
3. Ask IT whether the company runs its own MCP server.
4. If there's nothing official, use a CSV export or a Google Sheet.
