# AI Quality Evaluation Lab

A small, transparent portfolio project for evaluating AI-generated answers against explicit test expectations.

The goal is to demonstrate a QA mindset for AI features: define evaluation cases, check outputs against criteria, record failures and communicate the limits of automated scoring.

> This first version uses deterministic, rule-based checks over synthetic examples. It does **not** call an LLM, prove factual correctness or replace human evaluation.

## Evaluation dimensions

- **Required-concept coverage:** Are the expected concepts present in the answer?
- **Prohibited-content check:** Does the answer contain a phrase that the test case explicitly disallows?
- **Case result:** Does the response satisfy the configured checks?

These are measurable proxies. Keyword presence is not semantic understanding, and absence of a prohibited phrase is not a full safety assessment.

## Run locally

Requires Python 3.10+ and no third-party packages.

```bash
python evaluate.py
```

The script reads `data/evaluation_cases.json` and writes `reports/evaluation-results.csv`.

## Repository structure

```text
.
├── data/
│   └── evaluation_cases.json
├── reports/
│   └── .gitkeep
└── evaluate.py
```

## How to extend responsibly

1. Add positive, negative, ambiguous and adversarial test cases.
2. Add human-reviewed reference answers and scoring rubrics.
3. Evaluate groundedness against supplied source passages, not keyword presence alone.
4. Track false positives and false negatives.
5. Version datasets and evaluation criteria.
6. Report model/version, prompt, sampling settings and run date for reproducibility.

## Current status

The baseline evaluator is deterministic and intended for learning. Results should be described as rule-check outcomes, not an overall measure of model quality.
