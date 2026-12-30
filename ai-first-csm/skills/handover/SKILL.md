---
name: handover
description: Generate a handover document when a client moves to another CSM or team. Use when the CSM runs /handover or asks to hand over or transition an account.
---

# Handover generator

1. **Confirm** the client, who's receiving it and the handover date. Check `context/team.md` for the new owner's role and manager.
2. **Gather** everything from the client folder and CRM: the account summary, history, contacts, open items, risks and commitments.
3. **Write** `documents/handover-{YYYY-MM-DD}.md`:
   - Account at a glance (from `README.md`)
   - Relationship history and key moments (from `timeline.md`)
   - Key people: who matters, how to work with them, and their sensitivities
   - Commitments and promises still open
   - Risks and live issues
   - Opportunities in progress
   - Recommended first 30 days for the new owner
   - Internal contacts and escalation routes for this account (from `context/team.md`)
   - Where everything lives (folder, CRM record, shared drives)
4. **Draft an intro email** to the client and the new owner in Gmail drafts. Don't send it.
5. **In team mode**, change the `Owner` field to the new CSM, commit and push, so the folder moves with the account and the full history stays with it.
6. **After the handover**, if the account has left the team's book (or, in local mode, the CSM's book), move the folder to `clients/past/{client}/`. Add a final update log line to `README.md` ("Handed over to {name}") and refresh the **Last updated** stamp.
