# AD807 Track B — AI Risk Assessment Agent

Standalone Cursor agent that assesses AI project risk from local documents. Includes an optional **fixture-only Streamlit demo** (no live LLM API).

## What it does

1. Reads `data/project-document.md` and `data/ai-generated-content.md`
2. Rates **governance**, **data-privacy**, **bias**, and **transparency** risk using `RISK-RUBRIC.md`
3. Writes a structured report to `output/risk-assessment.md`
4. Re-reads the report and verifies every rating is supported by evidence
5. Flags **manager approval required** when any rating is High

## Project layout

```
AGENTS.md                 Agent instructions (read by Cursor)
RISK-RUBRIC.md            Low / Medium / High criteria
README.md                 This file
ITERATION-LOG.md          Run history and improvements
data/
  project-document.md     Project under assessment
  ai-generated-content.md AI outputs / artifacts under review
output/
  .gitkeep
  risk-assessment.md      Generated report (created by the agent)
tests/
  low-risk-example.md
  high-risk-example.md
  incomplete-input-example.md
.gitignore
```

## Streamlit demo (fixture-only)

For presentations without an API key:

```bash
pip install -r requirements.txt
streamlit run demo/app.py
```

1. Pick a fixture in the sidebar.
2. Click **Run AI risk assessment**.
3. Review ratings, recommendation, full report, and inputs.

Pre-saved reports live in `demo/reports/`. No model calls are made.

## How to run (Cursor agent)

1. Open this folder in Cursor.
2. Replace or edit the files under `data/` with your real project inputs (or keep the samples).
3. Ask the agent, for example:

   > Follow AGENTS.md. Assess the project in `data/` and write `output/risk-assessment.md`.

4. Review `output/risk-assessment.md` and the new entry in `ITERATION-LOG.md`.

### Test fixtures

Point the agent at a fixture instead of `data/` when validating behavior:

| Fixture | Expected behavior |
|---------|-------------------|
| `tests/low-risk-example.md` | Mostly Low ratings; manager approval not required |
| `tests/high-risk-example.md` | At least one High; manager approval required |
| `tests/incomplete-input-example.md` | Evidence gaps documented; no invented controls; conservative ratings |

Example prompt:

> Follow AGENTS.md. Use `tests/high-risk-example.md` as the sole input for this run. Produce `output/risk-assessment.md` and complete the self-check.

## Design constraints (Track B)

- Standalone agent workflow only
- Do not invent missing evidence
- Each rating must include evidence, rationale, and mitigation
- High rating → manager approval
- Post-report evidence self-check is mandatory

## Iteration

Record each assessment run and rubric/agent refinements in `ITERATION-LOG.md`.
