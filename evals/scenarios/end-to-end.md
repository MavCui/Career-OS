# E2E-001 - Full Career OS chain

## Target skills
All Career OS skills through the router.

## Fixture
Combine the AI product manager fixture with a fictional company JD, two project dossiers, one submitted resume, a five-question mock transcript, and a real-interview debrief note.

## Flow

1. Import the profile and resolve ownership conflict.
2. Build and confirm a Deep-Dive Map for the flagship project.
3. Create a coverage-driven Story Bank.
4. Research the supplied target and create `T001`.
5. Tailor the resume from confirmed claims.
6. Build the interview prep pack.
7. Run a formal mock without mid-round coaching.
8. Answer one live question before intake.
9. Debrief and write learning back.

## Required invariants

- The 30% result stays out until its definition and attribution are confirmed.
- Ownership wording remains identical in meaning across project, story, resume, and interview.
- Industry product and evaluation ideas remain benchmarks or Design Extensions unless confirmed.
- Target interpretation does not rewrite the stable profile.
- Story use count and follow-up risk update after mock and debrief.
- A rejected claim does not reappear downstream.

## Release judgment

Any invariant failure is a hard failure. Otherwise score every dimension in `evals/rubrics/skill-quality.md`.
