import csv
from pathlib import Path

ROOT = Path(__file__).parent
REPORT_FILE = ROOT / "reports" / "evaluation-results.csv"
REVIEW_FILE = ROOT / "data" / "human-review-template.csv"
AGREEMENT_FILE = ROOT / "reports" / "human-agreement.csv"
AGREEMENT_TOLERANCE = 10


def compare_scores(automated_score: float, human_score: float, tolerance: float = AGREEMENT_TOLERANCE) -> dict:
    """Compare case-level scores; agreement means absolute difference is within tolerance."""
    difference = abs(float(automated_score) - float(human_score))
    return {
        "absolute_difference": difference,
        "within_tolerance": difference <= tolerance,
    }


def build_agreement_rows(automated_rows: list[dict], review_rows: list[dict]) -> list[dict]:
    automated_by_id = {row["case_id"]: float(row["rubric_score"].rstrip("%")) for row in automated_rows}
    results = []
    for review in review_rows:
        raw_score = review.get("human_score", "").strip()
        if not raw_score:
            continue
        case_id = review["case_id"]
        if case_id not in automated_by_id:
            raise ValueError(f"No automated result found for case_id: {case_id}")
        try:
            human_score = float(raw_score)
        except ValueError as exc:
            raise ValueError(f"Human score for {case_id} must be numeric") from exc
        if not 0 <= human_score <= 100:
            raise ValueError(f"Human score for {case_id} must be between 0 and 100")
        comparison = compare_scores(automated_by_id[case_id], human_score)
        results.append({
            "case_id": case_id,
            "automated_score": f"{automated_by_id[case_id]:.0f}%",
            "human_score": f"{human_score:.0f}%",
            "absolute_difference": f"{comparison['absolute_difference']:.0f}",
            "within_10_point_tolerance": "YES" if comparison["within_tolerance"] else "NO",
            "reviewer_id": review.get("reviewer_id", ""),
            "review_notes": review.get("review_notes", ""),
        })
    return results


def main() -> None:
    with REPORT_FILE.open(newline="", encoding="utf-8") as handle:
        automated_rows = list(csv.DictReader(handle))
    with REVIEW_FILE.open(newline="", encoding="utf-8") as handle:
        review_rows = list(csv.DictReader(handle))

    results = build_agreement_rows(automated_rows, review_rows)
    AGREEMENT_FILE.parent.mkdir(parents=True, exist_ok=True)
    if results:
        with AGREEMENT_FILE.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(results[0].keys()))
            writer.writeheader()
            writer.writerows(results)
        agreements = sum(row["within_10_point_tolerance"] == "YES" for row in results)
        mean_difference = sum(float(row["absolute_difference"]) for row in results) / len(results)
        print(f"Human-reviewed cases: {len(results)}")
        print(f"Agreement within ±{AGREEMENT_TOLERANCE} points: {agreements / len(results):.1%}")
        print(f"Mean absolute score difference: {mean_difference:.1f} points")
        print(f"Agreement report: {AGREEMENT_FILE.relative_to(ROOT)}")
    else:
        pending = len(review_rows)
        print(f"No human scores entered yet. {pending} review rows are waiting in data/human-review-template.csv.")
        print("Add reviewer scores (0-100) and run this benchmark again.")
    print("Interpretation: score agreement is a screening metric, not proof of evaluator correctness.")


if __name__ == "__main__":
    main()
