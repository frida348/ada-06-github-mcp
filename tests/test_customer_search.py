import unittest

from src.customer_search import search_names


class CustomerSearchTests(unittest.TestCase):
    def test_matches_substrings_case_insensitively_in_input_order(self):
        self.assertEqual(
            search_names(["Ramona", "Luis", "Monica"], "MON"),
            ["Ramona", "Monica"],
        )


if __name__ == "__main__":
    unittest.main()
