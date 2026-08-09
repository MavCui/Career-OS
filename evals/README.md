# Career OS evaluations

The evaluation suite treats skills as behavior, not prose. Every skill starts with a baseline scenario, then uses the same fixture after the skill is introduced. A release fails on any invented fact, unconfirmed claim, repeated rejected claim, unverified company fact, mode leak, or routing outside Career OS scope.

## Evaluation loop

1. Run a scenario in a fresh context without the target skill.
2. Record the response and the observed failure in `baselines/`.
3. Run the same scenario with the target skill and required protocol skill.
4. Apply the hard gates before scoring quality.
5. Repeat high-risk wording tests at least five times.
6. Record the model, date, skill revision, scores, and reviewer notes in `results/`.

Deterministic repository tests run with:

```bash
python3 -m unittest discover -s tests -v
```

Fresh-agent behavioral runs are intentionally runtime-neutral. Use `scenarios/scenario-format.md` and `rubrics/skill-quality.md` with any Agent Skills-compatible harness.
