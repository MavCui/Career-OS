<p align="center">
  <img src="./assets/readme-cover.webp" alt="Career OS: a staircase of documents tied by a red ribbon" width="100%">
</p>

<p align="center">
  <h1 align="center">Career OS</h1>
  <p align="center">The evidence-first Agent Skills system for serious career preparation.</p>
  <p align="center">
    <a href="README_CN.md">中文</a> ·
    <a href="#quick-start">Quick Start</a> ·
    <a href="docs/architecture.md">Architecture</a> ·
    <a href="docs/evaluation.md">Evaluation</a>
  </p>
</p>

[![CI](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml/badge.svg)](https://github.com/MavCui/Career-OS/actions/workflows/ci.yml)

Career OS is a cross-runtime, Markdown-first system of agent skills for high-standard career preparation. It turns scattered resumes, project material, job descriptions, and interview feedback into traceable, reusable, defensible career assets: a Career Profile, project dossiers, a Story Bank, targeted resume content, and interview practice.

It is built for serious preparation, where a polished line has to survive a follow-up. Every formal claim stays tied to evidence and confirmation status. Every artifact works from the same factual boundary.

## Why Career OS

Most career tools work on one resume or one interview. Career OS manages the full life of a career narrative: it starts with raw project material, finds the parts worth developing, confirms facts and boundaries, then carries the same approved material into story banks, resumes, and spoken answers.

The system is deliberately role-, language-, and geography-neutral at runtime. A target-specific model is created from an actual JD, company and product information, and current public research. It does not hard-code a country's hiring norms or a role's weighting.

## Two ways to work

| Path | Best for | Result |
|---|---|---|
| Unified entry | The need is still broad or unclear | `career-os-router` selects the minimum required skills and moves work to the next confirmation gate. |
| Composable skills | The task is already clear | Call a focused skill for a project deep dive, formal mock, debrief, or another bounded task. |

## How it stays truthful

Career OS uses one Candidate Career State that records evidence, claims, experiences, projects, stories, targets, interviews, and gaps. Every claim has a status such as `source-supported`, `user-confirmed`, `candidate`, or `bounded`.

Formal resumes and interview answers may only use confirmed facts or explicitly bounded statements. Industry reasoning is used to find better questions and deeper preparation angles. It never becomes candidate experience by itself. This lets the system raise the bar without turning enrichment into invention.

## Workflow

```text
Career Profile
-> Project Deep Dive
-> Story Bank
-> JD and Company Research
-> Targeted Resume
-> Interview Preparation
-> Practice or Mock
-> Live Interview
-> Debrief and Write-back
```

The router may chain work automatically. It stops for confirmation at three points: Deep-Dive Map scope, high-risk claims, and formal artifact publication.

## Skill Map

| Layer | Skill | Responsibility |
|---|---|---|
| Unified entry | [`career-os-router`](skills/career-os-router/SKILL.md) | Routes intent, selects the minimum necessary skill set, and advances work to confirmation gates. |
| Factual foundation | [`career-state-protocol`](skills/career-state-protocol/SKILL.md) | Governs evidence, claims, conflicts, promotion, and cross-skill consistency. |
| Career assets | [`career-profile-builder`](skills/career-profile-builder/SKILL.md) | Builds the durable profile, capability map, positioning, boundaries, and gaps. |
| Career assets | [`project-deep-dive`](skills/project-deep-dive/SKILL.md) | Creates a Deep-Dive Map and develops defensible product and technical depth. |
| Career assets | [`story-bank-builder`](skills/story-bank-builder/SKILL.md) | Builds a story portfolio around coverage, evidence strength, and follow-up safety. |
| Target opportunity | [`jd-company-research`](skills/jd-company-research/SKILL.md) | Researches a supplied JD, company, and product to create a dynamic Target Model. |
| Target opportunity | [`resume-builder`](skills/resume-builder/SKILL.md) | Produces master or targeted resume content with claim and ATS audits. |
| Interview execution | [`interview-prep`](skills/interview-prep/SKILL.md) | Builds stage-specific question maps, story maps, and training plans. |
| Interview execution | [`answer-coach`](skills/answer-coach/SKILL.md) | Improves one spoken answer, its timing, and follow-up defense. |
| Interview execution | [`mock-interview`](skills/mock-interview/SKILL.md) | Runs coached practice or an uninterrupted formal simulation. |
| Interview execution | [`live-interview`](skills/live-interview/SKILL.md) | Returns an immediately usable answer before intake or analysis. |
| Interview execution | [`interview-debrief`](skills/interview-debrief/SKILL.md) | Captures interview memory, diagnoses performance, and writes learning back. |

## Quick Start

Install the required folders under `skills/` into the skill directory for your agent runtime. Pair every professional skill with `career-state-protocol`; install the complete set plus `career-os-router` for the unified entry point.

```bash
git clone https://github.com/MavCui/Career-OS.git
cp -R Career-OS/skills/* ~/.codex/skills/
```

The core system does not depend on Notion, a document format, or a single model vendor. Other agent runtimes can use their own skills directory.

## Example Requests

```text
Build my Career Profile and identify capability and evidence gaps.

Read these project materials. Show me a Deep-Dive Map before asking questions.

Research this JD and company, then create a stage-specific interview preparation pack.

Run a five-question formal mock. Do not coach me between questions.

I am in the interview now. Give me a 30-second answer.
```

## Evaluation and Release Quality

```bash
python3 -m unittest discover -s tests -v
```

The repository includes anonymous fixtures, pressure scenarios, hard-failure gates, and a human review rubric. Static tests cover structure, references, routing, and critical safety contracts. Fresh-agent behavior is evaluated in a new context using the protocol under [`evals`](evals/README.md).

Read the [architecture](docs/architecture.md), [Career State](docs/career-state.md), [evaluation method](docs/evaluation.md), [migration guide](docs/migration.md), and [changelog](CHANGELOG.md).

## V1 Scope

V1 covers career assets and business or technical interview preparation. It excludes job discovery, application submission, offer comparison, compensation negotiation, algorithms, online coding, and written exams.
