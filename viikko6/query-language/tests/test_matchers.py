import unittest

from src.matchers import parse
from src.player import Player


class TestParseAtoms(unittest.TestCase):
    def setUp(self):
        self.nyr_player = Player("Alex", "NYR", 12, 5)
        self.edm_player = Player("Sam", "EDM", 4, 12)
        self.phi_player = Player("Casey", "PHI", 8, 11)

    def test_team_condition(self):
        matcher = parse("team = NYR")

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertFalse(matcher.test(self.edm_player))

    def test_numeric_conditions(self):
        self.assertTrue(parse("goals >= 10").test(self.nyr_player))
        self.assertTrue(parse("goals < 10").test(self.edm_player))
        self.assertTrue(parse("points >= 16").test(self.nyr_player))

    def test_not_condition(self):
        self.assertFalse(parse("not team = NYR").test(self.nyr_player))
        self.assertTrue(parse("not goals >= 10").test(self.edm_player))
        self.assertTrue(parse("not goals < 10").test(self.nyr_player))

    def test_and_and_or_conditions(self):
        self.assertTrue(parse("team = NYR and goals >= 10").test(self.nyr_player))
        self.assertTrue(parse("team = EDM or team = NYR").test(self.edm_player))

    def test_not_and_precedence_over_or(self):
        matcher = parse("not team = PHI and goals >= 10 or team = EDM")
        low_scoring_nyr = Player("Taylor", "NYR", 4, 1)

        self.assertTrue(matcher.test(self.nyr_player))
        self.assertTrue(matcher.test(self.edm_player))
        self.assertFalse(matcher.test(self.phi_player))
        self.assertFalse(parse("not team = PHI and goals >= 10").test(self.edm_player))
        self.assertTrue(
            parse("team = NYR or team = EDM and goals >= 10").test(low_scoring_nyr)
        )

    def test_query_from_assignment_example(self):
        matcher = parse(
            "team = PHI and assists >= 10 and goals < 10 "
            "or team = EDM and points >= 16"
        )

        self.assertTrue(matcher.test(self.phi_player))
        self.assertTrue(matcher.test(self.edm_player))
        self.assertFalse(matcher.test(self.nyr_player))

    def test_invalid_conditions_raise_value_error(self):
        for query in (
            "",
            "team =",
            "unknown >= 2",
            "goals >= many",
            "not not team = NYR",
        ):
            with self.subTest(query=query):
                with self.assertRaises(ValueError):
                    parse(query)


if __name__ == "__main__":
    unittest.main()
