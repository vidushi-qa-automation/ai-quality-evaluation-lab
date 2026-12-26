# AI Quality Evaluation Lab

A small, transparent portfolio project for evaluating AI-generated answers against explicit test expectations and comparing automated scores with human review.

The goal is to demonstrate a QA mindset for AI features: define evaluation cases, score outputs against a weighted rubric, maintain reference answers, record reviewer judgements and analyze disagreement.

> This project uses deterministic phrase matching over synthetic examples. It does **not** call an LLM, prove factual correctness or replace human evaluation.

## Evaluation approach

Each test case contains a prompt, a sample response, a human-readable reference answer, a weighted rubric and prohibited phrases.

- **Weighted rubric score:** earned criterion weights divided by total rubric weight.
- **Pass threshold:** 80% by default.
- **Prohibited phrase check:** any configured prohibited phrase forces a FAIL.
- **Human benchmark:** reviewers score each response from 0 to 100 against the reference answer and rubric.
- **Agreement analysis:** automated and human scores are considered within tolerance when their absolute difference is 10 points or less. The report also calculates mean absolute score difference.

The human-review template is intentionally blank. Do not treat sample or placeholder values as real human judgement. A reviewer must independently assess the response, enter their score and add notes before agreement metrics are meaningful.

## Run locally

Requires Python 3.10+ and no third-party packages.

```bash
python -m unittest discover -s tests -v
python evaluate.py
python benchmark.py
```

The evaluator writes `reports/evaluation-results.csv`. The benchmark reads that report and `data/human-review-template.csv`, then writes `reports/human-agreement.csv` when human scores have been entered.

## Human review instructions

1. Open `data/evaluation_cases.json` and read the prompt, response, reference answer and rubric.
2. Independently judge how well the response meets the rubric; do not simply copy the automated score.
3. Enter your reviewer ID, score from 0 to 100 and concise rationale in `data/human-review-template.csv`.
4. Run `python benchmark.py` again.
5. Review the absolute score difference and whether the scores are within the configured 10-point tolerance.

For a credible benchmark, use at least two independent reviewers and discuss disagreements before changing rubric weights.

## Repository structure

```text
.
├── data/
│   ├── evaluation_cases.json
│   └── human-review-template.csv
├── tests/
│   ├── test_evaluate.py
│   └── test_benchmark.py
├── reports/
│   └── .gitkeep
├── benchmark.py
└── evaluate.py
```

## Limitations and next steps

Phrase matching can miss valid paraphrases and can award credit when a phrase appears in the wrong context. Human scoring also contains subjectivity. Agreement within 10 points is only a simple score-comparison metric, not a statistical reliability measure.

Next improvements: multiple independent reviewers, criterion-level scoring, disagreement categories, a larger benchmark set, and calibration against adjudicated human ratings. Consider an LLM-assisted judge only after building a human-reviewed benchmark.
