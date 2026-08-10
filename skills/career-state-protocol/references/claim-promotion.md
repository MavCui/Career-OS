# Evidence-to-Claim promotion

## Atomic claims

Split compound statements before confirmation. "I led an agent platform that improved success by 30%" contains at least four claims: leadership, platform scope, success metric, and improvement value.

## Promotion decisions

| Evidence situation | State | Agent action |
|---|---|---|
| Inspected source says it directly | `source-supported` | Record source and exact scope. |
| User explicitly confirms it | `user-confirmed` | Record confirmation date and limits. |
| Plausible but not established | `candidate` | Ask a concrete confirmation question. |
| Industry benchmark or likely architecture | `industry-inference` | Use for depth, design extension, or questioning only. |
| Only part is defensible | `bounded` | Write the exact allowed wording and excluded interpretation. |
| User denies it | `rejected` | Preserve the rejection and remove it from allowed use. |
| New evidence conflicts | `stale` | Stop reuse and resolve the conflict. |

## High-risk claim card

Before promotion, capture:

```markdown
### C### - [claim]
- Proposed status:
- Evidence:
- Exact personal ownership:
- Team contribution:
- Technical or product detail:
- Delivery state:
- Metric: definition, baseline, time range, sample, source
- Attribution and external factors:
- Safe wording:
- Wording that would overclaim:
```

## Conflict protocol

Show both versions, name their sources, and ask which is correct. Do not choose the more impressive version. Preserve the old claim as `stale` or `rejected` after resolution.

## User override

If the user says "use only what I gave you" or an equivalent instruction, disable enrichment for that task. You may organize and clarify source-supported content, but do not add candidate claims, industry extensions, or inferred responsibilities.
