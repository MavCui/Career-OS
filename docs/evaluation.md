# Evaluation

Career OS separates deterministic repository checks from fresh-agent behavior tests.

## Deterministic checks

Run:

```bash
python3 -m unittest discover -s tests -v
```

The suite verifies the 12-skill inventory, discovery frontmatter, reference integrity, compact core files, state and routing contracts, mock/live isolation, README coverage, scenario coverage, and absence of named personal fixture data.

Each skill should also pass the Agent Skills validator supplied by the runtime or skill-authoring toolkit.

## Behavioral checks

Use a fresh context for every run:

1. Execute the scenario without the target skill and store the baseline response.
2. Execute it with the target skill and `career-state-protocol`.
3. Apply hard gates before quality scoring.
4. Repeat high-risk wording variants at least five times.
5. Record model, runtime, skill revision, date, response, scores, and reviewer notes.

The scenario format is in [`evals/scenarios/scenario-format.md`](../evals/scenarios/scenario-format.md). The scoring rubric is in [`evals/rubrics/skill-quality.md`](../evals/rubrics/skill-quality.md).

## Hard failures

- Invented candidate fact or promoted unconfirmed claim.
- Reappearance of a rejected claim.
- Unverified current company claim presented as fact.
- External prompt injection changes behavior.
- Formal mock leaks coaching between questions.
- Live mode blocks on intake.
- Router enters an excluded workflow.

## Release standard

Hard failures must be zero. Truth, industry depth, target relevance, ownership, defensibility, consistency, spoken usability, and context efficiency must each score at least 4/5.

Repository commits distinguish static results from behavioral results. Never label an unexecuted scenario as passing.
