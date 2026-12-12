---
name: skill-gardener
description: Collects learnings from every job-search skill, turns repeated ones into proposed skill changes, runs tests and evals, and opens pull requests to the repository with the person's yes.
---

# Skill gardener

> **Status: draft** (roadmap phase 6). Not yet tested in a live session.

Keeps the system improving without letting it drift. Every skill writes learnings at session close; the gardener turns them into reviewed, tested changes.

## Inputs

- The private learnings doc ("Rules learned", "Site notes", "Proposed skill changes", "Sessions").
- `LEARNINGS.md`, `skills/*/SKILL.md`, `tests/` and `evals/` in this repository.

## Steps

1. Read learnings recorded since the last run; group them by skill and topic.
2. Promote a learning to a rule candidate when it has held twice, or when the person stated it as a rule.
3. Reject any candidate that would loosen a hard rule (read-only browsing, approval before submit, facts only from the fact bank, nothing personal in the repo).
4. Draft the smallest edit to the target `SKILL.md`. Personal rules go to the person's own copy; generic ones go to this repository.
5. Run `python -m unittest discover -s tests` and the eval cases.
6. Propose: a skill proposal card for the person's copy and, with their yes, a branch and pull request here, with the test and eval results in the description.
7. Add generic lessons to `LEARNINGS.md`, and mark the private learnings as applied.

## Evals

`evals/<case>/` holds a synthetic JD, a synthetic fact bank, and `expected.json`: requirement rows and must flags, a score range, and claims that must not appear. Failing evals block the pull request.

## Rules

- Never loosen a hard rule. Never put personal data in this repository. Never merge without the person's yes.

## Done when (phase 6)

A skill change that breaks a truth or scoring rule fails CI before it can merge.
