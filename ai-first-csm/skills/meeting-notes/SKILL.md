---
name: meeting-notes
description: Turn a client call's notes or transcript into structured meeting notes, actions and account updates. Use when the CSM runs /meeting-notes, pastes call notes or a transcript, or asks to log a meeting.
---

# Meeting notes analysis

For a Google Meet call with a transcript, `/call-follow-up` finds it, runs these steps and adds a private call review.

1. **Get the input.** Accept rough notes, a transcript, or a recording summary. Ask which client and date if that isn't clear.
2. **Analyse it.** Pull out:
   - Summary (3–5 lines)
   - Decisions made
   - Actions, with owner and due date, split into ours and theirs
   - Sentiment and health signals, quoting what was said
   - Risks (churn signals, blockers, unhappy stakeholders)
   - Opportunities (expansion, new use cases, referrals)
   - New or changed contacts
3. **Save** to `meetings/{YYYY-MM-DD}-{topic}.md`.
4. **Update the client folder:**
   - `README.md`: current state, health, open items, last interaction and next step. Refresh the **Last updated** stamp and add an update log line.
   - `timeline.md`: add the meeting.
   - `contacts/contacts.md`: add or update people.
   - `success-plan.md`: update the status of any goals that were discussed.
5. **Offer follow-ups** (draft only, never send):
   - A follow-up email in Gmail drafts
   - A CRM activity log and tasks (write only once the CSM approves)
