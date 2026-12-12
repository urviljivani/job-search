# job-search

Claude skills for a human-in-the-loop job search. The first, `linkedin-job-agent`, finds roles that fit you, tailors a resume for each from facts you've verified, scores it, and waits for your approval. It applies only when you say yes, in chat, for the specific applications you named.

It is not a bot server or an auto-applier. It reads LinkedIn at human pace, never clicks Apply on its own, and never invents experience.

## What it does

```
LinkedIn inbox ─┐
Email (optional)┼─► screen ─► tailor resume ─► ATS score ─► tracker: "Awaiting your review"
Recommendations ┘                                                    │
                                                        you: Approved / Changes requested
                                                                     │
                                   "apply to the approved roles" in chat ─► fill forms ─► your yes ─► submit
                                                                     │
                                                    session close: learnings ─► skill update proposal
```

- **Sources**, in priority order and capped by `max_roles_per_run`:
  1. New conversations in your LinkedIn inbox (recruiter outreach). Only threads that look like opportunities are opened, because opening marks them read, and every opened thread is logged.
  2. Recruiter email, if an email connector (for example Gmail) is available.
  3. Your LinkedIn job recommendations.
- **Screening**: roles at your current employer, far-off seniority, explicit no-sponsorship abroad, or a weak match are listed as "Not a fit" with the reason, never silently dropped.
- **Tailoring**: each resume is built only from your fact bank. Every bullet traces to a fact ID; anything the JD asks for that the bank doesn't support goes in Gaps, never on the resume.
- **ATS score** (0–100) with a bar in the tracker: 70 points for must-haves evidenced, 20 for nice-to-haves, 10 for format checks. See [`tools/ats_score.py`](tools/ats_score.py).
- **Human in the loop**: resumes wait for your review; applications are filled, shown to you field by field, and submitted only after your yes in chat.
- **Learns**: every session ends by recording what changed (site behavior, your corrections, score calibration). Personal learnings go to your private learnings doc; generic improvements are proposed as skill updates or pull requests here.

## Setup

1. **Install the skill.** Upload `skills/linkedin-job-agent/` as a skill in Claude, or copy it to `~/.claude/skills/` for Claude Code.
2. **Create your fact bank** from [`templates/fact-bank.example.md`](templates/fact-bank.example.md): every fact you'd defend in an interview, with exact numbers.
3. **Create a tracker** (Claude Sheets or Google Sheets) and a private **learnings doc** from [`templates/learnings.example.md`](templates/learnings.example.md). The agent adds the tracker columns on first run.
4. **Fill in Settings** in your copy of `SKILL.md` (see [`config/settings.example.yaml`](config/settings.example.yaml)). If your fork is public, keep your filled-in settings out of it.
5. **Sign in to LinkedIn** in the browser the agent uses (the Claude desktop app's built-in browser, or Chrome with Claude in Chrome). Your sign-in is never typed by the agent.
6. Say **"check my LinkedIn"**. When you're happy with the results, schedule it daily: `Use the linkedin-job-agent skill in Daily run mode.` The computer must be on with the browser available at run time.

## Rules it keeps

- Read-only on LinkedIn during runs: no Apply, Save, Connect, Message or Send.
- At most `max_roles_per_run` + 5 page loads per run; it stops at any sign-in wall, CAPTCHA or automation warning.
- Submits only in chat, after your yes for those applications. A sheet status is never a yes.
- Never types passwords or codes; never answers application questions from guesses.
- Learnings can add or sharpen rules, never loosen them.

LinkedIn's User Agreement prohibits bots and automated activity on its site, and accounts can be restricted for it. This agent keeps volume low and leaves every action that changes your account to you, but the risk isn't zero. You decide whether to use it.

## Repository layout

```
skills/README.md                     all nine skills and their status
skills/linkedin-job-agent/SKILL.md   the working agent (self-contained)
skills/<name>/SKILL.md               drafts of the planned skills
tools/ats_score.py                   ATS score from a coverage table (no dependencies)
tests/                               unit tests: python -m unittest discover -s tests
config/settings.example.yaml         every setting, explained
templates/                           fact bank and learnings doc templates
docs/inspiration.md                  open-source projects this drew ideas from
docs/roadmap.md                      the skills plan: nine skills, shared data, six phases
LEARNINGS.md                         generic learnings from real sessions
```

## Roadmap

This skill is the first of a planned system of nine: an experience profile (build, update, domain enrichment), a JD analyst, domain packs, a dedicated resume reviewer and a shortlist ranker working in tandem to produce a short list of final candidates you approve. See the full skills plan in [docs/roadmap.md](docs/roadmap.md).

## Credits

Ideas, not code, from AIHawk, ApplyPilot, Resume-Matcher and JobSpy. See [docs/inspiration.md](docs/inspiration.md).

## License

MIT
