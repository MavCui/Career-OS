# Architecture

Career OS uses a hub-and-spoke skill architecture. The router handles intent and continuity; the state protocol owns facts and cross-skill invariants; professional skills own one career task each.

## Layers

```mermaid
flowchart LR
  R["Router"] --> S["State protocol"]
  S --> A["Asset layer"]
  S --> T["Target layer"]
  S --> I["Interview layer"]
  A --> T
  T --> I
  I --> S
```

- **Asset layer:** Career Profile, project dossiers, and Story Bank.
- **Target layer:** JD/company research, Target Model, resume, and prep pack.
- **Interview layer:** answer coaching, mock, live assistance, and debrief.

Professional skills depend on `career-state-protocol`, not on a storage application. A host may keep state in context, Markdown, a database, or another system while preserving the logical schema.

## Context loading

The router loads the protocol and the minimum necessary professional skill. Reference files stay outside the core `SKILL.md` and load only when their workflow requires them. This keeps discovery descriptions small and avoids putting the entire Career OS in every context.

## Confirmation gates

Automatic chaining stops at:

1. Deep-Dive Map scope selection.
2. High-risk claim confirmation or conflict resolution.
3. Publication of a formal career artifact.

Live mode bypasses intake before the first answer. It does not bypass claim safety.

## Dynamic AI depth

The shared AI excellence lenses cover product workflow, Agent architecture, model and context strategy, data and evals, reliability, economics, safety, enterprise delivery, judgment, ownership, and learning. A Target Model selects relevant lenses from the supplied JD and current research. The library is diagnostic; it is not a fixed role scorecard.

## Design influences

The system preserves evidence boundaries and project dossiers from the earlier project retrospective skill; mode separation and interview rubrics from the earlier AI interview coach; persistent source-of-truth and approved framing ideas from career profile builders; workflow consistency and feedback write-back from `ai-job-search`; and natural conversational intake from career interview skills. Career OS combines those ideas under one claim protocol instead of copying their storage or command architecture.
