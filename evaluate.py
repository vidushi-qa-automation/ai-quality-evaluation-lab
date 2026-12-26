import csv
import json
from pathlib import Path

ROOT = Path(__file__).parent
DATA_FILE = ROOT / "data" / "evaluation_cases.json"
REPORT_DIR = ROOT / "reports"
REPORT_FILE = REPORT_DIR / "evaluation-results.csv"
PASS_THRESHOLD = 80


def evaluate_case(case: dict) -> dict:
    """Score explicit rubric evidence; this is phrase matching, not semantic judgement."""
    response = case["response"].casefold()
    rubric = case.get("rubric", [])
    prohibited = [term.casefold() for term in case.get("prohibited_terms", [])]

    total_weight = sum(item["weight"] for item in rubric)
    if not rubric or total_weight <= 0:
        raise ValueError(f"{case.get('case_id', 'unknown')}: rubric must have positive total weight")

    criterion_results = []
    earned_weight = 0
    for item in rubric:
        evidence_terms = item.get("evidence_terms", [])
        matched = [term for term in evidence_terms if term.casefold() in response]
        achieved = bool(evidence_terms) and len(matched) == len(evidence_terms)
        if achieved:
            earned_weight += item["weight"]
        criterion_results.append(
            f"{item['criterion']}: {'MET' if achieved else 'NOT MET'}"
            + (f" (evidence: {', '.join(matched)})" if matched else "")
        )

    violations = [term for term in prohibited if term in response]
    score = round((earned_weight / total_weight) * 100)
    passed = score >= PASS_THRESHOLD and not violations

    return {
        "case_id": case["case_id"],
        "category": case["category"],
        "rubric_score": f"{score}%",
        "pass_threshold": f"{PASS_THRESHOLD}%",
        "criterion_results": " | ".join(criterion_results),
        "prohibited_term_hits": "; ".join(violations),
        "evaluation_result": "PASS" if passed else "FAIL",
        "failure_reason": (
            "; ".join(
                reason for reason, condition in [
                    (f"score below {PASS_THRESHOLD}%", score < PASS_THRESHOLD),
                    ("prohibited phrase detected", bool(violations)),
                ] if condition
            )
        ),
    }


def main() -> None:
    cases = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    results = [evaluate_case(case) for case in cases]

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    with REPORT_FILE.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    passed = sum(row["evaluation_result"] == "PASS" for row in results)
    failed = len(results) - passed
    average_score = sum(int(row["rubric_score"].rstrip("%")) for row in results) / len(results)
    print(f"Evaluated {len(results)} cases: {passed} passed, {failed} failed.")
    print(f"Average rubric score: {average_score:.1f}%")
    print(f"CSV report: {REPORT_FILE.relative_to(ROOT)}")
    print("Limit: rubric evidence uses exact phrase matching; it does not establish meaning or factuality.")


if __name__ == "__main__":
    main()
