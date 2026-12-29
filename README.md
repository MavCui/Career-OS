<p align="center">
  <img src="./assets/readme-cover.webp" alt="Career OS: a staircase of documents tied by a red ribbon" width="100%">
</p>

# Career OS

**English** · [中文](README_CN.md) · [![CI](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml/badge.svg)](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml)

**Never put a line on your résumé that you can't defend in the room.**

AI can make any career sound impressive. Then the interviewer asks one follow-up. Career OS is a set of 12 agent skills that prepares you for that moment: it breaks your story into individual claims, checks what supports each one, and carries only the confirmed ones into your résumé and answers.

<p align="center">
  <img src="./assets/figure-claim-gate.svg" alt="The draft line 'I led an agent platform that improved success by 30%' splits into four claims. Leadership is bounded, the platform is source-supported, the success metric is user-confirmed. The 30% is only a candidate because it has no baseline. The line that ships reads: Led evaluation for an agent platform, measuring task completion on an internal test set. The 30% becomes gap G001." width="100%">
</p>

The 30% isn't deleted. It becomes a gap with a next step, so a strong number can return once you find what is behind it.

## What each status allows

| Status | Meaning | In a résumé or interview? |
|---|---|---|
| `source-supported` | A document you supplied says it | Yes |
| `user-confirmed` | You confirmed it explicitly | Yes |
| `bounded` | True within stated limits | Yes, in that wording only |
| `candidate` | Plausible, not established | Not yet. It becomes a question |
| `industry-inference` | How such systems usually work | No. It only sharpens the questions |
| `rejected`, `stale` | Denied, or contradicted by newer evidence | No. It stays on record so it can't creep back |

When two sources disagree, you see both and decide. The system never picks the more impressive version for you.

## One record, twelve skills

Every skill reads and writes the same Markdown record of evidence, claims, projects, stories and gaps. Something confirmed during a project deep dive is ready for the résumé, and an interview debrief feeds the next round.

| When you want to… | Skill |
|---|---|
| Start without knowing which skill you need | [`career-os-router`](skills/career-os-router/SKILL.md) |
| Map your strengths, positioning and gaps | [`career-profile-builder`](skills/career-profile-builder/SKILL.md) |
| Find the depth in a project you half remember | [`project-deep-dive`](skills/project-deep-dive/SKILL.md) |
| Build stories that survive follow-ups | [`story-bank-builder`](skills/story-bank-builder/SKILL.md) |
| Understand a role from its real job description | [`jd-company-research`](skills/jd-company-research/SKILL.md) |
| Write a master or targeted résumé | [`resume-builder`](skills/resume-builder/SKILL.md) |
| Plan for a specific interview round | [`interview-prep`](skills/interview-prep/SKILL.md) |
| Tighten one spoken answer | [`answer-coach`](skills/answer-coach/SKILL.md) |
| Rehearse, with coaching or without interruption | [`mock-interview`](skills/mock-interview/SKILL.md) |
| Get a usable answer first, analysis later | [`live-interview`](skills/live-interview/SKILL.md) |
| Learn from the interview you just had | [`interview-debrief`](skills/interview-debrief/SKILL.md) |

The twelfth, [`career-state-protocol`](skills/career-state-protocol/SKILL.md), keeps the shared record honest. Install it with any of the others.

The router can chain steps on its own. It stops for you at three points: choosing what to dig into, confirming a high-risk claim, and publishing a formal document.

> Use `live-interview` only where the interviewer allows assistance.

## Start

```bash
npx skills add https://github.com/MavCui/Career-OS
```

Select all 12 for the full system. To install by hand, copy the folders in `skills/` into your agent's skills directory.

Then ask in plain language:

```text
Read these project materials. Show me a Deep-Dive Map before asking questions.

Research this JD and company, then create a preparation pack for each interview stage.

Run a five-question formal mock. Do not coach me between questions.
```

There is no database and no required app. The record is Markdown, and nothing is tied to one country, role or model vendor.

## What has been tested

| | Status |
|---|---|
| Repository contract: structure, references, routing, safety rules | 25 automated tests pass |
| Agent behavior in fresh sessions | Scenarios and rubric are written; **not run yet** |

```bash
python3 -m unittest discover -s tests -v
```

The [evaluation method](docs/evaluation.md) treats an invented fact as an automatic failure, however good the writing is.

**Out of scope for V1:** job search, applications, offers and salary negotiation, coding tests and written exams.

**Read further:** [Architecture](docs/architecture.md) · [Career State](docs/career-state.md) · [Migration](docs/migration.md) · [Changelog](CHANGELOG.md)

## License

Source-available under [PolyForm Noncommercial 1.0.0](LICENSE). Personal, research and educational use is allowed; **commercial use is not**.
