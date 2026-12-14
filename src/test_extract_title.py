import unittest
from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_with_whitespace(self):
        self.assertEqual(extract_title("#   Hello World  "), "Hello World")

    def test_extract_title_ignores_h2(self):
        markdown = "## Subtitle\n# Main Title"
        self.assertEqual(extract_title(markdown), "Main Title")

    def test_no_h1_header(self):
        with self.assertRaises(Exception):
            extract_title("## Hello")


if __name__ == "__main__":
    unittest.main()