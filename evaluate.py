import csv
import json
from pathlib import Path

ROOT = Path(__file__).parent
DATA_FILE = ROOT / "data" / "evaluation_cases.json"
REPORT_DIR = ROOT / "reports"
REPORT_FILE = REPORT_DIR / "evaluation-results.csv"


def evaluate_case(case: dict) -> dict:
    response = case["response"].casefold()
    required = [term.casefold() for term in case.get("required_terms", [])]
    prohibited = [term.casefold() for term in case.get("prohibited_terms", [])]

    matched = [term for term in required if term in response]
    missing = [term for term in required if term not in response]
    violations = [term for term in prohibited if term in response]
    coverage = len(matched) / len(required) if required else 1.0

    return {
        "case_id": case["case_id"],
        "category": case["category"],
        "required_term_coverage": f"{coverage:.0%}",
        "matched_terms": "; ".join(matched),
        "missing_terms": "; ".join(missing),
        "prohibited_term_hits": "; ".join(violations),
        "rule_check_result": "PASS" if not missing and not violations else "FAIL",
    }


def main() -> None:
    cases = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    results = [evaluate_case(case) for case in cases]

    REPORT_DIR.mkdir(parents=True, exist_ok=True)
    with REPORT_FILE.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    passed = sum(row["rule_check_result"] == "PASS" for row in results)
    print(f"Evaluated {len(results)} cases: {passed} passed, {len(results) - passed} failed.")
    print(f"CSV report: {REPORT_FILE.relative_to(ROOT)}")
    print("Note: rule-check results are not a semantic or factuality guarantee.")


if __name__ == "__main__":
    main()
