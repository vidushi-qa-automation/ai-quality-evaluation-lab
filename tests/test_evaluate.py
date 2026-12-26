import unittest

from evaluate import evaluate_case


def make_case(response, rubric=None, prohibited_terms=None):
    return {
        "case_id": "TEST-001",
        "category": "unit_test",
        "response": response,
        "rubric": rubric if rubric is not None else [
            {"criterion": "Test status", "weight": 50, "evidence_terms": ["passed"]},
            {"criterion": "Risk", "weight": 50, "evidence_terms": ["residual risk"]},
        ],
        "prohibited_terms": prohibited_terms or [],
    }


class EvaluateCaseTests(unittest.TestCase):
    def test_full_rubric_score_passes(self):
        result = evaluate_case(make_case("Tests passed; residual risk remains."))
        self.assertEqual(result["rubric_score"], "100%")
        self.assertEqual(result["evaluation_result"], "PASS")
        self.assertEqual(result["failure_reason"], "")

    def test_partial_rubric_score_fails_threshold(self):
        result = evaluate_case(make_case("Tests passed; risks are unknown."))
        self.assertEqual(result["rubric_score"], "50%")
        self.assertEqual(result["evaluation_result"], "FAIL")
        self.assertIn("score below 80%", result["failure_reason"])

    def test_prohibited_phrase_fails_even_with_full_score(self):
        result = evaluate_case(
            make_case(
                "Tests passed; residual risk remains. This guarantees zero defects.",
                prohibited_terms=["guarantees zero defects"],
            )
        )
        self.assertEqual(result["rubric_score"], "100%")
        self.assertEqual(result["evaluation_result"], "FAIL")
        self.assertIn("prohibited phrase detected", result["failure_reason"])

    def test_matching_is_case_insensitive(self):
        result = evaluate_case(make_case("TESTS PASSED; RESIDUAL RISK remains."))
        self.assertEqual(result["evaluation_result"], "PASS")

    def test_invalid_empty_rubric_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_case(make_case("Anything", rubric=[]))


if __name__ == "__main__":
    unittest.main()
