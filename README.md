# AI Quality Evaluation Lab

A small, transparent portfolio project for evaluating AI-generated answers against explicit test expectations.

The goal is to demonstrate a QA mindset for AI features: define evaluation cases, score outputs against a weighted rubric, record failures and communicate the limits of automated scoring.

> This project uses deterministic, rule-based phrase matching over synthetic examples. It does **not** call an LLM, prove factual correctness or replace human evaluation.

## Evaluation approach

Each test case has a weighted rubric. A criterion is marked **MET** only when all of its configured evidence phrases are present in the response.

- **Weighted rubric score:** earned criterion weights divided by total rubric weight.
- **Pass threshold:** 80% by default.
- **Prohibited phrase check:** any configured prohibited phrase forces a FAIL, even when the score meets the threshold.
- **Failure reason:** explains whether the score was below threshold or a prohibited phrase was detected.

This makes the scoring criteria and failure reasons visible and repeatable. It is still a lexical heuristic: matching phrases does not prove that the answer uses them correctly, and a missing phrase does not always mean the concept is absent.

## Run locally

Requires Python 3.10+ and no third-party packages.

```bash
python -m unittest discover -s tests -v
python evaluate.py
```

The script reads `data/evaluation_cases.json` and writes `reports/evaluation-results.csv`.

## Repository structure

```text
.
├── data/
│   └── evaluation_cases.json
├── tests/
│   └── test_evaluate.py
├── reports/
│   └── .gitkeep
└── evaluate.py
```

## QA considerations and next steps

1. Add positive, negative, ambiguous and adversarial test cases.
2. Have a human reviewer approve rubric criteria, evidence phrases and weights.
3. Compare automated scores with human ratings and track false positives/false negatives.
4. Evaluate groundedness against supplied source passages, not phrase presence alone.
5. Version datasets and rubrics; record model/version, prompt, sampling settings and run date for reproducibility.
6. Consider an LLM-assisted judge only after defining a human-reviewed benchmark and calibration process.

## Current status

The evaluator is a deterministic rubric-scoring prototype. Reported scores are rule-based evidence scores, not an overall measure of model quality, semantic correctness, safety or factuality.
