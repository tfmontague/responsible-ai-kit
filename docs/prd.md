# PRD: Responsible AI Evaluation Kit

> Independent portfolio project built with synthetic data. Not affiliated with or endorsed by any employer or client.

## 1. Document information

| Field | Value |
| --- | --- |
| Product | Responsible AI Evaluation Kit |
| Author | Topaz Montague |
| Status | Approved for prototype |
| Version | 1.0 |
| Last updated | December 9, 2026 |
| Related | [Case study](case-study.md) · [Results](results.md) · [Model cards](model-cards/) · [Risk checklist](ai-risk-checklist.md) |

## 2. Summary

AI features ship on the strength of a demo and one good evaluation run. The kit is the evaluation and governance layer for the other four products in this portfolio: repeatable evaluation runs, a check on any model that grades another model, a model card per product and a reusable risk checklist. Its output is pages a product team, a reviewer or a customer can read.

## 3. Problem statement

- **Who:** product managers shipping AI features, and the reviewers (security, compliance, customers) who must trust them.
- **Evidence (from building the four products):** single evaluation runs flattered two of four products; an LLM judge was used without a human check; one product passed every automated check while still producing wrong output.
- **Cost of doing nothing:** decisions made on numbers that don't hold, and risks found by customers instead of the team.

## 4. Goals and non-goals

**Goals** (metrics in section 12)
- G1. Every reported AI quality number comes with its run-to-run range.
- G2. Every model-graded result has a human check.
- G3. Every product has a model card and a completed risk checklist.

**Non-goals**
- A general evaluation platform or tooling for other teams.
- Fairness testing across demographic groups (no people are classified by these products).
- Certification against a formal standard.

## 5. Users and personas

| Persona | Role | Goal | Pain point | Decision they make |
| --- | --- | --- | --- | --- |
| Priya | Product manager | Ship AI features she can defend | One good run looks like proof | Whether a version is better |
| Sam | Security / compliance reviewer | Know what the AI does and where it fails | No standard documentation | Whether to approve a launch |
| Olivia | Customer's IT lead | Trust the vendor's AI claims | Claims without evidence | Whether to buy and roll out |

## 6. User stories

- US-1. As Priya, I want each evaluation repeated, so that I know whether a change is real. Priority: Must
- US-2. As Priya, I want the judge model checked by a person, so that its scores can be trusted. Priority: Must
- US-3. As Sam, I want a model card per product, so that I can review intended use, limits and risks in one place. Priority: Must
- US-4. As Priya, I want a reusable checklist, so that every AI feature is reviewed the same way. Priority: Should
- US-5. As Olivia, I want results with plain labels, so that I can tell evaluation results from real-world claims. Priority: Should

## 7. Decision record

| Option | Value | Effort | Risk | Decision |
| --- | --- | --- | --- | --- |
| A. Single runs, as each product had | Low | None | Wrong conclusions (happened twice) | Rejected |
| B. Repeat runs + human judge check + model cards + checklist | High | Low | Cost of extra runs | **Chosen**; about $1 to $2 of runs (estimate) |
| C. Third-party evaluation platform | Medium | Medium | Setup time, cost, data leaves the portfolio | Not needed at this scale |

- **What would reopen this decision:** products with real users, where online metrics and monitoring replace offline sets.

## 8. Functional requirements

| ID | Requirement | Story | Priority | Acceptance criteria |
| --- | --- | --- | --- | --- |
| FR-1 | Repeat runs | US-1 | Must | Given a product's evaluation, when the kit runs it, then it runs 3 times per version and reports min, max and mean |
| FR-2 | Judge consistency | US-2 | Must | Given saved outputs, when the judge re-scores them 3 times, then the kit lists every verdict that changed |
| FR-3 | Human spot check | US-2 | Must | Given the judge's verdicts, then a person marks each Agree, Disagree or Unsure, and the agreement rate is published |
| FR-4 | Model cards | US-3 | Must | Given a product, then its card covers intended use, out of scope, approach, data, evaluation, limits, risks, oversight and monitoring |
| FR-5 | Risk checklist | US-4 | Should | Given an AI feature, then each checklist question names the evidence that answers it, and the four products' status is shown |
| FR-6 | Labeled results | US-5 | Should | Given any number on a results page, then it is labeled as an evaluation result, demo test or estimate |

## 9. AI requirements

| Area | Requirement |
| --- | --- |
| Approach | Re-run each product's own evaluation; the judge is Claude Sonnet 5.5, the products Claude Haiku 5.5 |
| Data | The products' invented test sets: 17 planted risks, 32 planted flaws plus 5 clean stories, 57 labeled steps plus 7 pipeline inputs |
| Quality bar | Ranges reported for every LLM product metric; judge verdicts identical across runs or listed; human agreement with the judge published |
| Human in the loop | Topaz spot-checks all 17 judge verdicts |
| Cost | Within the $25 evaluation budget |

## 10. Non-functional requirements

- API keys used only from a temporary local copy, deleted after each run; never committed.
- All results reproducible with `scripts/repeat_runs.py`.

## 11. User experience

Pages on the portfolio site: results, four model cards and the checklist, linked from each product's case study.

## 12. Success metrics

| Type | Metric | Baseline | Target |
| --- | --- | --- | --- |
| Coverage | LLM product metrics reported with a range | 0 of 3 | 3 of 3 (done) |
| Coverage | Products with a model card and checklist | 0 of 4 | 4 of 4 (done) |
| Trust | Judge verdicts that change across 3 runs | Unknown | 0 (result: 0 of 17) |
| Trust | Human agreement with the judge | Unknown | ≥ 90% (result: 17 of 17) |

## 13. Experiment and rollout plan

Run the kit at every release of each product; add the checklist to the Decide and Launch gates.

## 14. Risks and responsible AI

| Risk | Who could be harmed | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| Three runs still too few to detect small changes | Product decisions | Medium | Medium | Report ranges, not winners; add runs before close calls | Product manager |
| Judge and human share the same blind spot | Users of the product | Low | Medium | Second reviewer in the next cycle | Product manager |
| Model cards go stale | Reviewers, customers | Medium | Medium | Card updated in the same change as the prompt or model | Product manager |

## 15. Dependencies and assumptions

- The products' test sets are representative enough to compare versions, not to predict real-world accuracy.

## 16. Open questions

- [ ] How many runs are enough before calling a version better?
- [ ] Who outside the team should review the model cards?

## 17. Milestones

| Milestone | Exit criteria | Target date |
| --- | --- | --- |
| Repeat runs and judge check | Ranges for 3 products; judge consistency | Dec 9, 2026 |
| Cards, checklist, results pages | Published on the site | Dec 9, 2026 |
| Human spot check | Agreement rate published (17 of 17) | Dec 10, 2026, done |

## 18. Iteration plan and log

| Version | Date | Change | Evidence | Result |
| --- | --- | --- | --- | --- |
| 1.0 | Dec 9, 2026 | Repeat runs for 3 products; judge consistency; cards; checklist | Single runs overstated two improvements | Two case studies corrected; a reviewer bug fixed |

## 19. Appendix

- Scripts: `scripts/repeat_runs.py`
- Raw results: `results/repeat_*.json`, summary in `results/repeat_summary.json`
