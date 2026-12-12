# Learnings

Generic lessons from real sessions: site behavior, steps that failed, fixes. Personal learnings (preferences, roles, calibration for one person) stay in that person's private learnings doc, never here.

Newest first. Each entry says whether it is already in `SKILL.md`.

## 2026-12-12: first live run (built-in browser)

- **Recommendations URL.** `https://www.linkedin.com/jobs/collections/recommended/` showed "No matching jobs found" for a signed-in account that did have recommendations. `https://www.linkedin.com/jobs/` listed them under "Jobs based on your preferences" and "Jobs that match your profile". In SKILL.md.
- **Job IDs.** Card links on the Jobs home page carry the ID in the `currentJobId` query parameter, not in a `/jobs/view/` path. Cards repeat the title with "(Verified job)"; strip it. In SKILL.md (IDs).
- **Job page text.** The description starts at "About the job". Cut at "Job search smarter", "Set alert for similar jobs", "About the company" or "Looking for talent" to drop upsells and footers. The apply control's label is "Easy Apply to this job" or "Apply on company website". In SKILL.md.
- **Sign-in in the built-in browser.** A Google One Tap popup on LinkedIn's sign-in page blocked the browser's sign-in request card. Closing the tab did not help; the person signed in with Google in the browser pane, then LinkedIn asked them to confirm in its mobile app. The session persisted afterwards. In SKILL.md (Daily run step 3).
- **Chrome extension unavailable.** Claude in Chrome was not connected on the person's machine; the built-in browser worked. Ask before switching browsers in a chat; in scheduled runs, report and skip. In SKILL.md.
- **Screening.** Roles at the person's current employer appeared among recommendations; list them as Not a fit with a reason instead of tailoring. Two roles were far-off seniority (10+ and 12+ years asked). In SKILL.md (`current_employer`).
- **Score drag.** Missing contact details failed the format check on every resume (−10 each). Fill the fact bank's Profile first. Not yet a rule.
