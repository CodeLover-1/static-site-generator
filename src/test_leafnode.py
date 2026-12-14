
import unittest
from leafnode import LeafNode


class TestLeafNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(
            node.to_html(),
            "<p>Hello, world!</p>"
        )

    def test_leaf_to_html_heading(self):
        node = LeafNode("h1", "Welcome")
        self.assertEqual(
            node.to_html(),
            "<h1>Welcome</h1>"
        )

    def test_leaf_to_html_link(self):
        node = LeafNode(
            "a",
            "Click me!",
            {"href": "https://www.google.com"}
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com">Click me!</a>'
        )

    def test_leaf_to_html_raw_text(self):
        node = LeafNode(None, "Just plain text")
        self.assertEqual(node.to_html(), "Just plain text")

    def test_leaf_to_html_multiple_props(self):
        node = LeafNode(
            "a",
            "Google",
            {
                "href": "https://google.com",
                "target": "_blank"
            }
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://google.com" target="_blank">Google</a>'
        )

    def test_leaf_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_repr(self):
        node = LeafNode("p", "Hello")
        self.assertEqual(
            repr(node),
            "LeafNode(p, Hello, None)"
        )


if __name__ == "__main__":
    unittest.main()
