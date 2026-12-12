# Job search agent system: skills plan

Nine skills, one pipeline: an experience profile keeps your facts current and domain-enriched, sources find roles, a JD analyst and domain packs make every job's requirements comparable, the tailor and a dedicated resume reviewer produce a truthful resume, and a ranker turns it all into a short list of final candidates you approve before anything is applied to.

## At a glance

```mermaid
flowchart TD
  inbox[LinkedIn inbox] --> orch
  email["Email (if connected)"] --> orch
  recs[LinkedIn recommendations] --> orch
  orch["linkedin-job-agent · orchestrator<br/>collects new roles up to max_roles_per_run, paces LinkedIn, keeps the tracker"] --> analyst
  scout["domain-scout · new<br/>domain packs: jargon, synonyms, taxonomy"] -- terms --> analyst["jd-analyst · new<br/>JD to job record and requirement rows"]
  scout -- domain enrichment --> profile["experience-profile · new<br/>your experience: build, update, enrich"]
  mine["Your sources<br/>resume, LinkedIn profile, reviews, updates"] -- build, update --> profile
  analyst --> tailor["jd-resume-tailor<br/>resume from confirmed facts only"]
  profile -- facts --> tailor
  tailor --> reviewer["resume-reviewer · new<br/>truth, ATS and recruiter checks, then fixes"]
  reviewer --> ranker["shortlist-ranker · new<br/>fit score and top candidates, with reasons"]
  ranker -- shortlist --> you(["You: approve, or request changes"])
  you -- changes requested --> reviewer
  you -- approved --> apply["apply-assistant · split out<br/>fills forms, submits only on your yes"]
  apply -- learnings --> gardener["skill-gardener · new<br/>learnings from every skill, evals, updates"]
```

Roles flow down; your experience flows in from the side, built and updated from your sources and enriched with each domain's terms; nothing is applied to until you approve it, and every skill's learnings flow to the gardener.

## Skills

Two skills exist today; six are new and one is split out of the orchestrator. Each owns one job and hands a defined artifact to the next.

| Skill | Status | Owns | Reads | Writes |
| --- | --- | --- | --- | --- |
| experience-profile | new | Your experience: builds the fact bank from your sources, updates it when you ask, enriches it with domain terms | Resume, LinkedIn profile, reviews, your answers, domain packs | Fact bank (confirmed facts), domain coverage summary |
| linkedin-job-agent | exists (v2) | Orchestration: collects roles from inbox, email and recommendations up to `max_roles_per_run`, paces LinkedIn, keeps the tracker, runs session close | Settings, learnings doc | Tracker rows, learnings |
| jd-analyst | new | Turns any JD into one normalized job record: requirement rows (must or nice), domain, level, location, sponsorship wording | JD text, domain packs | Job record |
| domain-scout | new | Builds and refreshes domain packs: glossary, equivalent terms, skill taxonomy, seniority signals | Recent JDs, engineering blogs, official docs | `domains/<domain>.md` |
| jd-resume-tailor | exists | Tailored resume built only from confirmed facts | Job record, fact bank, domain pack | Resume draft, coverage table |
| resume-reviewer | new | Per-role review before you see it (truth, ATS, recruiter read, domain wording) and revisions when you request changes | Resume draft, fact bank, domain pack, your past edits | Fixes, review notes, questions, re-score |
| shortlist-ranker | new | Fit score and a ranked shortlist of final candidates, each with its reasons | Tracker, job records, domain coverage summary, your preferences, learnings | Shortlist tab, digest |
| apply-assistant | split out (later) | Fills Easy Apply and company-site forms, stops before submit | Approved rows, answer bank | Filled forms, Applied status |
| skill-gardener | new (later) | Consolidates learnings across skills, runs evals, opens pull requests | Learnings, `LEARNINGS.md`, evals | Skill proposals, pull requests |

## Your experience: experience-profile

Every other skill is only as good as what it knows about you. experience-profile builds that picture once, keeps it current, and enriches it with each domain's vocabulary. Its output is the fact bank, and only confirmed facts reach a resume.

**1. Build** (first run)

- Reads the sources you point it to: your current resume, your LinkedIn profile (read-only), performance reviews or self-assessments, GitHub and your website, and what you've already told Claude.
- Drafts experience entries: role, dates, scope, and facts written as problem, action and result, with exact numbers.
- Marks each fact *confirmed* (you said it or approved it) or *candidate* (found in a source, waiting for you).
- Asks short, targeted questions to fill gaps, at most 10 per round, for example "After the migration, what changed, and by how much?"

**2. Update** (your option, any time)

- Say "update my experience", or let it nudge you monthly and after a promotion, role change or launch.
- It asks what changed since the last update, drafts new or revised facts, and shows you every change before saving. Nothing you didn't confirm is saved.
- Retired facts are archived with their dates, never silently deleted.
- Gaps that keep showing up in job descriptions (for example, many roles asking for Python) become update questions.

**3. Domain enrichment**

- Tags each experience entry and fact with the domains it belongs to, using domain-scout's packs.
- Adds the industry-standard term beside internal or generic wording, only where the terms are true equivalents, in your private translation table.
- Uses each pack's list of what counts as evidence to ask for missing numbers (for inference serving: throughput, P99 latency, GPU utilization, cost).
- Writes a domain coverage summary: where your evidence is strong, where it's thin, and which target domains it supports. domain-scout and the ranker use it to decide what to look for.

Enrichment never adds a claim. It changes labels and asks questions; facts still come only from you.

## Domain knowledge: domain-scout

The same experience is described in different words across companies and teams, so a resume can miss a keyword screen while having the evidence. domain-scout gathers a domain's vocabulary once, and every other skill uses it.

**What a domain pack holds** (`domains/<domain>.md`, one per domain):

- **Glossary:** each term, a one-line definition, its aliases, and links marked *equivalent* (same thing, different name) or *related* (nearby, not the same). Only equivalents ever count as evidence.
- **Skill taxonomy:** core skills, adjacent skills, and what signals senior or staff scope in this domain.
- **JD phrasebook:** requirement lines that recur in this domain's JDs, and what kind of fact satisfies each.
- **Sources:** the JDs, engineering blogs and docs it was built from, with dates.

Your own internal-name translations (for example, an in-house cache or serving system and its industry term) stay in your private fact bank's Confidentiality section, never in a public pack.

**How it's built:** given a domain name, it reads 20 to 30 recent JDs (from your tracker plus public postings) and a handful of engineering blogs and official docs, extracts terms by frequency, defines them, and marks equivalences conservatively. You approve version 1 of each pack before it's used.

**How the other skills use it:**

- experience-profile tags your facts with their domains and industry terms, and asks for the numbers each domain values.
- jd-analyst merges requirement rows that are equivalents, so two runs on the same JD produce the same table.
- The ATS score counts "clear equivalent" the same way every time.
- jd-resume-tailor uses the JD's own term when a fact supports it.
- resume-reviewer flags generic or outdated wording and proposes the domain term, only where a fact backs it.

**Refresh:** monthly, or sooner when a run meets three or more terms its pack doesn't know.

**Suggested first packs:** LLM inference and serving infrastructure; large-scale distributed systems and storage; ads, search and ranking infrastructure; AI agents and evals.

## Resume reviewer: resume-reviewer

A dedicated skill that reviews and updates resumes, so the tailor can stay fast and the review stays strict. It works in two modes. Your fact bank itself is built and kept current by experience-profile; the reviewer works on resumes.

**1. Role review** (every tailored resume, before you see it)

- **Truth check:** every bullet traces to fact IDs and every number matches the bank exactly. A small deterministic tool (`tools/truth_check.py`) does the number matching, so it can't be talked out of it.
- **ATS check:** single column, standard headings, contact details, length, and a parse test: export to PDF, extract the text, and confirm the sections and keywords survive.
- **Recruiter read:** in 6 to 8 seconds, does the top third say why you for this role? Is the first bullet under each job its strongest match? Are internal names translated?
- **Domain refinement:** swaps generic wording for the JD's domain term from the pack, only where a fact supports it.
- **Output:** the fixes applied, a short review note, questions for you, and a re-scored ATS. Only then does the row move to Awaiting your review.

**2. Revision** (rows you set to Changes requested)

- Applies Your feedback and the doc's comments, replies in each comment thread, and explains anything it declined because no fact supports it.

**Learns:** an edit you make to two resumes in the same way becomes a style rule (for example, "lead with serving work for AI roles").

## Shortlist: shortlist-ranker

The ATS score says how well a resume matches a job; it doesn't say whether the job is worth applying to. The ranker adds a **fit score** and turns everything into a short list of final candidates.

**Gates first.** A role reaches the shortlist only if the resume passed review, no hard skip applies, and nothing is waiting in Needs your input.

**Fit score (0 to 100), starting weights:**

| Part | Weight | From |
| --- | --- | --- |
| Resume match | 40 | ATS score after review |
| Role fit | 20 | Seniority and scope match; domain is one you target |
| Practicals | 15 | Location, remote, sponsorship wording, company preferences you set |
| Momentum | 15 | Posting age, applicant count, connections at the company (shown on LinkedIn job pages) |
| Your history | 10 | How you rated similar roles before (learned) |

The weights are a starting point. After each round, the ranker compares its order with what you approved and proposes adjusted weights through the learnings doc.

**Output:** a Shortlist tab in the tracker with the top N (setting, default 5): role, company, ATS bar, fit bar, one line on why, the top gap, and apply type. A digest at the cadence you pick. You set Approved, and Apply mode takes it from there.

## Shared data

The skills work in tandem by reading and writing the same few artifacts, never by passing chat text. Anything about you stays private; only generic material goes to this public repository.

| Data | Lives in | Visibility | Written by | Read by |
| --- | --- | --- | --- | --- |
| Experience sources: resume, LinkedIn profile, reviews | where you keep them | private | you | experience-profile |
| Fact bank, with domain tags and your translation table | Claude Doc | private | experience-profile, only with your confirmation | tailor, reviewer, analyst, ranker |
| Domain coverage summary | fact bank | private | experience-profile | domain-scout, ranker |
| Job record | tracker row + the role's Review tab | private | jd-analyst | tailor, reviewer, scorer, ranker |
| Domain packs | repo `domains/` | public | domain-scout | experience-profile, analyst, tailor, reviewer |
| Tracker: Opportunities and Shortlist tabs | Claude Sheets | private | orchestrator, ranker | you, every skill |
| Resume docs | Claude Docs | private | tailor, reviewer | you, apply-assistant |
| Answer bank: salary, notice period, visa, relocation answers | private doc | private | you | apply-assistant |
| Learnings | private learnings doc and public `LEARNINGS.md` | both | every skill at session close | every skill at start, gardener |
| Evals | repo `evals/` | public, synthetic people only | gardener | CI |

**Job record** (fields borrowed from JobSpy's normalized job post): id, source, company, title, level, location, remote, posted, applicants, connections, apply type, URL, sponsorship wording, domain, requirement rows (text, must or nice, equivalents), JD text.

## Roadmap

Six phases, in order of what moves results most. Each phase ships as a pull request to this repository plus a skill proposal card, and is done only when its check passes.

1. **Experience profile: build and update.** The experience-profile skill's Build and Update modes, starting from your current fact bank and the sources you choose.
    - Done when: contact details and education are filled; every fact is marked confirmed or candidate; an update round asks 10 or fewer questions and shows every change before saving.
2. **Resume reviewer.** The resume-reviewer skill (role review and revision) and `tools/truth_check.py`.
    - Done when: on a set of real tailored resumes it finds no untraced bullet and every number matches the bank, and format-check failures clear once phase 1 is done.
3. **JD analyst, domain packs and domain enrichment.** The jd-analyst skill, the job record format, the domain-scout skill, the first two packs (LLM inference serving; distributed systems infrastructure), and experience-profile's enrichment step.
    - Done when: the same JD analyzed twice gives the same requirement rows; a score changes only when the evidence changes; every fact carries domain tags and a domain coverage summary exists.
4. **Shortlist.** The shortlist-ranker skill, the Shortlist tab and the digest.
    - Done when: it produces a top 5 with reasons, and after two weeks of your approvals its order matches most of your picks.
5. **Apply assistant and answer bank.** Apply mode split into its own skill, with notes for Easy Apply and the common company-site systems (Workday, Greenhouse, Lever), and your private answer bank.
    - Done when: one approved role is applied end to end, every field shown to you before your yes.
6. **Gardener and evals.** The skill-gardener skill, `evals/` with synthetic JDs and fact banks, and CI that runs them.
    - Done when: a skill change that breaks a truth or scoring rule fails CI before it can merge.

## Guardrails

- Facts come only from your fact bank, and the fact bank changes only when you confirm. Domain packs and enrichment change words, never claims; a *related* term never counts as evidence.
- Nothing is submitted without your yes in chat, for the applications you name. LinkedIn is read-only during runs.
- Nothing personal goes in this public repository. Evals use synthetic people.
- Learnings can add or sharpen rules, never loosen them.

## Decisions each user makes

1. **Experience sources:** which experience-profile reads first (resume, LinkedIn profile, performance reviews, GitHub, or all), and whether it nudges monthly or only on changes you mention.
2. **First domains:** which domain packs to build first.
3. **Shortlist:** size (default 5) and digest cadence (daily or weekly).
4. **Ranker preferences:** companies to favor, a compensation floor, locations (home city, remote, abroad), and which role types rank higher.
5. **Answer bank:** whether to keep answers like expected salary and notice period in a private doc that only the apply assistant reads.
