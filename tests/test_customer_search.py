import unittest

from src.customer_search import search_names


class CustomerSearchTests(unittest.TestCase):
    def test_matches_substrings_case_insensitively_in_input_order(self):
        self.assertEqual(
            search_names(["Ramona", "Luis", "Monica"], "MON"),
            ["Ramona", "Monica"],
        )


    def test_blank_queries_return_no_results(self):
        for query in ("", " ", "\t\n"):
            with self.subTest(query=query):
                self.assertEqual(search_names(["Ana", "Luis"], query), [])

    def test_trims_whitespace_around_query(self):
        self.assertEqual(search_names(["Ana", "Luis"], "  ANA\t"), ["Ana"])


if __name__ == "__main__":
    unittest.main()
