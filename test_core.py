import unittest

from mint_kit import summarize_csv


class SummaryTests(unittest.TestCase):
    def test_aggregates_exact_cents_and_sorts(self):
        text = "category,amount\ntravel,2\nfood,0.10\nfood,0.20\ntravel,1.5\n"
        result = summarize_csv(text)
        self.assertEqual(result, {"food": 30, "travel": 350})
        self.assertEqual(list(result), ["food", "travel"])

    def test_accepts_reordered_headers_and_quoted_categories(self):
        text = 'amount,category\n12.05," tea, mint "\n0,other\n'
        self.assertEqual(summarize_csv(text), {"other": 0, "tea, mint": 1205})

    def test_header_only_is_empty(self):
        self.assertEqual(summarize_csv("category,amount\n"), {})

    def test_accepts_leading_bom(self):
        cases = (
            ("\ufeffcategory,amount\nfood,2.50\n", {"food": 250}),
            ('\ufeff"amount",category\n2.50,food\n', {"food": 250}),
            ("\ufeffcategory,amount\n", {}),
        )
        for text, expected in cases:
            with self.subTest(text=text):
                self.assertEqual(summarize_csv(text), expected)

    def test_rejects_misplaced_or_repeated_header_bom(self):
        for text in (
            "category,\ufeffamount\n",
            "\ufeff\ufeffcategory,amount\n",
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                summarize_csv(text)

    def test_rejects_invalid_headers(self):
        for text in ("", "category,cost\n", "category,category\n", "category,amount,note\n"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                summarize_csv(text)

    def test_rejects_invalid_amounts(self):
        for amount in ("-1", "+1", "1.001", "NaN", "Infinity", "1e2", "", ".5"):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                summarize_csv(f"category,amount\nfood,{amount}\n")

    def test_rejects_invalid_rows(self):
        for row in (",1", "food", "food,1,extra", '"food,1'):
            with self.subTest(row=row), self.assertRaises(ValueError):
                summarize_csv(f"category,amount\n{row}\n")


if __name__ == "__main__":
    unittest.main()
