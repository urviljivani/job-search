---
name: domain-scout
description: Builds and refreshes a domain pack (glossary with equivalent vs related terms, skill taxonomy, seniority signals, evidence lists, JD phrasebook, sources) from recent job descriptions and public engineering sources.
---

# Domain scout

> **Status: draft** (roadmap phase 3). Not yet tested in a live session.

Gathers a domain's vocabulary once so every other skill reads and writes it the same way. Packs are generic and public; they never contain anything about a person.

## Pack format: `domains/<slug>.md`

1. **Scope:** what the domain covers, in two or three lines.
2. **Glossary:** a table of Term | One-line definition | Aliases | Equivalent to | Related to.
3. **Skill taxonomy:** core skills, adjacent skills, and what signals senior or staff scope.
4. **Evidence:** for each core skill, the facts and numbers that prove it (for inference serving: throughput, P99 latency, GPU utilization, cost per request).
5. **JD phrasebook:** requirement lines that recur in this domain's JDs, and what kind of fact satisfies each.
6. **Sources:** title, URL and date of every JD, blog post or doc used.
7. **Changelog:** version, date, what changed.

## Steps

1. Collect 20 to 30 recent JDs for the domain: job records from the tracker plus public postings found by web search. Drop duplicates.
2. Read 5 to 10 engineering blog posts, official docs or papers from well-known teams in the domain.
3. Extract candidate terms by frequency; keep terms seen in at least 3 JDs or in the core docs.
4. Define each term in one line, in your own words, with its source.
5. Mark *equivalent* only when sources use two terms for the same thing; otherwise *related*. When unsure, *related*.
6. Draft the taxonomy, evidence lists and phrasebook.
7. Show the draft. Version 1 is used only after the person approves it; later versions show a diff.

## Refresh

Monthly, or when a run reports three or more terms the pack doesn't know (from the learnings doc).

## Rules

- Public sources only. Definitions in your own words; no long quotes.
- No personal data and no claims about any person in a pack.
- A *related* term never counts as evidence anywhere in the system.

## Done when (phase 3)

The first two packs exist and are approved, and jd-analyst and experience-profile use them.
