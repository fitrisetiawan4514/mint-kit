import unittest

from mint_kit import summarize_csv


class NewlineTests(unittest.TestCase):
    def test_accepts_standard_record_endings(self):
        for ending in ("\n", "\r\n", "\r"):
            with self.subTest(ending=repr(ending)):
                text = ending.join(("category,amount", "food,2.50", "food,0.25", ""))
                self.assertEqual(summarize_csv(text), {"food": 275})

    def test_header_only_with_standard_record_endings(self):
        for ending in ("\n", "\r\n", "\r"):
            with self.subTest(ending=repr(ending)):
                self.assertEqual(summarize_csv("category,amount" + ending), {})

    def test_preserves_quoted_category_newlines(self):
        for ending in ("\n", "\r\n", "\r"):
            with self.subTest(ending=repr(ending)):
                category = "tea" + ending + "mint"
                text = 'category,amount\r\n"' + category + '",1.25\r\n'
                self.assertEqual(summarize_csv(text), {category: 125})


if __name__ == "__main__":
    unittest.main()
