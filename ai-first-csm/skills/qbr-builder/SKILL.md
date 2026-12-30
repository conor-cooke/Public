---
name: qbr-builder
description: Build a quarterly business review (QBR) for a client. Use when the CSM runs /qbr-builder or asks to prepare a QBR or business review. Produces a narrative, slide outline and talking points from the client folder, CRM and usage data.
---

# QBR builder

1. **Scope it.** Confirm the client, the review period and the audience (exec or day-to-day team).
2. **Gather evidence** from the client folder (`README.md`, `success-plan.md`, `meetings/`, `timeline.md`), the CRM (support tickets, opportunities, renewal) and any usage or performance data the CSM provides.
3. **Build the story:**
   1. Where they were, and the goals we agreed
   2. What we achieved, with numbers
   3. What didn't go to plan, and what we did about it
   4. Recommendations and next-quarter goals
   5. Asks from both sides (including renewal or expansion, where relevant)
4. **Output** to `documents/qbr-{YYYY}-Q{n}/`:
   - `outline.md`: a slide-by-slide outline, with a headline per slide
   - `talking-points.md`: speaker notes, likely questions and answers
   - Optionally, a deck in the CSM's preferred tool
5. **Update** `success-plan.md` with the proposed goals, and `README.md` with the next step, a **Last updated** stamp and an update log line.

A QBR is client-facing, so never include the CSM's own targets or anything else from `context/`.

Use only real figures from the data. Flag any gaps instead of estimating.
