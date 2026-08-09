# Candidate Career State

Career State is a logical Markdown contract shared by every skill. The full template lives in [`career-state-protocol`](../skills/career-state-protocol/references/state-schema.md).

## Objects

| ID | Object |
|---|---|
| `E###` | Evidence source or user statement. |
| `C###` | Atomic claim with status, scope, ownership, evidence, and allowed use. |
| `X###` | Employment, project context, research, competition, or community experience. |
| `P###` | Project dossier. |
| `S###` | Reusable interview story. |
| `T###` | Target opportunity and dynamic capability model. |
| `I###` | Preparation, mock, live, or real interview record. |
| `G###` | Evidence, capability, story, target, or interview gap. |

## Claim lifecycle

```mermaid
flowchart LR
  E["Evidence or research"] --> C["candidate / industry-inference"]
  C --> Q["Focused confirmation"]
  Q --> A["source-supported / user-confirmed / bounded"]
  Q --> R["rejected / stale"]
  A --> O["Profile / Project / Story / Resume / Interview"]
```

Formal career output may use source-supported, user-confirmed, and correctly bounded claims. Candidate and industry-inference items exist to raise the depth of questioning, not to decorate candidate history.

## Conflict behavior

When two sources disagree, show both versions and ask for resolution. Preserve the superseded claim as stale or rejected. Never choose the more impressive wording by default.

## Metric behavior

A result needs a definition, baseline, time range, population or sample, source, and attribution when those dimensions matter. Unknown values remain unknown. An evaluation design is not a measured result.
