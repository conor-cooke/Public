---
name: call-prep
description: Prepare a CSM for an upcoming client call. Use when the CSM runs /call-prep or asks to prep for a meeting with a client. Builds a one-page brief from the client folder, CRM, recent emails and the calendar invite.
---

# Call prep

1. **Find the meeting.** Ask which client and call, or find the next one in Google Calendar. Note the attendees, agenda and invite notes.
2. **Gather context.** Read `clients/current/{client}/README.md` first, then the last 2–3 files in `meetings/`, `success-plan.md` and open items. Check the CRM for open tickets, opportunities and renewal date, and Gmail for threads since the last meeting.
3. **Know the attendees.** Match them to `contacts/contacts.md`: role, stance and what they care about. Flag anyone new.
4. **Write the brief** to `meetings/{YYYY-MM-DD}-{topic}-prep.md`:
   - Purpose of the call, and what a good outcome looks like
   - What's changed since last time
   - Open items and promises we made
   - Risks to handle, and opportunities to raise, with the colleague to involve from `context/team.md` where one is listed
   - Suggested agenda and 3–5 questions to ask
   - Attendee notes
5. **Update the account summary.** Add an update log line to `README.md` ("Call prep for {date}") and refresh the **Last updated** stamp.

Keep the brief to one page. Show it in chat as well. If `context/me/targets.md` is filled in, say in chat which targets this account affects. Don't write targets into the brief, because teammates can see it in a shared workspace.
