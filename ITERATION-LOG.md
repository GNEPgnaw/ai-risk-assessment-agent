# Iteration Log

## Version 1 — Initial prototype

The agent produced four risk ratings but did not explain how it selected them.

## Version 2 — Added scoring rubric

Created RISK-RUBRIC.md with consistent High, Medium, and Low definitions.

## Version 3 — Added evidence requirements

Required evidence, rationale, and mitigation for every rating. Added a rule preventing the agent from treating missing information as low risk.

## Version 4 — Added checking loop

Required the agent to reread its report, verify all ratings, and correct unsupported conclusions.

## Version 5 — Added edge-case testing

Tested low-risk, high-risk, and incomplete-input scenarios. Improved privacy and escalation recommendations.