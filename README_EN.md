# Career OS

An Agent Skills system for rigorous AI career development.

[中文](README.md) | [Architecture](docs/architecture.md) | [Evaluation](docs/evaluation.md) | [Migration](docs/migration.md)

Career OS turns resumes, project material, job descriptions, and interview feedback into career assets that remain traceable and reusable. One router, one shared claim protocol, and ten professional skills cover profile building, project depth, story selection, target research, resume content, interview preparation, practice, live support, and debrief.

It does not search for jobs, submit applications, negotiate compensation, or solve coding tests. It helps candidates develop and communicate work they can defend.

## Principles

- **Enrichment by default:** the agent uses current industry standards to find valuable missing depth.
- **Promotion through confirmation:** plausible candidate claims and industry extensions do not become career facts until confirmed.
- **Dynamic calibration:** each Target Model comes from the supplied JD, company, product, and current research.
- **One claim system:** profiles, projects, stories, resumes, and interview answers share evidence and boundaries.
- **Mode integrity:** practice, formal mock, and live interview modes behave differently.

## Architecture

```mermaid
flowchart TD
  U["User request and materials"] --> R["career-os-router"]
  R --> C["career-state-protocol"]
  C --> A["Career assets"]
  C --> T["Target opportunity"]
  C --> I["Interview execution"]
  A --> P["Profile / Project / Story Bank"]
  T --> J["JD research / Resume / Prep"]
  I --> M["Answer / Mock / Live / Debrief"]
  M --> C
```

## Skills

| Skill | Responsibility |
|---|---|
| [`career-os-router`](skills/career-os-router/SKILL.md) | Routes current intent and chains the minimum required skills to a confirmation gate. |
| [`career-state-protocol`](skills/career-state-protocol/SKILL.md) | Governs evidence, claims, conflicts, promotion, and cross-skill consistency. |
| [`career-profile-builder`](skills/career-profile-builder/SKILL.md) | Builds the durable profile, capability map, positioning, boundaries, and gaps. |
| [`project-deep-dive`](skills/project-deep-dive/SKILL.md) | Creates a Deep-Dive Map and develops defensible product and technical depth. |
| [`story-bank-builder`](skills/story-bank-builder/SKILL.md) | Builds a story portfolio based on coverage, evidence, and follow-up safety. |
| [`jd-company-research`](skills/jd-company-research/SKILL.md) | Researches a supplied target and creates a dynamic Target Model. |
| [`resume-builder`](skills/resume-builder/SKILL.md) | Creates master or targeted resume content with claim and ATS audits. |
| [`interview-prep`](skills/interview-prep/SKILL.md) | Creates stage-specific question maps, story maps, and training plans. |
| [`answer-coach`](skills/answer-coach/SKILL.md) | Improves a single spoken answer, timing, and follow-up defense. |
| [`mock-interview`](skills/mock-interview/SKILL.md) | Runs coached practice or an uninterrupted formal simulation. |
| [`live-interview`](skills/live-interview/SKILL.md) | Returns an immediately usable live answer before intake or analysis. |
| [`interview-debrief`](skills/interview-debrief/SKILL.md) | Captures interview memory, diagnoses performance, and writes learning back. |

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

The router auto-chains work and pauses at three gates: Deep-Dive Map scope, high-risk claim confirmation, and formal artifact publication.

## Install

The repository follows the standard Agent Skills directory shape. Install selected folders under `skills/` into your runtime's skill directory. Install `career-state-protocol` with every professional skill; install the full set plus `career-os-router` for the unified entry point.

Codex example:

```bash
git clone https://github.com/ZhanlinCui/Career-OS.git
cp -R Career-OS/skills/* ~/.codex/skills/
```

The core system is independent of Notion, document formats, and model vendors.

## Examples

```text
Build my Career Profile and identify evidence and capability gaps.

Read these project materials. Show me a Deep-Dive Map before asking questions.

Research this JD and company, then build a stage-specific interview prep pack.

Run a five-question formal mock. Do not coach me between questions.

I am in the interview now. Give me a 30-second answer.
```

## Evaluation

```bash
python3 -m unittest discover -s tests -v
```

The repository includes synthetic fixtures, pressure scenarios, hard-failure gates, and a human review rubric. Static tests validate structure and critical behavioral contracts. Fresh-agent behavioral runs use the runtime-neutral protocol under [`evals`](evals/README.md).

## V1 boundary

V1 focuses on career assets and business or technical interviews for AI product, Agent, AI systems, Applied AI, FDE, and solutions work. Coding tests, algorithms, written exams, job discovery, application submission, offers, and compensation are out of scope.
