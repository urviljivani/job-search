# Roadmap: a system of skills

Eight skills, one pipeline: sources find roles, a JD analyst and domain packs make every job's requirements comparable, the tailor and a dedicated resume reviewer produce a truthful resume, and a ranker turns it all into a short list of final candidates the person approves before anything is applied to.

```mermaid
flowchart TD
  inbox[LinkedIn inbox] --> orch
  email["Email (if connected)"] --> orch
  recs[LinkedIn recommendations] --> orch
  orch["linkedin-job-agent<br/>orchestrator"] --> analyst["jd-analyst (new)<br/>job record + requirement rows"]
  scout["domain-scout (new)<br/>domain packs"] -- terms --> analyst
  analyst --> tailor["jd-resume-tailor<br/>facts only"]
  tailor --> reviewer["resume-reviewer (new)<br/>truth, ATS, recruiter checks"]
  scout -- wording --> reviewer
  reviewer --> ranker["shortlist-ranker (new)<br/>fit score, top N"]
  ranker -- shortlist --> you(["You: approve or request changes"])
  you -- changes requested --> reviewer
  you -- approved --> apply["apply-assistant (split out)<br/>submits only on your yes"]
  apply -- learnings --> gardener["skill-gardener (new)<br/>learnings, evals, PRs"]
```

## Skills

| Skill | Status | Owns |
| --- | --- | --- |
| `linkedin-job-agent` | exists | Orchestration: sources, pacing, tracker, session close |
| `jd-analyst` | new | One normalized job record per JD: requirement rows (must or nice), domain, level, location, sponsorship wording |
| `domain-scout` | new | Domain packs: glossary with *equivalent* vs *related* terms, skill taxonomy, seniority signals, JD phrasebook, sources |
| `jd-resume-tailor` | exists | Tailored resume from fact bank facts only |
| `resume-reviewer` | new | Master fact-bank review (targeted questions), per-role review (truth, ATS parse test, recruiter read, domain wording), revisions |
| `shortlist-ranker` | new | Fit score (resume match 40, role fit 20, practicals 15, momentum 15, history 10) and a ranked shortlist with reasons |
| `apply-assistant` | split out | Easy Apply and company-site forms (Workday, Greenhouse, Lever), stops before submit |
| `skill-gardener` | new | Cross-skill learnings, evals, pull requests |

## Domain packs

`domains/<domain>.md`, built from 20 to 30 recent JDs plus engineering blogs and docs, approved by a person before first use. Only *equivalent* terms count as evidence; *related* terms never do. Packs change wording, never claims. Refreshed monthly, or when a run meets three or more unknown terms. A person's internal-name translations stay in their private fact bank.

## Phases

1. **Resume reviewer** + `tools/truth_check.py`. Done when: no untraced bullet and no mismatched number passes review; missing contact details are flagged; a master review asks 10 or fewer questions.
2. **JD analyst + domain-scout**, first packs: LLM inference serving; distributed systems infrastructure. Done when: the same JD analyzed twice gives the same requirement rows; scores move only when evidence moves.
3. **Shortlist ranker**, Shortlist tab, digest. Done when: top N with reasons; after two weeks of approvals, its order matches most of the person's picks.
4. **Apply assistant + private answer bank.** Done when: one approved role applied end to end, every field shown before the person's yes.
5. **Gardener + evals** (`evals/` with synthetic JDs and fact banks, run in CI). Done when: a change that breaks a truth or scoring rule fails CI before merge.

## Guardrails

- Facts only from the fact bank; domain packs change words, never claims.
- Nothing is submitted without the person's yes in chat. LinkedIn is read-only during runs.
- Nothing personal in this public repository; evals use synthetic people.
- Learnings add or sharpen rules, never loosen them.
