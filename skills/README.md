# Skills

Nine skills make up the job-search system. One is working, one lives in a separate plugin, and seven are drafts written from the [skills plan](../docs/roadmap.md), to be built and tested phase by phase.

| Skill | Status | Phase | Owns |
| --- | --- | --- | --- |
| [linkedin-job-agent](linkedin-job-agent/SKILL.md) | **working** (v2) | done | Orchestration: finds roles in the LinkedIn inbox, email and recommendations, tailors and scores, keeps the tracker, runs Apply mode and session close |
| jd-resume-tailor | **working**, separate plugin | done | Tailored resume from the fact bank, with a source tag on every bullet; not in this repository yet |
| [experience-profile](experience-profile/SKILL.md) | draft | 1 (enrichment: 3) | The person's experience: Build, Update, Domain enrichment of the fact bank |
| [resume-reviewer](resume-reviewer/SKILL.md) | draft | 2 | Per-role review (truth, ATS parse test, recruiter read, domain wording) and revisions |
| [jd-analyst](jd-analyst/SKILL.md) | draft | 3 | One normalized job record per JD, with stable requirement rows |
| [domain-scout](domain-scout/SKILL.md) | draft | 3 | Domain packs: glossary with equivalent vs related terms, taxonomy, evidence lists |
| [shortlist-ranker](shortlist-ranker/SKILL.md) | draft | 4 | Fit score, ranked shortlist with reasons, weight calibration |
| [apply-assistant](apply-assistant/SKILL.md) | draft | 5 | Filling applications in chat; submits only on the person's yes |
| [skill-gardener](skill-gardener/SKILL.md) | draft | 6 | Learnings to skill changes, tests and evals, pull requests |

A draft becomes **working** when its phase's "Done when" check passes in a live session.
