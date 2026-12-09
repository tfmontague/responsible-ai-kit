# Responsible AI Evaluation Kit

Evaluation runs, a checked judge, model cards and a reusable risk checklist for the other four portfolio projects.

> Independent portfolio project built with synthetic data. Not affiliated with or endorsed by any employer or client.

| | |
| --- | --- |
| **AI technique** | Evaluation design, LLM-as-judge with human spot checks, model cards |
| **Results** | [docs/results.md](docs/results.md) |
| **Model cards** | [Capacity Forecaster](docs/model-cards/capacity-forecaster.md) · [Discovery Copilot](docs/model-cards/discovery-copilot.md) · [Criteria Reviewer](docs/model-cards/acceptance-criteria-reviewer.md) · [Lean Waste Analyzer](docs/model-cards/lean-waste-analyzer.md) |
| **Risk checklist** | [docs/ai-risk-checklist.md](docs/ai-risk-checklist.md) |
| **Case study / PRD** | [docs/case-study.md](docs/case-study.md) · [docs/prd.md](docs/prd.md) |
| **Portfolio** | [portfolio.lean6.org](https://portfolio.lean6.org) |

## What repeating the runs changed

| Repeat-run results (3 runs each, evaluation on invented data) | v1 | v2 |
| --- | --- | --- |
| Criteria Reviewer: false alarms on clean stories, original sets | 4 to 7 (5.7) | 1 to 3 (1.7) |
| Criteria Reviewer: false alarms, held-out sets | 5 to 9 (6.7) | 3 to 4 (3.3) |
| Lean Waste Analyzer: labels exact, original 37 | 34 to 35 (34.3) | 34 to 35 (34.7) |
| Lean Waste Analyzer: labels exact, held-out 20 | 19 to 20 (19.7) | 18 to 19 (18.7) |
| Discovery Copilot judge: verdicts changed across 3 runs | | 0 of 17 |

## Run it

Clone this repo next to the four project repos, then with `ANTHROPIC_API_KEY` set in your environment:

```bash
pip install anthropic
python scripts/repeat_runs.py p2        # re-judge the Discovery Copilot's saved interviews 3 times
python scripts/repeat_runs.py p3 v2     # Acceptance Criteria Reviewer, 3 runs (v1 or v2)
python scripts/repeat_runs.py p4 v2     # Lean Waste Analyzer labels, 3 runs (v1 or v2)
```

Raw results are in `results/`.
