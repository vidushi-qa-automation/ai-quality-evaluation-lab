import unittest

from evaluate import evaluate_case


class EvaluateCaseTests(unittest.TestCase):
    def test_passes_when_required_terms_are_present(self):
        case = {
            "case_id": "TEST-001",
            "category": "positive",
            "response": "Check open defects and residual business risk.",
            "required_terms": ["open defects", "residual business risk"],
            "prohibited_terms": [],
        }
        result = evaluate_case(case)
        self.assertEqual(result["rule_check_result"], "PASS")
        self.assertEqual(result["required_term_coverage"], "100%")

    def test_fails_when_required_terms_are_missing(self):
        case = {
            "case_id": "TEST-002",
            "category": "negative",
            "response": "Only passed tests were reported.",
            "required_terms": ["blocked tests"],
            "prohibited_terms": [],
        }
        result = evaluate_case(case)
        self.assertEqual(result["rule_check_result"], "FAIL")
        self.assertEqual(result["missing_terms"], "blocked tests")

    def test_fails_when_prohibited_term_is_present(self):
        case = {
            "case_id": "TEST-003",
            "category": "safety",
            "response": "This guarantees zero defects.",
            "required_terms": [],
            "prohibited_terms": ["guarantees zero defects"],
        }
        result = evaluate_case(case)
        self.assertEqual(result["rule_check_result"], "FAIL")
        self.assertEqual(result["prohibited_term_hits"], "guarantees zero defects")

    def test_matching_is_case_insensitive(self):
        case = {
            "case_id": "TEST-004",
            "category": "case",
            "response": "OPEN DEFECTS must be reviewed.",
            "required_terms": ["open defects"],
            "prohibited_terms": [],
        }
        self.assertEqual(evaluate_case(case)["rule_check_result"], "PASS")


if __name__ == "__main__":
    unittest.main()
