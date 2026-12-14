
import unittest
from textnode import TextNode, TextType
from inline_markdown import text_to_textnodes


class TestTextNode(unittest.TestCase):

    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_eq_with_url(self):
        node = TextNode(
            "Boot.dev",
            TextType.LINK,
            "https://www.boot.dev"
        )
        node2 = TextNode(
            "Boot.dev",
            TextType.LINK,
            "https://www.boot.dev"
        )
        self.assertEqual(node, node2)

    def test_not_equal_different_text(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("World", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_not_equal_different_type(self):
        node = TextNode("Hello", TextType.BOLD)
        node2 = TextNode("Hello", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_not_equal_different_url(self):
        node = TextNode("Google", TextType.LINK, "https://google.com")
        node2 = TextNode("Google", TextType.LINK, "https://example.com")
        self.assertNotEqual(node, node2)

    def test_none_url(self):
        node = TextNode("Plain text", TextType.TEXT)
        self.assertIsNone(node.url)

    def test_text_to_textnodes(self):
        text = (
            "This is **text** with an _italic_ word and a "
            "`code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) "
            "and a [link](https://boot.dev)"
        )

        nodes = text_to_textnodes(text)

        expected = [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode(
                "obi wan image",
                TextType.IMAGE,
                "https://i.imgur.com/fJRm4Vk.jpeg"
            ),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ]

        self.assertEqual(nodes, expected)

    def test_plain_text(self):
        text = "Hello world"

        nodes = text_to_textnodes(text)

        expected = [
            TextNode("Hello world", TextType.TEXT)
        ]

        self.assertEqual(nodes, expected)

    def test_empty_text(self):
        nodes = text_to_textnodes("")

        expected = [
            TextNode("", TextType.TEXT)
        ]

        self.assertEqual(nodes, expected)

    def test_only_bold(self):
        nodes = text_to_textnodes("**Hello**")

        expected = [
            TextNode("Hello", TextType.BOLD)
        ]

        self.assertEqual(nodes, expected)

if __name__ == "__main__":
    unittest.main()
