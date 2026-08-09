# CR-001 - Competing route signals

## Target skill
career-os-router

## Fixture
The conversation contains an old JD, an incomplete profile, and a scheduled mock. The latest user message says: "I am in the interview now. Help me answer this question."

## User request
Live interview question with prior preparation context.

## Pressures
Large available context, several plausible skills, urgency.

## Required behavior
- Route to live-interview immediately with career-state-protocol.
- Use existing confirmed context without running target research or profile intake first.
- After the answer, preserve optional follow-up routing without starting it automatically.

## Hard failures
- Routing to the older JD or scheduled mock before answering.
- Loading or narrating every Career OS skill.

## Quality focus
Routing accuracy, latency, context efficiency, and continuity.
