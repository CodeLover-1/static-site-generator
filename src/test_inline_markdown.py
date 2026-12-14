
import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):

    def test_bold(self):
        node = TextNode(
            "This is **bold** text",
            TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" text", TextType.TEXT),
        ])

    def test_italic(self):
        node = TextNode(
            "This is _italic_ text",
            TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "_", TextType.ITALIC
        )

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" text", TextType.TEXT),
        ])

    def test_code(self):
        node = TextNode(
            "This is `code` text",
            TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "`", TextType.CODE
        )

        self.assertEqual(result, [
            TextNode("This is ", TextType.TEXT),
            TextNode("code", TextType.CODE),
            TextNode(" text", TextType.TEXT),
        ])

    def test_multiple_delimiters(self):
        node = TextNode(
            "**bold** and **more bold**",
            TextType.TEXT
        )

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [
            TextNode("bold", TextType.BOLD),
            TextNode(" and ", TextType.TEXT),
            TextNode("more bold", TextType.BOLD),
        ])

    def test_multiple_nodes(self):
        nodes = [
            TextNode("Hello **world**", TextType.TEXT),
            TextNode("Already bold", TextType.BOLD),
        ]

        result = split_nodes_delimiter(
            nodes, "**", TextType.BOLD
        )

        self.assertEqual(result, [
            TextNode("Hello ", TextType.TEXT),
            TextNode("world", TextType.BOLD),
            TextNode("Already bold", TextType.BOLD),
        ])

    def test_unmatched_delimiter(self):
        node = TextNode(
            "This is **bold text",
            TextType.TEXT
        )

        with self.assertRaises(ValueError):
            split_nodes_delimiter(
                [node], "**", TextType.BOLD
            )

    def test_no_delimiter(self):
        node = TextNode("Normal text", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [node])

    def test_empty_text(self):
        node = TextNode("", TextType.TEXT)

        result = split_nodes_delimiter(
            [node], "**", TextType.BOLD
        )

        self.assertEqual(result, [])

    def test_preserve_existing_formatted_nodes(self):
        node = TextNode("Already bold", TextType.BOLD)

        result = split_nodes_delimiter(
            [node], "`", TextType.CODE
        )

        self.assertEqual(result, [node])


if __name__ == "__main__":
    unittest.main()
