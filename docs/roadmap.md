# Roadmap: a system of skills

Nine skills, one pipeline: an experience profile keeps the person's facts current and domain-enriched, sources find roles, a JD analyst and domain packs make every job's requirements comparable, the tailor and a dedicated resume reviewer produce a truthful resume, and a ranker turns it all into a short list of final candidates the person approves before anything is applied to.

```mermaid
flowchart TD
  inbox[LinkedIn inbox] --> orch
  email["Email (if connected)"] --> orch
  recs[LinkedIn recommendations] --> orch
  orch["linkedin-job-agent<br/>orchestrator"] --> analyst["jd-analyst (new)<br/>job record + requirement rows"]
  scout["domain-scout (new)<br/>domain packs"] -- terms --> analyst
  analyst --> tailor["jd-resume-tailor<br/>confirmed facts only"]
  mine["Your sources<br/>resume, LinkedIn profile, reviews, updates"] -- build, update --> profile["experience-profile (new)<br/>build, update, enrich"]
  scout -- domain enrichment --> profile
  profile -- facts --> tailor
  tailor --> reviewer["resume-reviewer (new)<br/>truth, ATS, recruiter checks"]
  reviewer --> ranker["shortlist-ranker (new)<br/>fit score, top N"]
  ranker -- shortlist --> you(["You: approve or request changes"])
  you -- changes requested --> reviewer
  you -- approved --> apply["apply-assistant (split out)<br/>submits only on your yes"]
  apply -- learnings --> gardener["skill-gardener (new)<br/>learnings, evals, PRs"]
```

## Skills

| Skill | Status | Owns |
| --- | --- | --- |
| `experience-profile` | new | The person's experience: Build (from resume, LinkedIn profile, reviews, interview questions), Update (on request or after changes, every change confirmed), Domain enrichment (domain tags, industry terms, evidence questions, coverage summary) |
| `linkedin-job-agent` | exists | Orchestration: sources, pacing, tracker, session close |
| `jd-analyst` | new | One normalized job record per JD: requirement rows (must or nice), domain, level, location, sponsorship wording |
| `domain-scout` | new | Domain packs: glossary with *equivalent* vs *related* terms, skill taxonomy, seniority signals, JD phrasebook, sources |
| `jd-resume-tailor` | exists | Tailored resume from fact bank facts only |
| `resume-reviewer` | new | Per-role review (truth, ATS parse test, recruiter read, domain wording) and revisions |
| `shortlist-ranker` | new | Fit score (resume match 40, role fit 20, practicals 15, momentum 15, history 10) and a ranked shortlist with reasons |
| `apply-assistant` | split out | Easy Apply and company-site forms (Workday, Greenhouse, Lever), stops before submit |
| `skill-gardener` | new | Cross-skill learnings, evals, pull requests |

## Experience profile

Every other skill is only as good as what it knows about the person. `experience-profile` writes the fact bank, and only *confirmed* facts reach a resume.

- **Build:** reads the sources the person points to (resume, LinkedIn profile read-only, performance reviews, GitHub, website), drafts experience entries as problem, action, result with exact numbers, marks each fact *confirmed* or *candidate*, and asks at most 10 targeted questions per round.
- **Update (optional, any time):** "update my experience", or a monthly nudge and after promotions, role changes or launches. Shows every change before saving; retired facts are archived with dates, never silently deleted. Gaps that keep appearing in JDs become update questions.
- **Domain enrichment:** tags each fact with its domains using the domain packs, adds the industry term beside internal or generic wording (equivalents only, in a private translation table), asks for the numbers each domain values (for inference serving: throughput, P99 latency, GPU utilization, cost), and writes a domain coverage summary used by `domain-scout` and the ranker. Enrichment changes labels and asks questions; it never adds a claim.

## Domain packs

`domains/<domain>.md`, built from 20 to 30 recent JDs plus engineering blogs and docs, approved by a person before first use. Only *equivalent* terms count as evidence; *related* terms never do. Packs change wording, never claims. Refreshed monthly, or when a run meets three or more unknown terms. A person's internal-name translations stay in their private fact bank.

## Phases

1. **Experience profile: build and update.** Done when: every fact is marked confirmed or candidate; contact details and education are filled; an update round asks 10 or fewer questions and shows every change before saving.
2. **Resume reviewer** + `tools/truth_check.py`. Done when: no untraced bullet and no mismatched number passes review.
3. **JD analyst + domain-scout + domain enrichment**, first packs: LLM inference serving; distributed systems infrastructure. Done when: the same JD analyzed twice gives the same requirement rows; scores move only when evidence moves; every fact carries domain tags and a coverage summary exists.
4. **Shortlist ranker**, Shortlist tab, digest. Done when: top N with reasons; after two weeks of approvals, its order matches most of the person's picks.
5. **Apply assistant + private answer bank.** Done when: one approved role applied end to end, every field shown before the person's yes.
6. **Gardener + evals** (`evals/` with synthetic JDs and fact banks, run in CI). Done when: a change that breaks a truth or scoring rule fails CI before merge.

## Guardrails

- Facts only from the fact bank, which changes only when the person confirms; domain packs and enrichment change words, never claims.
- Nothing is submitted without the person's yes in chat. LinkedIn is read-only during runs.
- Nothing personal in this public repository; evals use synthetic people.
- Learnings add or sharpen rules, never loosen them.
