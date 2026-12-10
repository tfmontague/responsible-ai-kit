# How I used AI

> Independent portfolio project built with synthetic data. Not affiliated with or endorsed by any employer or client.

- **Repeat runs:** Claude wrote `scripts/repeat_runs.py` and ran each product's evaluation 3 times per version. Two single-run claims didn't hold: the Criteria Reviewer's v2 false alarms average 1.7, not 1; the Lean Waste Analyzer's label gain was noise. Both case studies were corrected the same day.
- **Bug found:** the reviewer intermittently returned malformed tool output (a JSON string with extra data, or stories missing their id). Added validation and up to 3 retries.
- **Judge:** re-scoring the saved Discovery Copilot interviews 3 times gave identical verdicts. Its accuracy was checked by a person, not by another model: I agreed with all 17 verdicts.
- **Documentation:** Claude drafted the four model cards and the checklist from the products' PRDs and evaluation files; I reviewed them against the code.
