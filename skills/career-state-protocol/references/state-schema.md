# Candidate Career State schema

Use only sections needed by the current workflow. Preserve stable IDs and append a short change note when facts move between states.

```markdown
# Candidate Career State
Last updated: YYYY-MM-DD

## Profile
- Positioning:
- Career direction:
- Capabilities:
- Preferences and constraints:
- Approved framings:
- Known gaps:

## Evidence Ledger
### E001 - [source label]
- Type: resume | document | repository | transcript | user statement | public source
- Reference:
- Extract:
- Date inspected:
- Supports: [C IDs]
- Notes:

## Claim Registry
### C001 - [atomic statement]
- Status: source-supported | user-confirmed | candidate | industry-inference | bounded | rejected | stale
- Evidence: [E IDs]
- Scope:
- Ownership:
- Delivery state:
- Metric definition:
- Attribution:
- Allowed use: profile | project | story | resume | interview | none
- Last confirmed:
- Conflict notes:

## Experiences
### X001 - [organization or context]
- Period:
- Role:
- Projects: [P IDs]
- Claims: [C IDs]

## Projects
### P001 - [project]
- Experience: X001
- Problem and stakes:
- Personal role:
- Decisions:
- System or product:
- Data and evaluation:
- Results and limits:
- Claims: [C IDs]
- Gaps: [G IDs]

## Story Bank
### S001 - [story]
- Source project: P001
- Competency signals:
- Claims: [C IDs]
- Strength: 1-5
- Follow-up risks:
- Use count:
- 30-second version:
- 90-second version:
- Deep-dive map:

## Targets
### T001 - [company and role]
- JD source:
- Research date:
- Stage and format:
- Dynamic capability model:
- Candidate strengths:
- Candidate gaps: [G IDs]
- Story map: [S IDs]

## Interviews
### I001 - [target and round]
- Target: T001
- Date:
- Mode: preparation | practice | mock | live | real
- Questions:
- Story use:
- Signals and feedback:
- Outcome:
- Write-backs:

## Gaps
### G001 - [gap]
- Type: evidence | claim | story | capability | target | interview
- Priority:
- Why it matters:
- Next question or action:
```

## Update rules

- Reuse an object ID when correcting the same object. Create a new ID for a distinct fact or event.
- Never delete a rejected or stale claim to make the state look cleaner.
- Keep raw evidence separate from polished wording.
- A project or story can reference many claims; a claim can be reused across artifacts.
- Target-specific interpretation belongs under `T###`, not in the stable profile.
