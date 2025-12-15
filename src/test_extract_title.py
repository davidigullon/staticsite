import unittest

from extract_title import extract_title

class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        markdown = "# This is a h1 heading"
        result = extract_title(markdown)
        self.assertEqual(result, "This is a h1 heading")

    def test_lots_of_spaces(self):
        markdown = "#   Lots of spaces   "
        result = extract_title(markdown)
        self.assertEqual(result, "Lots of spaces")

    def test_h1_not_first_line(self):
        markdown = """
This is not a h1 heading
Neither is this
# This is a h1 heading
"""
        result = extract_title(markdown)
        self.assertEqual(result, "This is a h1 heading")

    def test_h2_heading(self):
        markdown = """
This is just text
## This is h2
"""
        
        with self.assertRaises(Exception):
            extract_title(markdown)

if __name__ == "__main__":
    unittest.main()



