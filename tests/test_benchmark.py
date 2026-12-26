import unittest

from benchmark import build_agreement_rows, compare_scores


class BenchmarkTests(unittest.TestCase):
    def test_scores_within_tolerance_agree(self):
        result = compare_scores(90, 85)
        self.assertEqual(result["absolute_difference"], 5)
        self.assertTrue(result["within_tolerance"])

    def test_scores_outside_tolerance_do_not_agree(self):
        self.assertFalse(compare_scores(100, 80)["within_tolerance"])

    def test_blank_human_scores_are_skipped(self):
        rows = build_agreement_rows(
            [{"case_id": "A", "rubric_score": "80%"}],
            [{"case_id": "A", "human_score": "", "reviewer_id": "reviewer-1"}],
        )
        self.assertEqual(rows, [])

    def test_human_score_out_of_range_is_rejected(self):
        with self.assertRaises(ValueError):
            build_agreement_rows(
                [{"case_id": "A", "rubric_score": "80%"}],
                [{"case_id": "A", "human_score": "120"}],
            )

    def test_human_score_is_compared_to_automated_score(self):
        rows = build_agreement_rows(
            [{"case_id": "A", "rubric_score": "80%"}],
            [{"case_id": "A", "human_score": "85", "reviewer_id": "R1", "review_notes": "Reasonable"}],
        )
        self.assertEqual(rows[0]["absolute_difference"], "5")
        self.assertEqual(rows[0]["within_10_point_tolerance"], "YES")


if __name__ == "__main__":
    unittest.main()
