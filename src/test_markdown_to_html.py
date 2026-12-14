import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToHTML(unittest.TestCase):

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p>"
            "<p>This is another paragraph with <i>italic</i> text and "
            "<code>code</code> here</p></div>"
        )

    def test_codeblock(self):
        md = """```
This is text that _should_ remain
the **same** even with inline stuff
```"""
        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><pre><code>This is text that _should_ remain\n"
            "the **same** even with inline stuff\n"
            "</code></pre></div>"
        )

    def test_heading(self):
        md = "# Hello World"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><h1>Hello World</h1></div>"
        )

    def test_heading_levels(self):
        for i in range(1, 7):
            md = "#" * i + " Heading"

            node = markdown_to_html_node(md)

            self.assertEqual(
                node.to_html(),
                f"<div><h{i}>Heading</h{i}></div>"
            )

    def test_quote(self):
        md = "> This is a quote\n> This is another line"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><blockquote>This is a quote This is another line"
            "</blockquote></div>"
        )

    def test_unordered_list(self):
        md = "- First item\n- Second item\n- Third item"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ul><li>First item</li><li>Second item</li>"
            "<li>Third item</li></ul></div>"
        )

    def test_ordered_list(self):
        md = "1. First item\n2. Second item\n3. Third item"

        node = markdown_to_html_node(md)

        self.assertEqual(
            node.to_html(),
            "<div><ol><li>First item</li><li>Second item</li>"
            "<li>Third item</li></ol></div>"
        )

    def test_empty_markdown(self):
        node = markdown_to_html_node("")

        self.assertEqual(
            node.to_html(),
            "<div></div>"
        )


if __name__ == "__main__":
    unittest.main()
