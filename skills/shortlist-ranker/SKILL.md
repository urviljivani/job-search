---
name: shortlist-ranker
description: Ranks reviewed roles into a shortlist of final candidates with a fit score and one-line reasons, and calibrates its weights from the person's approvals.
---

# Shortlist ranker

> **Status: draft** (roadmap phase 4). Not yet tested in a live session.

The ATS score says how well a resume matches a job; the fit score says whether the job is worth applying to. The ranker combines both into a short list the person approves.

## Settings

```
shortlist_size: 5
cadence: weekly                      # weekly | daily
favored_companies: []
compensation_floor: <amount and currency, optional>
locations: <home city, remote, abroad...>
role_type_priority: []               # e.g. [AI systems, backend]
weights: {resume_match: 40, role_fit: 20, practicals: 15, momentum: 15, history: 10}
```

## Gates

A role is considered only if its resume passed `resume-reviewer`, no hard skip applies, and it isn't waiting in `Needs your input`.

## Fit score (0 to 100)

Each part scores 0 to 100; the fit score is the weighted average.

| Part | How it's scored |
| --- | --- |
| Resume match | The reviewed ATS score. |
| Role fit | Seniority and scope match (title and years asked vs the fact bank); domain is one the person targets, weighted by the domain coverage summary. |
| Practicals | Location and remote fit; sponsorship wording for roles abroad; favored company; posted compensation vs the floor (unknown counts as neutral, 50). |
| Momentum | Posting age (newer is better), applicant count (fewer is better; unknown is 50), connections or a referral path at the company. |
| History | Similarity to roles the person approved or rejected before; neutral (50) until there are 5 decisions. |

## Output

A `Shortlist` tab in the tracker: Rank | Company | Role | Fit score | Fit bar | ATS bar | Why (one line) | Top gap | Apply type | Link. Plus a digest at `cadence`, whose first line is how many roles are on the shortlist.

## Calibration

After each round, compare the top `shortlist_size` with what the person approved. Propose weight changes (at most 5 points per part per round) in the learnings doc, with the evidence. Weights change only after the person's yes.

## Rules

- Every reason cites data from the job record, tracker or fact bank.
- The ranker only writes the Shortlist tab and the digest; it never changes a role's status.

## Done when (phase 4)

It produces a top 5 with reasons, and after two weeks of approvals its order matches most of the person's picks.
