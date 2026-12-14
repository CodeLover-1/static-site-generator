import unittest
from markdown_links import (
    extract_markdown_images,
    extract_markdown_links,
)


class TestMarkdownLinks(unittest.TestCase):

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")],
            matches,
        )

    def test_extract_multiple_images(self):
        text = (
            "![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        matches = extract_markdown_images(text)
        self.assertEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            matches,
        )

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is text with a [link](https://www.boot.dev)"
        )
        self.assertListEqual(
            [("link", "https://www.boot.dev")],
            matches,
        )

    def test_extract_multiple_links(self):
        text = (
            "[to boot dev](https://www.boot.dev) "
            "[to youtube](https://www.youtube.com/@bootdotdev)"
        )
        matches = extract_markdown_links(text)
        self.assertEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            matches,
        )

    def test_images_not_extracted_as_links(self):
        text = "![image](https://example.com/image.png)"
        self.assertEqual([], extract_markdown_links(text))

    def test_no_matches(self):
        self.assertEqual([], extract_markdown_images("Just plain text"))
        self.assertEqual([], extract_markdown_links("Just plain text"))


if __name__ == "__main__":
    unittest.main()