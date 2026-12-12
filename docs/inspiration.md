# Inspiration

This agent borrows ideas from open-source job-search tools. No code was copied from any of them; several are AGPL-3.0, and this repository is MIT.

| Project | License | Idea taken | Deliberately not taken |
| --- | --- | --- | --- |
| [AIHawk / Jobs_Applier_AI_Agent](https://github.com/feder-cr/Jobs_Applier_AI_Agent_AIHawk) | AGPL-3.0 | Keep personal data, job preferences and secrets in separate files; generate a resume per posting instead of one generic resume. | High-volume automatic submission. |
| [ApplyPilot](https://github.com/ibarrajo/ApplyPilot) | AGPL-3.0 | Human takeover when automation hits something it can't handle: here, the `Needs your input` status and the hard stop at sign-in walls and CAPTCHAs. | Fully autonomous applying. |
| [Resume-Matcher](https://github.com/srbhr/Resume-Matcher) | Apache-2.0 | Extract JD keywords, match them against the resume, show the missing ones; report "no basis for a score" instead of a misleading number when the JD is too thin. | A single opaque score: ours shows its arithmetic. |
| [JobSpy](https://github.com/speedyapply/jobspy) | MIT | A normalized job record (title, company, URL, location, date, remote, level) and respect for LinkedIn's early rate limiting: strict per-run caps and pacing. | Scraping search results at scale, proxies. |

## What this agent does differently

- **Human in the loop by design.** Resumes wait for review; submissions need a yes in chat for named applications.
- **Truth over keyword stuffing.** Every bullet cites a fact from the person's own fact bank. Missing keywords become Gaps, not invented claims.
- **Reads, doesn't act, on LinkedIn.** Recommendations, inbox previews and job pages only.
- **Learns from each session.** Site changes, corrections and calibration are written down and proposed as skill updates.
